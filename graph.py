"""Minimal adjacency-list graphs used by liveness and register allocation."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import reduce
from typing import Callable, Generic, Hashable, Iterable, TypeVar


Vertex = TypeVar("Vertex", bound=Hashable)
Value = TypeVar("Value")


@dataclass(frozen=True)
class Edge(Generic[Vertex]):
    source: Vertex
    target: Vertex


class DirectedAdjList(Generic[Vertex]):
    def __init__(self, edges: Iterable[tuple[Vertex, Vertex]] = ()) -> None:
        self._out: dict[Vertex, list[Vertex]] = {}
        self._edges: set[Edge[Vertex]] = set()
        for source, target in edges:
            self.add_edge(source, target)

    def vertices(self):
        return self._out.keys()

    def edges(self) -> set[Edge[Vertex]]:
        return self._edges

    def adjacent(self, vertex: Vertex) -> list[Vertex]:
        self.add_vertex(vertex)
        return self._out[vertex]

    def add_vertex(self, vertex: Vertex) -> None:
        self._out.setdefault(vertex, [])

    def add_edge(self, source: Vertex, target: Vertex) -> Edge[Vertex]:
        self.add_vertex(source)
        self.add_vertex(target)
        edge = Edge(source, target)
        if edge not in self._edges:
            self._out[source].append(target)
            self._edges.add(edge)
        return edge

    def has_edge(self, source: Vertex, target: Vertex) -> bool:
        return Edge(source, target) in self._edges

    def remove_vertex(self, vertex: Vertex) -> None:
        for edge in list(self._edges):
            if edge.source == vertex or edge.target == vertex:
                self._edges.remove(edge)
                if edge.source != vertex:
                    self._out[edge.source].remove(edge.target)
        del self._out[vertex]


@dataclass(frozen=True)
class UndirectedEdge(Generic[Vertex]):
    source: Vertex
    target: Vertex

    def __hash__(self) -> int:
        return hash(self.source) + hash(self.target)

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, UndirectedEdge)
            and frozenset((self.source, self.target))
            == frozenset((other.source, other.target))
        )


class UndirectedAdjList(DirectedAdjList[Vertex]):
    def __init__(self) -> None:
        super().__init__()
        self._edges: set[UndirectedEdge[Vertex]] = set()

    def add_edge(
        self, source: Vertex, target: Vertex
    ) -> UndirectedEdge[Vertex]:
        self.add_vertex(source)
        self.add_vertex(target)
        edge = UndirectedEdge(source, target)
        if edge not in self._edges:
            self._out[source].append(target)
            self._out[target].append(source)
            self._edges.add(edge)
        return edge

    def has_edge(self, source: Vertex, target: Vertex) -> bool:
        return UndirectedEdge(source, target) in self._edges

    def remove_vertex(self, vertex: Vertex) -> None:
        for neighbor in list(self._out[vertex]):
            self._out[neighbor].remove(vertex)
            self._edges.remove(UndirectedEdge(vertex, neighbor))
        del self._out[vertex]


def transpose(graph: DirectedAdjList[Vertex]) -> DirectedAdjList[Vertex]:
    result = DirectedAdjList[Vertex]()
    for vertex in graph.vertices():
        result.add_vertex(vertex)
    for edge in graph.edges():
        result.add_edge(edge.target, edge.source)
    return result


def analyze_dataflow(
    graph: DirectedAdjList[Vertex],
    transfer: Callable[[Vertex, Value], Value],
    bottom: Value,
    join: Callable[[Value, Value], Value],
) -> dict[Vertex, Value]:
    """Solve a monotone dataflow problem with a work-list algorithm."""

    predecessors = transpose(graph)
    values = {vertex: bottom for vertex in graph.vertices()}
    worklist = deque(graph.vertices())

    while worklist:
        vertex = worklist.pop()
        incoming = reduce(
            join,
            (values[pred] for pred in predecessors.adjacent(vertex)),
            bottom,
        )
        output = transfer(vertex, incoming)
        if output != values[vertex]:
            values[vertex] = output
            worklist.extend(graph.adjacent(vertex))

    return values
