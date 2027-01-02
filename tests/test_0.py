"""Test the public isometric grid operations."""

from __future__ import annotations

__all__: list[str] = [
    "AxisTest",
    "IndexProtocolTest",
    "RankTest",
    "ReflectTest",
    "RotateTest",
    "VectorArithmeticTest",
    "VectorComplexTest",
    "VectorCoordinatesTest",
]

import cmath
import math
import unittest
from itertools import product
from typing import TYPE_CHECKING, Any, Self

from isometric import Axis, Vector, rank

if TYPE_CHECKING:
    from collections import abc


class Index:
    """Provide an integer through the index protocol for testing."""

    value: int

    def __init__(self: Self, value: int, /) -> None:
        """Store the integer to expose as an index."""
        self.value = value

    def __index__(self: Self, /) -> int:
        """Return the stored integer."""
        return self.value


class AxisTest(unittest.TestCase):
    """Test axis numbering and orientation."""

    def test_axis_numbers_wrap_in_both_directions(self: Self, /) -> None:
        """Check that positive and negative axis numbers wrap modulo three."""
        axis: Axis
        number: int
        offset: int
        prod: abc.Iterable[tuple[int, tuple[int, Axis]]]
        prod = product(
            (-12, -3, 0, 3, 15),
            enumerate((Axis.X, Axis.Y, Axis.Z)),
        )
        for offset, (number, axis) in prod:
            with self.subTest(number=number + offset):
                self.assertIs(Axis(number + offset), axis)

    def test_clock_directions(self: Self, /) -> None:
        """Check the clock hours for both directions of each axis."""
        axis: Axis
        negative: int
        positive: int
        for axis, positive, negative in (
            (Axis.X, 8, 2),
            (Axis.Y, 4, 10),
            (Axis.Z, 12, 6),
        ):
            with self.subTest(axis=axis):
                self.assertEqual(axis.o_clock(), positive)
                self.assertEqual(axis.o_clock(negates=True), negative)


class VectorComplexTest(unittest.TestCase):
    """Test the projection of grid vectors onto the complex plane."""

    def test_unit_z_points_up(self: Self, /) -> None:
        """Verify that the positive Z unit vector maps to the imaginary unit."""
        self.assertEqual(complex(Vector(z=1)), 1j)

    def test_horizontal_components_have_opposite_signs(self: Self, /) -> None:
        """Check that the X and Y unit vectors have opposite real parts."""
        self.assertAlmostEqual(complex(Vector(x=1)), -math.sqrt(3) / 2 - 0.5j)
        self.assertAlmostEqual(complex(Vector(y=1)), math.sqrt(3) / 2 - 0.5j)

    def test_projection_of_mixed_coordinates(self: Self, /) -> None:
        """Check the projections of mixed coordinates and equal coordinates."""
        solution: complex
        solution = 2 * math.sqrt(3) + 3j
        self.assertAlmostEqual(complex(Vector(-2, 2, 3)), solution)
        self.assertEqual(complex(Vector(7, 7, 7)), 0j)


class VectorCoordinatesTest(unittest.TestCase):
    """Test equivalent coordinate triples for the same vector."""

    def test_x_defaults_to_zero(self: Self, /) -> None:
        """Verify that the default triple sets X to zero."""
        self.assertEqual(Vector(2, -1, 4).coordinates(), (0, -3, 2))

    def test_given_x(self: Self, /) -> None:
        """Check the coordinates with X fixed at 3."""
        self.assertEqual(Vector(2, -1, 4).coordinates(Axis.X, 3), (3, 0, 5))

    def test_given_y(self: Self, /) -> None:
        """Check the coordinates with Y fixed at 1."""
        self.assertEqual(Vector(2, -1, 4).coordinates(Axis.Y, 1), (4, 1, 6))

    def test_given_z(self: Self, /) -> None:
        """Check the coordinates with Z fixed at -2."""
        self.assertEqual(
            Vector(2, -1, 4).coordinates(Axis.Z, -2), (-4, -7, -2)
        )

    def test_round_trip_with_fixed_coordinate(self: Self, /) -> None:
        """Verify that fixing any coordinate preserves the vector."""
        axis: Axis
        prod: abc.Iterable[tuple[tuple[int, int, int], Axis, int]]
        result: tuple[int, int, int]
        value: int
        vector: Vector
        xyz: tuple[int, int, int]
        prod = product(
            ((0, 0, 0), (2, -5, 9), (-8, 1, 0), (10**30, 3, -4)),
            Axis,
            (-7, 0, 11),
        )
        for xyz, axis, value in prod:
            vector = Vector(*xyz)
            with self.subTest(xyz=xyz, axis=axis, value=value):
                result = vector.coordinates(axis, value)
                self.assertEqual(result[axis], value)
                self.assertEqual(Vector(*result), vector)

    def test_wrapped_axis_numbers(self: Self, /) -> None:
        """Check that coordinate selection wraps axis numbers modulo three."""
        vector: Vector
        vector = Vector(2, -1, 4)
        self.assertEqual(vector.coordinates(-1), (-2, -5, 0))
        self.assertEqual(vector.coordinates(7), (3, 0, 5))


