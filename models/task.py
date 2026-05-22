"""Базовый класс задачи для to-do приложения."""

VALID_PRIORITIES = (1, 2, 3)
PRIORITY_LABELS = {1: "HIGH", 2: "MED", 3: "LOW"}


class Task:
    """Базовая задача в to-do списке.

    Attributes:
        title (str): Название задачи.
        priority (int): Приоритет от 1 (высокий) до 3 (низкий).
        done (bool): Флаг выполнения задачи.
        tags (set[str]): Множество тегов-меток.
    """

    def __init__(self, title, priority=2, done=False, tags=None):
        """Создаёт новую задачу.

        Args:
            title: Название задачи.
            priority: Приоритет (1=высокий, 2=средний, 3=низкий). По умолчанию 2.
            done: Выполнена ли задача. По умолчанию False.
            tags: Итерируемое со строками-тегами. По умолчанию пусто.

        Raises:
            ValueError: Если приоритет не в (1, 2, 3).
        """
        if priority not in VALID_PRIORITIES:
            raise ValueError(
                f"Приоритет должен быть {VALID_PRIORITIES}, а не {priority}"
            )
        self.title = title
        self.priority = priority
        self.done = done
        self.tags = set(tags) if tags else set()

    def __str__(self):
        """Возвращает читаемое представление задачи для вывода в консоль."""
        mark = "[x]" if self.done else "[ ]"
        label = PRIORITY_LABELS[self.priority]
        result = f"{mark} [{label}] {self.title}"
        if self.tags:
            result += " " + " ".join(f"#{t}" for t in self.tags)
        return result

    def to_dict(self):
        """Сериализует задачу в словарь, пригодный для JSON.

        Returns:
            dict: Словарь со всеми полями задачи (теги преобразуются в список).
        """
        return {
            "title": self.title,
            "priority": self.priority,
            "done": self.done,
            "tags": list(self.tags),
        }

    @classmethod
    def from_dict(cls, data):
        """Восстанавливает объект задачи из словаря.

        Args:
            data: Словарь с полями title, priority, done, tags.

        Returns:
            Task: Новый объект задачи.
        """
        return cls(
            title=data["title"],
            priority=data["priority"],
            done=data["done"],
            tags=data.get("tags", []),
        )