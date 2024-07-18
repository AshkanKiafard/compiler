x = input_int()
a = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
r = 0
if x == 0:
    i = 0
    while i < len(a) - x:
        r = r + a[0]
        i = i + 1
    print(r)
else:
    print(1)
