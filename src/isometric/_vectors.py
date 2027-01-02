"""..."""

from __future__ import annotations

__all__: list[str] = ["Vector"]

import math
import operator
from types import NotImplementedType
from typing import Literal, NamedTuple, Self, SupportsIndex, overload


def _div(a: int, b: int) -> int:
    """..."""
    ans: int
    remainder: int
    ans, remainder = divmod(a, b)
    if remainder:
        raise ValueError(remainder)
    return ans


class _Description(NamedTuple):
    """..."""

    x: int = 0
    y: int = 0
    z: int = 0


class _Digest(NamedTuple):
    """..."""

    x: float = 0.0
    y: float = 0.0

    def radius(self: Self, /) -> float:
        """..."""
        return math.pow(sum((a**2) for a in self), 0.5)

    def angle(self: Self, /) -> float:
        """..."""
        ans: float
        ratio: float
        try:
            ratio = self.x / self.radius()
        except ZeroDivisionError:
            return float("nan")
        ans = math.acos(ratio)
        if self.y < 0:
            ans *= -1
        return ans


class Vector:
    """..."""

    __slots__ = ("_y", "_z")

    #   dunder

    def __abs__(self: Self, /) -> int | float:
        """..."""
        desc: _Description
        values: list[int]
        desc = self.description()
        values = list(set(desc) - {0})
        if len(values) == 1:
            return abs(values.pop())
        return self.digest().radius()

    def __add__(self: Self, other: Vector, /) -> Self:
        """..."""
        return type(self)(0, self._y + other._y, self._z + other._z)

    def __bool__(self: Self, /) -> bool:
        """..."""
        return any(self.description())

    def __eq__(self: Self, other: object, /) -> NotImplementedType | bool:
        """..."""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.description() == other.description()

    def __float__(self: Self, /) -> float:
        """..."""
        return float("nan") if self else 0.0

    def __hash__(self: Self, /) -> int:
        """..."""
        return self.description().__hash__()

    def __init__(
        self: Self,
        /,
        x: SupportsIndex = 0,
        y: SupportsIndex = 0,
        z: SupportsIndex = 0,
    ) -> None:
        """..."""
        x_: int
        x_ = operator.index(x)
        self._y = operator.index(y) - x_
        self._z = operator.index(z) - x_

    def __int__(self: Self, /) -> int:
        """..."""
        return int(float(self))

    @overload
    def __mul__(self: Self, other: SupportsIndex, /) -> Self:
        """..."""

    @overload
    def __mul__(self: Self, other: Vector, /) -> float:
        """..."""

    def __mul__(self: Self, other: SupportsIndex | Vector, /) -> float | Self:
        """..."""
        other_: int
        if isinstance(other, Vector):
            return (
                (self._y * other._y)
                + (self._z * other._z)
                + (-0.5 * self._y * other._z)
                + (-0.5 * self._z * other._y)
            )
        other_ = operator.index(other)
        return type(self)(
            0,
            self._y * other_,
            self._z * other_,
        )

    __rmul__ = __mul__

    def __neg__(self: Self, /) -> Self:
        """..."""
        return type(self)(0, -self._y, -self._z)

    def __sub__(self: Self, other: Vector, /) -> Self:
        """..."""
        return self + (-other)

    def __truediv__(self: Self, other: SupportsIndex, /) -> Self:
        """..."""
        den: int
        den = operator.index(other)
        return type(self)(
            0,
            _div(self._y, den),
            _div(self._z, den),
        )

    #   public
    def description(
        self: Self, /, tare: Literal["x", "y", "z"] = "x"
    ) -> _Description:
        """..."""
        if tare == "x":
            return _Description(0, self._y, self._z)
        if tare == "y":
            return _Description(-self._y, 0, self._z - self._y)
        if tare == "z":
            return _Description(-self._z, self._y - self._z, 0)
        raise TypeError

    def digest(self: Self, /) -> _Digest:
        """..."""
        return _Digest(
            (3**0.5) * 0.5 * self._y,
            (-0.5 * self._y) + self._z,
        )

    def factorize(self: Self, /) -> tuple[int, Self]:
        """..."""
        scale: int
        scale = math.gcd(
            abs(self._y),
            abs(self._z),
        )
        return (scale, self / scale)

    def hflip(self: Self, /) -> Self:
        """..."""
        return type(self)(self._y, 0, self._z)

    @classmethod
    def linear_dependence(cls: type[Self], /, *vectors: Vector) -> bool:
        """..."""
        errors: list[TypeError]
        v: Vector
        w: Vector
        errors = list()
        for v in vectors:
            if not isinstance(v, Vector):
                errors.append(TypeError(v))
        if len(errors):
            raise ExceptionGroup("Non-Vectors given!", errors)
        if len(vectors) > 2:
            return True
        if len(vectors) < 2:
            return not all(vectors)
        v, w = vectors
        return (v._y * w._z) == (v._z * w._y)

    def rotate(self: Self, /, amount: SupportsIndex) -> Self:
        """..."""
        amount_: int
        vector: Vector
        amount_ = operator.index(amount)
        if amount_ % 2:
            amount_ += 3
            vector = -self
        else:
            vector = self
        amount_ %= 6
        if amount_ == 0:
            return type(self)(0, vector._y, vector._z)
        if amount_ == 2:
            return type(self)(vector._z, 0, vector._y)
        if amount_ == 4:
            return type(self)(vector._y, vector._z, 0)
        raise NotImplementedError

    def vflip(self: Self, /) -> Self:
        """..."""
        return type(self)(-self._y, 0, -self._z)
