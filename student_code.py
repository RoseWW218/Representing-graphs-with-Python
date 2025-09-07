"""Week 2: graph representations.

This module provides five functions that return the required graph structures
for the assignment. The first three use list-based containers indexed by the
fixed order a,b,c,d,e; the last two use dicts keyed by node labels.
"""

from typing import Dict, List, Set


def part_1_graph() -> List[Set[str]]:
    """Return the graph as a list of sets of labels.

    Adjacency (labels): a->{b,e}, b->{c}, c->{d,e}, d->{b}, e->∅.
    The outer list index order is a,b,c,d,e (0..4).
    """
    return [
        {"b", "e"},       # a
        {"c"},            # b
        {"d", "e"},       # c
        {"b"},            # d
        set(),            # e
    ]


def part_2_graph() -> List[List[str]]:
    """Return the graph as a list of lists of labels.

    Keeps order and self-loops. Adjacency:
    a->{a,b,e}, b->{c}, c->{a,d,e}, d->∅, e->{d}.
    """
    return [
        ["a", "b", "e"],  # a
        ["c"],            # b
        ["a", "d", "e"],  # c
        [],               # d
        ["d"],            # e
    ]


def part_3_graph() -> List[Dict[str, int]]:
    """Return the weighted graph as a list of dicts (label -> weight).

    Edges (weight): a->b(1), a->e(4), a->a(8), b->c(3), c->a(2), c->e(4).
    Nodes d and e have no outgoing edges in this figure.
    """
    return [
        {"b": 1, "e": 4, "a": 8},  # a
        {"c": 3},                  # b
        {"a": 2, "e": 4},          # c
        {},                        # d
        {},                        # e
    ]


def part_4_graph() -> Dict[str, Set[str]]:
    """Return the digraph as a dict of sets keyed by labels.

    Adjacency: a->{a,b,e}, b->{c}, c->{a}, d->∅, e->∅.
    """
    return {
        "a": {"a", "b", "e"},
        "b": {"c"},
        "c": {"a"},
        "d": set(),
        "e": set(),
    }


def part_5_graph() -> Dict[str, Dict[str, int]]:
    """Return the weighted digraph as a dict of dicts keyed by labels.

    Edges (weight): a->b(5), b->e(3), e->a(6), e->b(2). Nodes c,d have no
    outgoing edges.
    """
    return {
        "a": {"b": 5},
        "b": {"e": 3},
        "c": {},
        "d": {},
        "e": {"a": 6, "b": 2},
    }


if __name__ == "__main__":
    # Keep the module side-effect free for pylint. Add ad-hoc prints here only
    # when you want to locally inspect results.
    pass