class VectorArithmeticTest(unittest.TestCase):
    """Test vector equality, hashing, and arithmetic."""

    def test_common_shift_preserves_equality_and_hash(self: Self, /) -> None:
        """Check that a common shift preserves equality and hashing."""
        shifted: Vector
        vector: Vector
        vector = Vector(2, -1, 4)
        shifted = Vector(-3, -6, -1)
        self.assertEqual(vector, shifted)
        self.assertEqual({vector: "point"}[shifted], "point")
        self.assertEqual(Vector(6, 6, 6), Vector())

    def test_distinct_values(self: Self, /) -> None:
        """Distinguish unequal vectors and reject equality with tuples."""
        vector: Vector
        vector = Vector(2, 3)
        self.assertNotEqual(vector, Vector(1, 3))
        self.assertNotEqual(vector, Vector(2, 4))
        self.assertNotEqual(vector, (2, 3))

    def test_sum_and_difference(self: Self, /) -> None:
        """Verify that sums and differences leave both operands unchanged."""
        left: Vector
        right: Vector
        left = Vector(2, -1, 4)
        right = Vector(-3, 5, 1)
        self.assertEqual(left + right, Vector(-1, 4, 5))
        self.assertEqual(left - right, Vector(5, -6, 3))
        self.assertEqual(right - left, Vector(-5, 6, -3))
        self.assertEqual(left, Vector(2, -1, 4))
        self.assertEqual(right, Vector(-3, 5, 1))

    def test_additive_identities(self: Self, /) -> None:
        """Check addition of zero, self-subtraction, and additive inverses."""
        vector: Vector
        vector = Vector(-5, 4, 7)
        self.assertEqual(vector + Vector(), vector)
        self.assertEqual(vector - vector, Vector())
        self.assertEqual(-vector, Vector(5, -4, -7))
        self.assertEqual(vector + (-vector), Vector())

    def test_scalar_multiplication_on_both_sides(self: Self, /) -> None:
        """Verify that integer scaling works in either operand order."""
        factor: int
        solution: Vector
        vector: Vector
        vector = Vector(2, -1, 3)
        for factor, solution in (
            (0, Vector()),
            (1, vector),
            (-2, Vector(-4, 2, -6)),
            (3, Vector(6, -3, 9)),
        ):
            with self.subTest(factor=factor):
                self.assertEqual(vector * factor, solution)
                self.assertEqual(factor * vector, solution)

    def test_unsupported_operands(self: Self, /) -> None:
        """Check that unsupported arithmetic operands raise TypeError."""
        integer: Any
        scalar: Any
        vector: Vector
        integer = 1
        scalar = 1.5
        vector = Vector(1)
        with self.assertRaises(TypeError):
            vector + integer
        with self.assertRaises(TypeError):
            vector - integer
        with self.assertRaises(TypeError):
            vector * scalar
        with self.assertRaises(TypeError):
            scalar * vector


class IndexProtocolTest(unittest.TestCase):
    """Test how vector operations handle integer arguments."""

    def test_index_objects(self: Self, /) -> None:
        """Verify that vector operations accept objects implementing __index__."""
        vector: Vector
        vector = Vector(Index(2), Index(-1), Index(4))
        self.assertEqual(vector, Vector(2, -1, 4))
        self.assertEqual(vector.coordinates(Index(1), Index(1)), (4, 1, 6))
        self.assertEqual(vector * Index(-2), Vector(-4, 2, -8))
        self.assertEqual(Index(3) * vector, Vector(6, -3, 12))
        self.assertEqual(vector.rotate(Index(3)), -vector)
        self.assertEqual(vector.reflect(Index(6)), Vector(-1, 2, 4))

    def test_floats_are_rejected_even_when_integral(self: Self, /) -> None:
        """Check that even whole-valued floats raise TypeError."""
        name: str
        scalar: Any
        vector: Vector
        scalar = 1.0
        for name in ("x", "y", "z"):
            with self.subTest(name=name), self.assertRaises(TypeError):
                Vector(**{name: scalar})
        vector = Vector(2, 3)
        with self.assertRaises(TypeError):
            vector.coordinates(scalar)
        with self.assertRaises(TypeError):
            vector.coordinates(value=scalar)
        with self.assertRaises(TypeError):
            vector.rotate(scalar)
        with self.assertRaises(TypeError):
            vector.reflect(scalar)


