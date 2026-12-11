"""Пять видов входных наборов. seed не меняет глобальное состояние random."""
import random


def _validate_size(n):
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")


def random_data(n, seed=None):
    """Случайная перестановка чисел от 0 до n-1."""
    data = sorted_data(n)
    random.Random(seed).shuffle(data)
    return data


def sorted_data(n):
    """Возрастающая последовательность. seed принят для общего интерфейса."""
    _validate_size(n)
    return list(range(n))


def reversed_data(n):
    """Убывающая последовательность. seed не влияет на результат."""
    _validate_size(n)
    return list(range(n - 1, -1, -1))


def nearly_sorted_data(n, seed=None):
    """Возрастающий список с небольшим количеством соседних обменов."""
    data = sorted_data(n)
    if n > 1:
        rng = random.Random(seed)
        for i in rng.sample(range(n - 1), max(1, n // 20)):
            data[i], data[i + 1] = data[i + 1], data[i]
    return data


def duplicate_data(n, seed=None):
    """Список случайных чисел из диапазона 0..4 (много повторов)."""
    _validate_size(n)
    rng = random.Random(seed)
    return [rng.randrange(5) for _ in range(n)]
