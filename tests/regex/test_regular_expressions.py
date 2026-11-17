"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from regex import RegularExpression


class TestRegularExpressions(unittest.TestCase):
    """Check expression factories, simplification, rendering, and equality."""

    def test_symbol_factories(
            self
        ) -> None:
        """Verify the a, b, epsilon, and empty-set factories."""
        self.assertEqual(str(RegularExpression.a()), "a")
        self.assertEqual(str(RegularExpression.b()), "b")
        self.assertEqual(str(RegularExpression.epsilon()), "e")
        self.assertEqual(str(RegularExpression.empty_set()), "es")

    def test_union_simplification_and_equality(
            self
        ) -> None:
        """Verify union formatting, identity simplification, and equality."""
        a = RegularExpression.a()
        b = RegularExpression.b()

        self.assertEqual(str(a.union(b)), "aUb")
        self.assertEqual(a.union(a), a)
        self.assertEqual(
            RegularExpression.empty_set().union(a),
            a,
        )
        self.assertEqual(a.union(b), b.union(a))
        self.assertIn(str(a.union(b).union(a)), ["aUb", "bUa"])

    def test_concatenation_simplification(
            self
        ) -> None:
        """Verify concatenation identity and empty-set simplifications."""
        a = RegularExpression.a()
        b = RegularExpression.b()
        epsilon = RegularExpression.epsilon()
        empty_set = RegularExpression.empty_set()

        self.assertEqual(str(a.concatenate(b)), "ab")
        self.assertEqual(epsilon.concatenate(a), a)
        self.assertEqual(a.concatenate(epsilon), a)
        self.assertEqual(str(empty_set.concatenate(a)), "es")
        self.assertEqual(str(a.concatenate(empty_set)), "es")

    def test_kleene_star_simplification(
            self
        ) -> None:
        """Verify star rendering and simplification identities."""
        a = RegularExpression.a()
        union = a.union(RegularExpression.b())

        self.assertEqual(str(a.kleene_star()), "a*")
        self.assertEqual(str(a.kleene_star().kleene_star()), "a*")
        self.assertEqual(str(RegularExpression.empty_set().kleene_star()), "e")
        self.assertEqual(str(RegularExpression.epsilon().kleene_star()), "e")
        self.assertEqual(str(union.kleene_star()), "(aUb)*")

    def test_precedence_parentheses(
            self
        ) -> None:
        """Verify parentheses preserve union and concatenation precedence."""
        a = RegularExpression.a()
        b = RegularExpression.b()
        union = a.union(b)
        concatenation = a.concatenate(b)

        self.assertEqual(str(union.concatenate(a)), "(aUb)a")
        self.assertEqual(str(a.concatenate(union)), "a(aUb)")
        self.assertEqual(str(concatenation.kleene_star()), "(ab)*")
        self.assertEqual(str(a.kleene_star().concatenate(b)), "a*b")

    def test_type_and_predicate_validation(
            self
        ) -> None:
        """Verify invalid operands and expression predicates behave correctly."""
        with self.assertRaises(TypeError):
            RegularExpression.a().union("b")  # type: ignore[arg-type]

        with self.assertRaises(TypeError):
            RegularExpression.a().concatenate("b")  # type: ignore[arg-type]

        with self.assertRaises(TypeError):
            RegularExpression("a")  # type: ignore[arg-type]

        self.assertTrue(RegularExpression.epsilon().is_epsilon())
        self.assertFalse(RegularExpression.a().is_epsilon())
        self.assertTrue(RegularExpression.empty_set().is_empty_set())
        self.assertFalse(RegularExpression.a().is_empty_set())
        self.assertFalse(RegularExpression.a() == "a")


if __name__ == "__main__":
    unittest.main()
