"""
Лабораторна робота № 7. Модуль 1 (Варіант 1).
Варіативні сигнатури функцій (*args, **kwargs), валідація параметрів
та багатокритеріальне сортування через lambda-вирази.
Освітній компонент: Програмування на Python.
"""

import sys
import time
from typing import Any


def aggregate_node_telemetry(*packets: tuple, **options: Any) -> list[dict]:
    """
    Приймає варіативну кількість телеметричних пакетів вузлів (*args) та опції конфігурації (**kwargs).
    Кожен пакет має формат: (node_id: str, priority: int, timestamp: float, metric_value: float).
    """
    # Зчитування конфігураційних опцій зі значеннями за замовчуванням
    min_priority = options.get("min_priority", 1)
    max_timestamp = options.get("max_timestamp", float("inf"))

    validated_records = []

    for idx, raw_pkt in enumerate(packets, start=1):
        # Валідація структури кортежу
        if not isinstance(raw_pkt, tuple) or len(raw_pkt) != 4:
            print(f"Попередження: Пакет #{idx} має некоректну структуру і проігнорований.")
            continue

        node_id, priority, timestamp, metric_value = raw_pkt

        # Валідація типів даних полів
        if not (
            isinstance(priority, int)
            and not isinstance(priority, bool)
            and isinstance(timestamp, (int, float))
            and isinstance(metric_value, (int, float))
        ):
            print(f"Помилка валідації: Пакет #{idx} містить некоректні числові типи.")
            continue

        # Фільтрація за граничними інженерними умовами (**kwargs)
        if priority < min_priority:
            continue
        if timestamp > max_timestamp:
            continue

        # Формування структурованого словника
        record = {
            "node_id": str(node_id),
            "priority": int(priority),
            "timestamp": float(timestamp),
            "metric_value": float(metric_value),
        }
        validated_records.append(record)

    return validated_records


def main() -> None:
    """Головна функція демонстрації функціональних сигнатур та сортування."""
    print("=" * 80)
    print(f"{'АГРЕГАЦІЯ ТЕЛЕМЕТРІЇ ВУЗЛІВ ТА LAMBDA-СОРТУВАННЯ (ВАРІАНТ 1)':^80}")
    print("=" * 80)

    # Сирий масив телеметричних пакетів від мережевих вузлів
    # Формат: (node_id, priority, timestamp, metric_value)
    raw_packet_stream = (
        ("NODE-03", 2, 1045.2, 64.5),
        ("NODE-01", 5, 1012.8, 91.2),
        ("NODE-04", 1, 1005.0, 22.0),  # Буде відфільтровано за пріоритетом (< 2)
        ("NODE-02", 5, 1008.4, 88.7),  # Вищий пріоритет і менший Timestamp ніж у NODE-01
        ("NODE-05", 3, 1030.1, 53.4),
        ("NODE-06", 4, 2500.0, 77.1),  # Буде відфільтровано за Timestamp (> 2000.0)
        ("NODE-07", 2, 1019.6, 61.0),  # Однаковий пріоритет з NODE-03, але менший Timestamp
    )

    # 1. Виклик функції з розпакуванням кортежу (*args) та передачею опцій (**kwargs)
    filtered_data = aggregate_node_telemetry(
        *raw_packet_stream,
        min_priority=2,
        max_timestamp=2000.0,
    )

    print(f"Вхідний потік: {len(raw_packet_stream)} пакетів. Пройшли валідацію: {len(filtered_data)} пакетів.\n")

    # 2. Багатокритеріальне сортування за допомогою функції sorted та lambda
    # Критерій 1: Пріоритет за спаданням (-item['priority'])
    # Критерій 2: Часова мітка Timestamp за зростанням (item['timestamp'])
    sorted_telemetry = sorted(
        filtered_data,
        key=lambda item: (-item["priority"], item["timestamp"])
    )

    # 3. Виведення результатів за допомогою f-strings
    print(f"| {'№':^4} | {'Вузол (Node ID)':^18} | {'Пріоритет':^12} | {'Timestamp (с)':^16} | {'Значення':^14} |")
    print("-" * 80)
    for idx, rec in enumerate(sorted_telemetry, start=1):
        print(
            f"| {idx:^4d} | {rec['node_id']:<18} | {rec['priority']:^12d} | "
            f"{rec['timestamp']:^16.1f} | {rec['metric_value']:^14.2f} |"
        )
    print("=" * 80 + "\n")


if __name__ == "__main__":
    t_start = time.perf_counter()
    main()
    t_elapsed = time.perf_counter() - t_start
    print(f"Час виконання функціонального конвеєра: {t_elapsed * 1000:.3f} мс\n")