class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return f"{self.name}, {self.age} лет, зарплата {self.salary}"


class PowersOfTwo:
    def __init__(self):
        self.exponent = 0

    def __iter__(self):
        return self

    def __next__(self):
        result = 2 ** self.exponent
        self.exponent += 1
        return result


powers = PowersOfTwo()
for _ in range(10):
    print(next(powers))

