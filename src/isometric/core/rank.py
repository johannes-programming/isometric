"""Compute the linear rank of vectors on the isometric grid."""

from __future__ import annotations

__all__: list[str] = ["rank"]

from typing import TYPE_CHECKING, Literal

from isometric.core.axis import Axis

if TYPE_CHECKING:
    from isometric.core.vector import Vector


def rank(*vectors: Vector) -> Literal[0, 1, 2]:
    """Return the dimension of the span of the given vectors."""
    a: int
    b: int
    vector: Vector
    x: int
    y: int
    a = b = 0
    for vector in vectors:
        if a == b == 0:
            a, b = vector.coordinates(axis=Axis.Z)[:2]
            continue
        x, y = vector.coordinates(axis=Axis.Z)[:2]
        if a * y - b * x:
            return 2
    return 1 if a or b else 0
