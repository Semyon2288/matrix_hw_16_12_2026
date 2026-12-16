class Matrix:
    """Матрица, заданная списком строк одинаковой длины."""

    def __init__(self, data):
        if not data or not data[0]:
            raise ValueError("Матрица не может быть пустой")

        self.rows = len(data)
        self.cols = len(data[0])
        for row in data:
            if len(row) != self.cols:
                raise ValueError("Строки должны быть одинаковой длины")
        self.data = data

    def add(self, other):
        """Возвращает сумму двух матриц одинакового размера."""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Размеры матриц должны совпадать")

        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)

    def multiply(self, other):
        """Возвращает произведение матриц.

        Число столбцов первой матрицы должно совпадать с числом строк второй.
        """
        if self.cols != other.rows:
            raise ValueError("Матрицы нельзя перемножить")

        result = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                value = 0
                for k in range(self.cols):
                    value += self.data[i][k] * other.data[k][j]
                row.append(value)
            result.append(row)
        return Matrix(result)

    def trace(self):
        """Возвращает сумму элементов главной диагонали квадратной матрицы."""
        if self.rows != self.cols:
            raise ValueError("След определён только для квадратной матрицы")

        total = 0
        for i in range(self.rows):
            total += self.data[i][i]
        return total


class Vector(Matrix):
    """Вектор-столбец, заданный списком чисел."""

    def __init__(self, values):
        data = []
        for value in values:
            data.append([value])
        super().__init__(data)


def sort_by_trace(matrices):
    """Возвращает новый список квадратных матриц по возрастанию следа."""
    return sorted(matrices, key=Matrix.trace)
