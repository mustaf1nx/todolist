"""Подкласс задачи с повторением (ежедневно/еженедельно/ежемесячно)."""

from models.task import Task


class RecurringTask(Task):
    """Повторяющаяся задача с заданной периодичностью.

    Наследуется от Task, добавляет атрибут period.

    Attributes:
        period (str): Период повторения ('daily', 'weekly', 'monthly').
    """

    def __init__(self, title, period, priority=2, done=False, tags=None):
        """Создаёт повторяющуюся задачу.

        Args:
            title: Название задачи.
            period: Период повторения ('daily', 'weekly', 'monthly').
            priority: Приоритет (1-3).
            done: Флаг выполнения.
            tags: Теги задачи.
        """
        super().__init__(title, priority, done, tags)
        self.period = period

    def __str__(self):
        """Возвращает строковое представление с указанием периода."""
        base = super().__str__()
        return f"{base} 🔁 {self.period}"

    def to_dict(self):
        """Сериализует задачу в словарь с указанием типа и периода."""
        data = super().to_dict()
        data["type"] = "RecurringTask"
        data["period"] = self.period
        return data

    @classmethod
    def from_dict(cls, data):
        """Восстанавливает RecurringTask из словаря."""
        return cls(
            title=data["title"],
            period=data["period"],
            priority=data["priority"],
            done=data["done"],
            tags=data.get("tags", []),
        )