def sum_even(numbers):
    """Возвращает сумму чётных чисел списка (0, если их нет)."""
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total


if __name__ == "__main__":
    line = input("Введите целые числа через пробел: ")
    numbers = [int(item) for item in line.split()]
    print("Сумма чётных чисел:", sum_even(numbers))
