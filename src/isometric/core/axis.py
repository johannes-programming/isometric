"""Define the grid axes and their clock directions."""

from __future__ import annotations

__all__: list[str] = ["Axis"]

import enum
from typing import Literal, Self


class Axis(enum.IntEnum):
    """Represent the X, Y, and Z axes by the integers 0, 1, and 2."""

    X = 0
    Y = 1
    Z = 2

    @classmethod
    def _missing_(cls: type[Self], /, value: object) -> Self | None:
        """Wrap integer values modulo three and return None for other types."""
        if isinstance(value, int):
            return cls(value % 3)
        else:
            return None

    def o_clock(
        self: Self,
        /,
        *,
        negates: bool = False,
    ) -> Literal[2, 4, 6, 8, 10, 12]:
        """Return the clock hour for the axis or its opposite if negated."""
        if self == Axis.Z:
            return 6 if negates else 12
        if self == Axis.Y:
            return 10 if negates else 4
        return 2 if negates else 8