class ReflectTest(unittest.TestCase):
    """Test reflections across lines through the origin."""

    def test_reflect(self: Self, /) -> None:
        """Check that the seven o'clock mirror maps positive X to negative Z."""
        answer: Vector
        solution: Vector
        vector: Vector
        vector = Vector(x=42)
        answer = vector.reflect(o_clock=7)
        solution = Vector(z=-42)
        self.assertEqual(answer, solution)

    def test_default_mirror_swaps_x_and_y(self: Self, /) -> None:
        """Check that the default reflection exchanges X and Y."""
        self.assertEqual(Vector(2, 5, -1).reflect(), Vector(5, 2, -1))

    def test_clock_mirrors(self: Self, /) -> None:
        """Check mirror directions and verify that reflecting twice restores the vector."""
        aligned: complex
        answer: Vector
        direction: complex
        hour: int
        solution: complex
        vector: Vector
        vector = Vector(3, -2, 1)
        for hour in range(-6, 13):
            with self.subTest(hour=hour):
                # Align the mirror with the real axis, conjugate, then undo.
                direction = cmath.rect(1, math.radians(90 - 30 * hour))
                aligned = complex(vector) / direction
                solution = direction * aligned.conjugate()
                answer = vector.reflect(o_clock=hour)
                self.assertAlmostEqual(complex(answer), solution)
                self.assertEqual(answer.reflect(o_clock=hour), vector)


class RotateTest(unittest.TestCase):
    """Test rotations about the origin."""

    def test_rotate(self: Self, /) -> None:
        """Verify that one rotation step maps positive X to negative Z."""
        answer: Vector
        solution: Vector
        vector: Vector
        vector = Vector(x=42)
        answer = vector.rotate(half_axes=1)
        solution = Vector(z=-42)
        self.assertEqual(answer, solution)

    def test_default_rotation(self: Self, /) -> None:
        """Check that the default rotation leaves the vector unchanged."""
        vector: Vector
        vector = Vector(-5, 7, 2)
        self.assertEqual(vector.rotate(), vector)

    def test_counterclockwise_sixty_degree_steps(self: Self, /) -> None:
        """Check 60-degree counterclockwise steps and their inverses."""
        angle: float
        answer: Vector
        solution: complex
        steps: int
        vector: Vector
        vector = Vector(3, -2, 1)
        for steps in range(-12, 13):
            with self.subTest(steps=steps):
                angle = math.radians(60 * steps)
                solution = complex(vector) * cmath.rect(1, angle)
                answer = vector.rotate(half_axes=steps)
                self.assertAlmostEqual(complex(answer), solution)
                self.assertEqual(answer.rotate(half_axes=-steps), vector)


class RankTest(unittest.TestCase):
    """Test the dimension of the span of grid vectors."""

    def test_empty_and_zero_vectors(self: Self, /) -> None:
        """Check that empty input and zero vectors have rank zero."""
        self.assertEqual(rank(), 0)
        self.assertEqual(rank(Vector(), Vector(-3, -3, -3)), 0)

    def test_collinear_vectors_with_zeros(self: Self, /) -> None:
        """Verify that adding zeros to a rank-one set preserves its rank."""
        vector: Vector
        vectors: tuple[Vector, ...]
        for vector in (Vector(1), Vector(y=1), Vector(2, -3, 1)):
            with self.subTest(xyz=vector.coordinates()):
                self.assertEqual(rank(vector), 1)
                vectors = (Vector(), vector, Vector(), -2 * vector)
                self.assertEqual(rank(*vectors), 1)

    def test_independent_vector_after_dependent_prefix(self: Self, /) -> None:
        """Check that a second independent direction raises the rank to two."""
        x: Vector
        y: Vector
        z: Vector
        x, y, z = Vector(x=1), Vector(y=1), Vector(z=1)
        self.assertEqual(rank(Vector(), x, -x, y), 2)
        self.assertEqual(rank(x, y, z), 2)

    def test_nearly_parallel_integer_vectors(self: Self, /) -> None:
        """Verify rank two for large integer vectors with determinant one."""
        n: int
        # The determinant is exactly one even beyond float precision.
        n = 10**30
        self.assertEqual(rank(Vector(n, n - 1), Vector(n + 1, n)), 2)


if __name__ == "__main__":
    unittest.main()
