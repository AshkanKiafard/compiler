#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Runtime ABI used by the generated Linux x86-64 assembly.
 *
 * A tuple occupies one 64-bit header word followed by its fields:
 *
 *   bit 0      1 for a tuple header, 0 for a forwarding pointer
 *   bits 1-6   number of fields
 *   bits 7-63  pointer bitmap (bit i describes field i)
 */

#define WORD_BYTES ((size_t)sizeof(int64_t))
#define TUPLE_TAG_BIT UINT64_C(1)
#define TUPLE_LENGTH_MASK UINT64_C(0x3f)
#define TUPLE_LENGTH_SHIFT 1U
#define TUPLE_POINTER_SHIFT 7U

_Static_assert(sizeof(int64_t) == sizeof(void *),
               "the compiler runtime requires 64-bit pointers");

/* These three globals are referenced directly by generated assembly. */
int64_t *free_ptr = NULL;
int64_t *fromspace_end = NULL;
int64_t **rootstack_begin = NULL;

static int64_t *fromspace_begin = NULL;
static int64_t *tospace_begin = NULL;
static int64_t *tospace_end = NULL;
static int64_t **rootstack_end = NULL;
static int initialized = 0;

/* The occupied end of fromspace while a collection is in progress. */
static int64_t *collection_allocated_end = NULL;

void initialize(uint64_t rootstack_size, uint64_t heap_size);
void collect(int64_t **rootstack_ptr, uint64_t bytes_requested);
int64_t read_int(void);
void print_int(int64_t value);

static void runtime_error(const char *message)
{
    fprintf(stderr, "runtime error: %s\n", message);
    exit(EXIT_FAILURE);
}

static void *allocate_bytes(size_t bytes, const char *description)
{
    void *memory = malloc(bytes);

    if (memory == NULL) {
        fprintf(stderr, "runtime error: unable to allocate %zu bytes for %s\n",
                bytes, description);
        exit(EXIT_FAILURE);
    }
    return memory;
}

static size_t checked_word_count(uint64_t bytes, const char *description)
{
    if (bytes == 0 || bytes % WORD_BYTES != 0) {
        fprintf(stderr,
                "runtime error: %s size must be a positive multiple of %zu bytes\n",
                description, WORD_BYTES);
        exit(EXIT_FAILURE);
    }
#if SIZE_MAX < UINT64_MAX
    if (bytes > SIZE_MAX) {
        fprintf(stderr, "runtime error: %s size is too large\n", description);
        exit(EXIT_FAILURE);
    }
#endif
    return (size_t)bytes / WORD_BYTES;
}

void initialize(uint64_t rootstack_size, uint64_t heap_size)
{
    if (initialized) {
        runtime_error("initialize called more than once");
    }

    const size_t root_words = checked_word_count(rootstack_size, "root stack");
    const size_t heap_words = checked_word_count(heap_size, "heap");

    fromspace_begin = allocate_bytes((size_t)heap_size, "fromspace");
    tospace_begin = allocate_bytes((size_t)heap_size, "tospace");
    rootstack_begin = calloc(root_words, sizeof(*rootstack_begin));
    if (rootstack_begin == NULL) {
        fprintf(stderr,
                "runtime error: unable to allocate %" PRIu64
                " bytes for the root stack\n",
                rootstack_size);
        exit(EXIT_FAILURE);
    }

    fromspace_end = fromspace_begin + heap_words;
    tospace_end = tospace_begin + heap_words;
    rootstack_end = rootstack_begin + root_words;
    free_ptr = fromspace_begin;
    initialized = 1;
}

static size_t tuple_length(uint64_t tag)
{
    return (size_t)((tag >> TUPLE_LENGTH_SHIFT) & TUPLE_LENGTH_MASK);
}

static int address_in_range(uintptr_t address, uintptr_t begin, uintptr_t end)
{
    return address >= begin && address < end;
}

/* Copy one tuple if needed and return its address in tospace. */
static int64_t *copy_tuple(int64_t *tuple)
{
    if (tuple == NULL) {
        return NULL;
    }

    const uintptr_t tuple_address = (uintptr_t)tuple;
    const uintptr_t from_begin_address = (uintptr_t)fromspace_begin;
    const uintptr_t allocated_end_address = (uintptr_t)collection_allocated_end;

    if (!address_in_range(tuple_address, from_begin_address,
                          allocated_end_address)
        || (tuple_address - from_begin_address) % WORD_BYTES != 0) {
        runtime_error("root or tuple field does not point into the active heap");
    }

    const uint64_t header = (uint64_t)tuple[0];
    if ((header & TUPLE_TAG_BIT) == 0) {
        const uintptr_t forwarded_address = (uintptr_t)header;
        const uintptr_t to_begin_address = (uintptr_t)tospace_begin;
        const uintptr_t copied_end_address = (uintptr_t)free_ptr;

        if (!address_in_range(forwarded_address, to_begin_address,
                              copied_end_address)
            || (forwarded_address - to_begin_address) % WORD_BYTES != 0) {
            runtime_error("invalid forwarding pointer in tuple header");
        }
        return (int64_t *)forwarded_address;
    }

    const size_t words = tuple_length(header) + 1;
    const size_t object_bytes = words * WORD_BYTES;
    if (object_bytes > allocated_end_address - tuple_address) {
        runtime_error("tuple extends beyond the occupied heap");
    }

    const size_t available_words = (size_t)(tospace_end - free_ptr);
    if (words > available_words) {
        runtime_error("live tuples exceed the destination heap");
    }

    int64_t *const copy = free_ptr;
    memcpy(copy, tuple, object_bytes);
    free_ptr += words;

    /* malloc and word-sized allocation keep this address's low bit clear. */
    tuple[0] = (int64_t)(intptr_t)copy;
    return copy;
}

