import random


class Generator:
    def generate(self, count):
        numbers = []
        for i in range(count):
            numbers.append(random.randint(1, 9))
        return numbers


class Splitter:
    def split(self, matrix):
        result = []
        size = len(matrix)

        for row in matrix:
            result.append(row)

        for col in range(size):
            column = []
            for row in range(size):
                column.append(matrix[row][col])
            result.append(column)

        diagonal1 = []
        for i in range(size):
            diagonal1.append(matrix[i][i])
        result.append(diagonal1)

        diagonal2 = []
        for i in range(size):
            diagonal2.append(matrix[i][size - 1 - i])
        result.append(diagonal2)

        return result


class Verifier:
    def verify(self, lists):
        first_sum = sum(lists[0])

        for lst in lists:
            if sum(lst) != first_sum:
                return False

        return True


class MagicSquareGenerator:
    def generate(self, size):
        g = Generator()
        s = Splitter()
        v = Verifier()

        while True:
            numbers = g.generate(size * size)
            
            matrix = []
            for i in range(size):
                row = numbers[i * size : (i + 1) * size]
                matrix.append(row)

            all_lists = s.split(matrix)

            if v.verify(all_lists):
                return matrix


gen = MagicSquareGenerator()
square = gen.generate(3)

print("Maagiline ruut:")
for row in square:
    print(row)