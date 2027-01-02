"""Define vector operations on an isometric grid."""

from __future__ import annotations

__all__: list[str] = ["Vector"]

import operator
from typing import TYPE_CHECKING, Final, Self, SupportsIndex

from isometric.core.axis import Axis

if TYPE_CHECKING:
    from types import NotImplementedType

REAL: Final[float] = 0.75**0.5


class Vector:
    """Represent a grid displacement by integer steps along three axes."""

    __slots__ = ("_x", "_y")

    def __add__(self: Self, other: Vector, /) -> Vector:
        """Return the sum of the two vectors."""
        if not isinstance(other, Vector):
            return NotImplemented
        return type(self)(
            self._x + other._x,
            self._y + other._y,
        )

    def __complex__(self: Self, /) -> complex:
        """Project the vector onto the complex plane with positive Z pointing up."""
        return complex(
            (self._y - self._x) * REAL,
            (self._x + self._y) * -0.5,
        )

    def __eq__(self: Self, other: object, /) -> bool | NotImplementedType:
        """Return whether both vectors represent the same displacement."""
        if isinstance(other, Vector):
            return self._x == other._x and self._y == other._y
        else:
            return NotImplemented

    def __hash__(self: Self, /) -> int:
        """Hash the coordinates obtained by setting Z to zero."""
        return hash((self._x, self._y))

    def __init__(
        self: Self,
        /,
        x: SupportsIndex = 0,
        y: SupportsIndex = 0,
        z: SupportsIndex = 0,
    ) -> None:
        """Store the differences x - z and y - z as the vector coordinates."""
        z_: int
        z_ = operator.index(z)
        self._x = operator.index(x) - z_
        self._y = operator.index(y) - z_

    def __mul__(self: Self, other: SupportsIndex, /) -> Vector:
        """Return the vector scaled by an integer factor."""
        count: int
        if not isinstance(other, SupportsIndex):
            return NotImplemented
        count = operator.index(other)
        return type(self)(
            x=self._x * count,
            y=self._y * count,
        )

    __rmul__ = __mul__

    def __neg__(self: Self, /) -> Self:
        """Return the additive inverse of the vector."""
        return type(self)(-self._x, -self._y)

    def __repr__(self: Self, /) -> str:
        """Return representation."""
        return f"{type(self).__name__}({complex(self)})"

    def __sub__(self: Self, other: Vector, /) -> Self:
        """Subtract the other vector from this vector and return the difference."""
        if not isinstance(other, Vector):
            return NotImplemented
        return type(self)(self._x - other._x, self._y - other._y)

    def coordinates(
        self: Self, /, axis: SupportsIndex = Axis.X, value: SupportsIndex = 0
    ) -> tuple[int, int, int]:
        """Return an equivalent triple with the selected coordinate set to value."""
        count: int
        given: int
        count = Axis(operator.index(axis))
        given = operator.index(value)
        if count == Axis.Z:
            return given + self._x, given + self._y, given
        if count == Axis.Y:
            return given - self._y + self._x, given, given - self._y
        return given, given - self._x + self._y, given - self._x

    def reflect(self: Self, /, o_clock: SupportsIndex = 0) -> Self:
        """Reflect the vector across the line through the specified clock hour."""
        count: int
        count = operator.index(o_clock) % 6
        if count == 5:
            return type(self)(self._y - self._x, self._y)
        if count == 4:
            return type(self)(0, self._y, self._x)
        if count == 3:
            return type(self)(-self._y, -self._x)
        if count == 2:
            return type(self)(self._x, 0, self._y)
        if count == 1:
            return type(self)(self._x, self._x - self._y)
        return type(self)(self._y, self._x)

    def rotate(self: Self, /, half_axes: SupportsIndex = 0) -> Self:
        """Rotate the vector counterclockwise in steps of 60 degrees."""
        count: int
        count = operator.index(half_axes) % 6
        if count == 1:
            return type(self)(self._x - self._y, self._x)
        if count == 2:
            return type(self)(-self._y, self._x - self._y)
        if count == 3:
            return type(self)(-self._x, -self._y)
        if count == 4:
            return type(self)(self._y - self._x, -self._x)
        if count == 5:
            return type(self)(self._y, self._y - self._x)
        return self
