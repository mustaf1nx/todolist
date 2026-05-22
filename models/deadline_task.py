"""Подкласс задачи с дедлайном."""

import re
from models.task import Task


class DeadlineTask(Task):
    """Задача с обязательным дедлайном в формате dd.mm.yyyy.

    Наследуется от Task, добавляет атрибут deadline и валидацию формата
    через регулярное выражение.

    Attributes:
        deadline (str): Дата дедлайна в формате 'dd.mm.yyyy'.
    """

    DEADLINE_PATTERN = r"^\d{2}\.\d{2}\.\d{4}$"

    def __init__(self, title, deadline, priority=2, done=False, tags=None):
        """Создаёт задачу с дедлайном.

        Args:
            title: Название задачи.
            deadline: Дата в формате 'dd.mm.yyyy', например '20.05.2026'.
            priority: Приоритет (1-3).
            done: Флаг выполнения.
            tags: Теги задачи.

        Raises:
            ValueError: Если дедлайн не соответствует формату или приоритет неверный.
        """
        if not re.match(self.DEADLINE_PATTERN, deadline):
            raise ValueError(
                f"Дедлайн должен быть в формате dd.mm.yyyy, а не '{deadline}'"
            )
        super().__init__(title, priority, done, tags)
        self.deadline = deadline

    def __str__(self):
        """Возвращает строковое представление с приклеенным дедлайном."""
        base = super().__str__()
        return f"{base} дедлайн до {self.deadline}"

    def to_dict(self):
        """Сериализует задачу в словарь с указанием типа и дедлайна."""
        data = super().to_dict()
        data["type"] = "DeadlineTask"
        data["deadline"] = self.deadline
        return data

    @classmethod
    def from_dict(cls, data):
        """Восстанавливает DeadlineTask из словаря.

        Args:
            data: Словарь с полями title, deadline, priority, done, tags.

        Returns:
            DeadlineTask: Новый объект задачи с дедлайном.
        """
        return cls(
            title=data["title"],
            deadline=data["deadline"],
            priority=data["priority"],
            done=data["done"],
            tags=data.get("tags", []),
        )