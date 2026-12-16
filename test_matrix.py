import unittest

from matrix import Matrix, Vector, sort_by_trace


class TestMatrix(unittest.TestCase):
    def test_add(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a.add(b).data, [[6, 8], [10, 12]])

    def test_multiply(self):
        a = Matrix([[1, 2, 3], [4, 5, 6]])
        b = Matrix([[1, 2], [3, 4], [5, 6]])
        self.assertEqual(a.multiply(b).data, [[22, 28], [49, 64]])

    def test_trace(self):
        a = Matrix([[2, 7], [5, -3]])
        self.assertEqual(a.trace(), -1)

    def test_sort_by_trace(self):
        a = Matrix([[2, 1], [0, 3]])
        b = Matrix([[-1, 9], [8, 0]])
        c = Matrix([[1, 2], [3, 1]])
        self.assertEqual(sort_by_trace([a, b, c]), [b, c, a])

    def test_vector(self):
        a = Matrix([[1, 2], [3, 4]])
        v = Vector([2, 3])
        self.assertIsInstance(v, Matrix)
        self.assertEqual(a.multiply(v).data, [[8], [18]])

    def test_wrong_sizes(self):
        a = Matrix([[1, 2]])
        b = Matrix([[3]])
        with self.assertRaises(ValueError):
            a.add(b)
        with self.assertRaises(ValueError):
            a.multiply(b)
        with self.assertRaises(ValueError):
            a.trace()


if __name__ == "__main__":
    unittest.main()
