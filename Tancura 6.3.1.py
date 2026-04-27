import math
class Rational:
    def __eq__(self, other):
        if isinstance(other, Rational):
            return self.n == other.n and self.d == other.d
        return False
    def __init__(self, a, b=None):
        if b is not None:
            self.n = int(a)
            self.d = int(b)
        else:
            if isinstance(a, str):
                parts = a.split('/')
                self.n = int(parts[0])
                self.d = int(parts[1])
            elif isinstance(a, Rational):
                self.n = a.n
                self.d = a.d
            else:
                raise ValueError("Невірний аргумент")
        if self.d == 0:
            raise ZeroDivisionError("Знаменник не може бути 0")
        self._reduce()
    def _reduce(self):
        g = math.gcd(self.n, self.d)
        self.n //= g
        self.d //= g
        if self.d < 0:
            self.n *= -1
            self.d *= -1
    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other, 1)
        return Rational(self.n * other.d + other.n * self.d, self.d * other.d)
    def __str__(self):
        return f"{self.n}/{self.d}"
    def __call__(self):
        return self.n / self.d
class RationalList:
    def __init__(self):
        self.__data = []
    def __setitem__(self, index, value):
        if isinstance(value, int):
            value = Rational(value, 1)
        if not isinstance(value, Rational):
            raise TypeError("Тільки Rational або int")
        if index < len(self.__data):
            self.__data[index] = value
        else:
            raise IndexError("Немає такого індексу")
    def __getitem__(self, index):
        return self.__data[index]

    def append(self, value):
        if isinstance(value, int):
            value = Rational(value, 1)
        if not isinstance(value, Rational):
            raise TypeError("Тільки Rational або int")

        if value not in self.__data:
            self.__data.append(value)
    def __len__(self):
        return len(self.__data)
    def __add__(self, other):
        result = RationalList()
        result.__data = self.__data.copy()
        if isinstance(other, RationalList):
            result.__data += other.__data
        elif isinstance(other, int):
            result.__data.append(Rational(other, 1))
        elif isinstance(other, Rational):
            result.__data.append(other)
        else:
            raise TypeError("Невірний тип")
        return result
    def __iadd__(self, other):
        if isinstance(other, RationalList):
            self.__data += other.__data
        elif isinstance(other, int):
            self.__data.append(Rational(other, 1))
        elif isinstance(other, Rational):
            self.__data.append(other)
        else:
            raise TypeError("Невірний тип")

        return self
    def __iter__(self):
        sorted_data = sorted(self.__data, key=lambda x: (-x.d, -x.n))
        yield from sorted_data
    def sum(self):
        result = Rational(0, 1)
        for x in self.__data:
            result = result + x
        return result
    def __str__(self):
        return " ".join(str(x) for x in self.__data)
def read_file(filename):
    rlist = RationalList()

    with open(filename, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            for val in parts:
                if '/' in val:
                    rlist.append(Rational(val))
                else:
                    rlist.append(Rational(int(val), 1))

    return rlist
if __name__ == '__main__':
    files = ["input01 (2).txt", "input02 (1).txt", "input03 (1).txt"]

    for file in files:
        rlist = read_file(file)

        print("\nФайл:", file)
        print("Список:", rlist)

        total = rlist.sum()
        print("Сума:", total, "=", total())

        print("Ітерація:")
        for x in rlist:
            print(x, end=" ")
        print()