"""..."""

from __future__ import annotations

__all__: list[str] = ["Vector"]

import math
from typing import Literal, NamedTuple, Self, Any


def _div(a:Any, b:Any) -> int:
    """..."""
    ans:Any
    remainder:Any
    ans, remainder = divmod(a, b)
    if type(ans) is not int:
        raise TypeError(ans)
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
        return sum((a**2) for a in self) ** 0.5

    def angle(self: Self, /) -> float:
        """..."""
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

    #   dunder

    def __abs__(self: Self, /) -> int | float:
        """..."""
        desc:Any
        values:list[Any]
        desc = self.description()
        values = list(set(desc) - {0})
        if len(values) == 1:
            return abs(values.pop())
        return self.digest().radius()

    def __add__(self: Self, /, other:Any) -> Self:
        """..."""
        cls:Any
        cls = type(self)
        if type(other) is not cls:
            raise TypeError
        return cls(0, self._y + other._y, self._z + other._z)

    def __bool__(self: Self, /) -> bool:
        """..."""
        return any(self.description())

    def __eq__(self: Self, /, other:Any) -> bool:
        """..."""
        if type(other) is not type(self):
            return False
        return self.description() == other.description()

    def __float__(self: Self, /) -> float:
        """..."""
        return float("nan") if self else 0.0

    def __hash__(self: Self, /) -> int:
        """..."""
        return self.description().__hash__()

    def __init__(self: Self, /, *args, **kwargs) -> None:
        """..."""
        a:int
        desc:_Description
        desc = _Description(*args, **kwargs)
        for a in desc:
            if type(a) is not int:
                raise TypeError(a)
        self._y = desc.y - desc.x
        self._z = desc.z - desc.x

    def __int__(self: Self, /) -> int:
        """..."""
        return int(float(self))

    def __mul__(self: Self, /, other) -> float | Self:
        """..."""
        cls:type[Self]
        cls = type(self)
        if type(other) is not cls:
            return cls(
                0,
                self._y * other,
                self._z * other,
            )
        return (
            (self._y * other._y)
            + (self._z * other._z)
            + (-0.5 * self._y * other._z)
            + (-0.5 * self._z * other._y)
        )

    def __neg__(self: Self, /) -> Self:
        """..."""
        return type(self)(0, -self._y, -self._z)

    def __pow__(self: Self, other: int,/) -> float |int| Self:
        """..."""
        ans:float|int|Self
        i:int
        if type(other) is not int:
            raise TypeError(other)
        if other < 0:
            raise ValueError(other)
        ans = 1
        for i in range(other):
            ans *= self
        return ans

    def __rmul__(self: Self, other:Any,/) -> Self:
        """..."""
        return type(self)(
            0,
            other * self._y,
            other * self._z,
        )

    def __sub__(self: Self, other:Any, /) -> Self:
        """..."""
        return self + (-other)

    def __truediv__(self: Self, other:Any, /) -> Self:
        """..."""
        y:Any
        z:Any
        y = _div(self._y, other)
        z = _div(self._z, other)
        return type(self)(0, y, z)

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
        x:Any
        y:Any
        x = (3**0.5) * 0.5 * self._y
        y = (-0.5 * self._y) + self._z
        return _Digest(x, y)

    def factorize(self: Self, /) -> tuple[int, Self]:
        """..."""
        hint:Any
        scale:Any
        scale = math.gcd(
            abs(self._y),
            abs(self._z),
        )
        hint = self / scale
        return (scale, hint)

    def hflip(self: Self, /) -> Self:
        """..."""
        return type(self)(self._y, 0, self._z)

    @classmethod
    def linear_dependence(cls: type[Self], /, *vectors:Any) -> bool:
        """..."""
        errors = list()
        for v in vectors:
            if type(v) is not cls:
                errors.append(TypeError(v))
        if len(errors):
            raise ExceptionGroup("Non-Vectors given!", errors)
        if len(vectors) > 2:
            return True
        if len(vectors) < 2:
            return not all(vectors)
        v, w = vectors
        return (v._y * w._z) == (v._z * w._y)

    def rotate(self: Self, /, amount: int) -> Self:
        """..."""
        cls = type(self)
        if type(amount) is not int:
            raise TypeError(amount)
        vector = self
        if amount % 2:
            amount += 3
            vector = -vector
        amount %= 6
        if amount == 0:
            return cls(0, vector._y, vector._z)
        if amount == 2:
            return cls(vector._z, 0, vector._y)
        if amount == 4:
            return cls(vector._y, vector._z, 0)
        raise NotImplementedError

    def vflip(self: Self, /) -> Self:
        """..."""
        cls = type(self)
        ans = cls(-self._y, 0, -self._z)
        return ans
