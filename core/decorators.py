"""Декораторы для отслеживания действий над задачами."""

from datetime import datetime
from functools import wraps


def log_action(func):
    """Декоратор: записывает в log.txt информацию о каждом вызове функции.

    Логируется временная метка, имя функции и её аргументы (без self).
    Используется для отслеживания изменений в списке задач.

    Args:
        func: Оборачиваемая функция или метод.

    Returns:
        Функция-обёртка с тем же интерфейсом, что и оригинал.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        result = func(*args, **kwargs)
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {func.__name__}({args[1:]}, {kwargs})\n")
        return result

    return wrapper