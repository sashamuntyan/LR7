"""
Лабораторна робота № 7. Модуль 2 (Варіант 1).
Рекурсивний алгоритм швидкого сортування (QuickSort) із розбиттям за опорним
елементом (медіана трьох), програмним контролем глибини стека (D <= 1000)
та порівнянням швидкодії з ітеративним аналогом.
Освітній компонент: Програмування на Python.
"""

import random
import sys
import time


class RecursionDepthTracker:
    """Клас моніторингу та захисту глибини рекурсивного стека."""

    def __init__(self, max_allowed_depth: int = 1000):
        self.current_depth = 0
        self.max_observed_depth = 0
        self.max_allowed_depth = max_allowed_depth

    def enter(self) -> None:
        """Фіксує вхід у новий рекурсивний стековий кадр."""
        self.current_depth += 1
        if self.current_depth > self.max_observed_depth:
            self.max_observed_depth = self.current_depth
        if self.current_depth > self.max_allowed_depth:
            raise RecursionError(
                f"Перевищено безпечний ліміт глибини рекурсії: {self.current_depth} > {self.max_allowed_depth}"
            )

    def leave(self) -> None:
        """Фіксує вихід зі стекового кадру при поверненні значення."""
        self.current_depth -= 1


def median_of_three_pivot(arr: list[int]) -> int:
    """Повертає значення опорного елемента за правилом 'медіана трьох' (перший, середній, останній)."""
    first_val = arr[0]
    mid_val = arr[len(arr) // 2]
    last_val = arr[-1]

    candidates = sorted([first_val, mid_val, last_val])
    return candidates[1]


def quicksort_instrumented(arr: list[int], tracker: RecursionDepthTracker) -> list[int]:
    """
    Реалізує рекурсивний алгоритм швидкого сортування (QuickSort)
    із розбиттям за опорним елементом (медіана трьох) та аудитом викликів.
    """
    tracker.enter()
    try:
        # Базовий випадок рекурсії: масив довжиною 0 або 1 є впорядкованим
        if len(arr) <= 1:
            return list(arr)

        # Вибір опорного елемента (Pivot) за правилом медіани трьох
        pivot = median_of_three_pivot(arr)

        # Розбиття на три частини: менші за pivot, рівні pivot, більші за pivot
        less = [x for x in arr if x < pivot]
        equal = [x for x in arr if x == pivot]
        greater = [x for x in arr if x > pivot]

        # Рекурсивне сортування підмасивів та конкатенація результатів
        sorted_left = quicksort_instrumented(less, tracker)
        sorted_right = quicksort_instrumented(greater, tracker)

        return sorted_left + equal + sorted_right
    finally:
        tracker.leave()


def quicksort_iterative(arr: list[int]) -> list[int]:
    """
    Ітеративний аналог швидкого сортування (QuickSort) із використанням
    явного стека діапазонів (медіана трьох для вибору опорного елемента).
    """
    result = list(arr)
    if len(result) <= 1:
        return result

    stack: list[tuple[int, int]] = [(0, len(result) - 1)]

    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        mid = (low + high) // 2
        pivot = median_of_three_pivot([result[low], result[mid], result[high]])

        left = low
        right = high
        while left <= right:
            while result[left] < pivot:
                left += 1
            while result[right] > pivot:
                right -= 1
            if left <= right:
                result[left], result[right] = result[right], result[left]
                left += 1
                right -= 1

        if low < right:
            stack.append((low, right))
        if left < high:
            stack.append((left, high))

    return result


def main() -> None:
    """Головна точка входу для демонстрації та профілювання рекурсивного сортування."""
    print("=" * 80)
    print(f"{'РЕКУРСИВНИЙ АЛГОРИТМ ШВИДКОГО СОРТУВАННЯ (QUICKSORT, ВАРІАНТ 1)':^80}")
    print("=" * 80)

    # Налаштування системного ліміту рекурсії
    system_limit = sys.getrecursionlimit()
    print(f"Системний ліміт глибини стека CPython: {system_limit} кадрів")

    # Генерація випадкового інженерного масиву
    random.seed(2026)
    array_size = 20
    test_array = [random.randint(-100, 100) for _ in range(array_size)]

    print(f"Розмір вхідного масиву N:                 {array_size} елементів")
    print(f"Початковий невідсортований масив:       {test_array}")
    print("-" * 80)

    # Створення об'єкта моніторингу рекурсії з граничною глибиною D <= 1000
    tracker = RecursionDepthTracker(max_allowed_depth=1000)

    t_start = time.perf_counter()
    sorted_array = quicksort_instrumented(test_array, tracker)
    t_rec_elapsed = time.perf_counter() - t_start

    t_iter_start = time.perf_counter()
    sorted_iter_array = quicksort_iterative(test_array)
    t_iter_elapsed = time.perf_counter() - t_iter_start

    # Верифікація коректності результату
    is_correct = (sorted_array == sorted(test_array)) and (sorted_iter_array == sorted(test_array))

    print(f"{'РЕЗУЛЬТАТИ РЕКУРСИВНОГО СОРТУВАННЯ':^80}")
    print("-" * 80)
    print(f"Відсортований масив:                   {sorted_array}")
    print(f"Верифікація коректності:               {str(is_correct).upper()}")
    print(f"Максимальна зафіксована глибина D:     {tracker.max_observed_depth} кадрів (ліміт <= {tracker.max_allowed_depth})")
    print(f"Час виконання рекурсивного QuickSort:  {t_rec_elapsed * 1000:.4f} мс")
    print(f"Час виконання ітеративного QuickSort:  {t_iter_elapsed * 1000:.4f} мс")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()