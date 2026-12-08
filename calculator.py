"""Учебный калькулятор для лабораторной работы № 6."""

import argparse
from math import isqrt


class Calculator:
    @staticmethod
    def add(left: int | float, right: int | float) -> int | float:
        """Вернуть сумму двух чисел."""
        return left + right

    @staticmethod
    def divide(dividend: int | float, divisor: int | float) -> float:
        """Вернуть частное. Деление на ноль вызывает ZeroDivisionError."""
        return dividend / divisor

    @staticmethod
    def is_prime_number(number: int) -> bool:
        """Проверить, является ли целое число простым."""
        if number < 2:
            return False
        if number % 2 == 0:
            return number == 2

        for divisor in range(3, isqrt(number) + 1, 2):
            if number % divisor == 0:
                return False
        return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Учебный калькулятор")
    commands = parser.add_subparsers(dest="operation", required=True)

    for operation, description in (
        ("add", "Сложить два целых числа"),
        ("divide", "Разделить два целых числа"),
    ):
        command = commands.add_parser(operation, help=description)
        command.add_argument("left", type=int)
        command.add_argument("right", type=int)

    prime = commands.add_parser("prime", help="Проверить целое число на простоту")
    prime.add_argument("number", type=int)

    args = parser.parse_args()
    if args.operation == "prime":
        print(Calculator.is_prime_number(args.number))
    elif args.operation == "add":
        print(Calculator.add(args.left, args.right))
    else:
        try:
            print(Calculator.divide(args.left, args.right))
        except ZeroDivisionError:
            parser.error("деление на ноль")


if __name__ == "__main__":
    main()
