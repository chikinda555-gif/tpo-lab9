"""Бизнес-логика для ЛР 6."""


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("деление на ноль")
        return a / b

    def is_prime_number(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 2:
            return False
        for divisor in range(2, int(n ** 0.5) + 1):
            if n % divisor == 0:
                return False
        return True