static void cheney(int64_t **rootstack_ptr)
{
    collection_allocated_end = free_ptr;
    free_ptr = tospace_begin;

    for (int64_t **root = rootstack_begin; root < rootstack_ptr; ++root) {
        *root = copy_tuple(*root);
    }

    int64_t *scan = tospace_begin;
    while (scan < free_ptr) {
        const uint64_t tag = (uint64_t)scan[0];
        if ((tag & TUPLE_TAG_BIT) == 0) {
            runtime_error("forwarding pointer found in tospace");
        }

        const size_t length = tuple_length(tag);
        const size_t words = length + 1;
        if (words > (size_t)(free_ptr - scan)) {
            runtime_error("malformed tuple in tospace");
        }

        uint64_t pointer_bitmap = tag >> TUPLE_POINTER_SHIFT;
        for (size_t field = 0; field < length; ++field) {
            if ((pointer_bitmap & UINT64_C(1)) != 0) {
                int64_t *child =
                    (int64_t *)(intptr_t)scan[field + 1];
                child = copy_tuple(child);
                scan[field + 1] = (int64_t)(intptr_t)child;
            }
            pointer_bitmap >>= 1;
        }
        scan += words;
    }

    if (scan != free_ptr) {
        runtime_error("tuple scan did not end at the allocation boundary");
    }

    int64_t *const old_fromspace_begin = fromspace_begin;
    int64_t *const old_fromspace_end = fromspace_end;
    fromspace_begin = tospace_begin;
    fromspace_end = tospace_end;
    tospace_begin = old_fromspace_begin;
    tospace_end = old_fromspace_end;
    collection_allocated_end = NULL;
}

static size_t next_heap_size(size_t current_bytes, size_t required_bytes)
{
    size_t new_bytes = current_bytes;

    while (new_bytes < required_bytes) {
        if (new_bytes > SIZE_MAX / 2) {
            runtime_error("required heap size is too large");
        }
        new_bytes *= 2;
    }
    return new_bytes;
}

void collect(int64_t **rootstack_ptr, uint64_t bytes_requested)
{
    if (!initialized) {
        runtime_error("collect called before initialize");
    }

    const uintptr_t root_address = (uintptr_t)rootstack_ptr;
    const uintptr_t root_begin_address = (uintptr_t)rootstack_begin;
    const uintptr_t root_end_address = (uintptr_t)rootstack_end;
    if (root_address < root_begin_address || root_address > root_end_address
        || (root_address - root_begin_address) % sizeof(*rootstack_begin) != 0) {
        runtime_error("invalid root stack pointer passed to collect");
    }
#if SIZE_MAX < UINT64_MAX
    if (bytes_requested > SIZE_MAX) {
        runtime_error("requested allocation is too large");
    }
#endif

    cheney(rootstack_ptr);

    const size_t requested_bytes = (size_t)bytes_requested;
    const size_t available_bytes =
        (size_t)(fromspace_end - free_ptr) * WORD_BYTES;
    if (available_bytes >= requested_bytes) {
        return;
    }

    const size_t live_bytes =
        (size_t)(free_ptr - fromspace_begin) * WORD_BYTES;
    if (requested_bytes > SIZE_MAX - live_bytes) {
        runtime_error("live data and requested allocation exceed addressable memory");
    }

    const size_t current_bytes =
        (size_t)(fromspace_end - fromspace_begin) * WORD_BYTES;
    const size_t new_bytes =
        next_heap_size(current_bytes, live_bytes + requested_bytes);

    /* Allocate both larger semispaces before disturbing the valid heap. */
    int64_t *const larger_destination =
        allocate_bytes(new_bytes, "expanded fromspace");
    int64_t *const larger_spare = allocate_bytes(new_bytes, "expanded tospace");

    free(tospace_begin);
    tospace_begin = larger_destination;
    tospace_end = larger_destination + new_bytes / WORD_BYTES;

    cheney(rootstack_ptr);

    free(tospace_begin);
    tospace_begin = larger_spare;
    tospace_end = larger_spare + new_bytes / WORD_BYTES;
}

int64_t read_int(void)
{
    int64_t value;

    if (scanf("%" SCNd64, &value) != 1) {
        runtime_error("expected a signed 64-bit integer on standard input");
    }
    return value;
}

void print_int(int64_t value)
{
    if (printf("%" PRId64, value) < 0) {
        runtime_error("failed to write program output");
    }
}
