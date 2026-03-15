"""
array_matrix.py

Implements basic array and matrix operations from scratch.

Run:
    python array_matrix.py
"""

from typing import Any, List


class CustomArray:
    def __init__(self):
        self.data = []

    def insert(self, index: int, value: Any) -> None:
        if index < 0 or index > len(self.data):
            raise IndexError("Index out of bounds.")
        self.data = self.data[:index] + [value] + self.data[index:]

    def delete(self, index: int) -> Any:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds.")
        value = self.data[index]
        self.data = self.data[:index] + self.data[index + 1:]
        return value

    def access(self, index: int) -> Any:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds.")
        return self.data[index]

    def update(self, index: int, value: Any) -> None:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds.")
        self.data[index] = value

    def __str__(self):
        return str(self.data)


class Matrix:
    def __init__(self, rows: int, cols: int, default: Any = 0):
        self.rows = rows
        self.cols = cols
        self.data = [[default for _ in range(cols)] for _ in range(rows)]

    def set_item(self, row: int, col: int, value: Any) -> None:
        self._validate_indices(row, col)
        self.data[row][col] = value

    def get_item(self, row: int, col: int) -> Any:
        self._validate_indices(row, col)
        return self.data[row][col]

    def _validate_indices(self, row: int, col: int) -> None:
        if row < 0 or row >= self.rows or col < 0 or col >= self.cols:
            raise IndexError("Matrix indices out of bounds.")

    def __str__(self):
        return "\n".join(str(row) for row in self.data)


if __name__ == "__main__":
    arr = CustomArray()
    arr.insert(0, 10)
    arr.insert(1, 20)
    arr.insert(1, 15)
    print("Array after insertions:", arr)
    print("Access index 1:", arr.access(1))
    arr.update(1, 99)
    print("After update:", arr)
    arr.delete(0)
    print("After deletion:", arr)

    print("\nMatrix Example:")
    matrix = Matrix(2, 3)
    matrix.set_item(0, 0, 5)
    matrix.set_item(1, 2, 9)
    print(matrix)
    print("Item at (1,2):", matrix.get_item(1, 2))