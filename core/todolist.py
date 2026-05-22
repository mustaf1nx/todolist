"""Контейнер для управления списком задач и его операций."""

import json
import csv
import os

from models.task import Task
from models.deadline_task import DeadlineTask
from models.recurring_task import RecurringTask
from core.decorators import log_action


class ToDoList:
    """Контейнер для управления списком задач.

    Хранит задачи разных типов (Task, DeadlineTask, RecurringTask),
    поддерживает добавление, удаление, отметку о выполнении, фильтрацию
    по тегам, сохранение и загрузку из JSON, экспорт в CSV.

    Attributes:
        tasks (list): Список объектов задач.
    """

    def __init__(self):
        """Создаёт пустой список задач."""
        self.tasks = []

    def __iter__(self):
        """Делает объект ToDoList итерируемым через `for task in todo`."""
        return iter(self.tasks)

    def add(self, title, priority=2):
        """Создаёт обычную задачу и добавляет её в список.

        Args:
            title: Название задачи.
            priority: Приоритет (1-3). По умолчанию 2.
        """
        task = Task(title, priority)
        self.tasks.append(task)

    @log_action
    def add_task(self, task):
        """Добавляет готовый объект задачи в список.

        Args:
            task: Объект Task или его подкласса.
        """
        self.tasks.append(task)

    @log_action
    def delete(self, index):
        """Удаляет задачу по индексу. Молча игнорирует неверный индекс.

        Args:
            index: Индекс задачи в списке.
        """
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    @log_action
    def mark_done(self, index):
        """Отмечает задачу как выполненную.

        Args:
            index: Индекс задачи.
        """
        if 0 <= index < len(self.tasks):
            self.tasks[index].done = True

    @log_action
    def set_priority(self, index, priority):
        """Меняет приоритет задачи.

        Args:
            index: Индекс задачи.
            priority: Новый приоритет (1-3).
        """
        if 0 <= index < len(self.tasks) and priority in (1, 2, 3):
            self.tasks[index].priority = priority

    def show(self):
        """Выводит все задачи в порядке добавления."""
        if not self.tasks:
            print("(список пуст)")
            return
        for i, task in enumerate(self.tasks):
            print(f"{i}. {task}")

    def show_sorted(self):
        """Выводит задачи, отсортированные по приоритету (используется lambda)."""
        if not self.tasks:
            print("(список пуст)")
            return
        sorted_tasks = sorted(self.tasks, key=lambda t: t.priority)
        for i, task in enumerate(sorted_tasks):
            print(f"{i}. {task}")

    def show_pending(self):
        """Выводит только невыполненные задачи (используется filter)."""
        pending = list(filter(lambda t: not t.done, self.tasks))
        if not pending:
            print("(нет невыполненных задач)")
            return
        for i, task in enumerate(pending):
            print(f"{i}. {task}")

    def export_titles(self):
        """Возвращает список названий всех задач (используется map).

        Returns:
            list[str]: Список названий задач.
        """
        return list(map(lambda t: t.title, self.tasks))

    def tasks_by_tag(self, tag):
        """Генератор: выдаёт по одной задаче с указанным тегом.

        Args:
            tag: Строка-тег для фильтрации.

        Yields:
            Task: Задачи, у которых tag содержится в self.tags.
        """
        for task in self.tasks:
            if tag in task.tags:
                yield task

    def save(self, filename="todo.json"):
        """Сохраняет список задач в JSON-файл.

        Args:
            filename: Путь к файлу. По умолчанию 'todo.json'.
        """
        data = [task.to_dict() for task in self.tasks]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, filename="todo.json"):
        """Загружает задачи из JSON-файла.

        Битые записи (с неправильным форматом) пропускаются с предупреждением.
        Если файла нет или он повреждён — список остаётся пустым.

        Args:
            filename: Путь к файлу. По умолчанию 'todo.json'.
        """
        type_map = {
            "Task": Task,
            "DeadlineTask": DeadlineTask,
            "RecurringTask": RecurringTask,
        }
        try:
            with open(filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.tasks = []
            for d in data:
                task_type = d.get("type", "Task")
                cls = type_map[task_type]
                try:
                    self.tasks.append(cls.from_dict(d))
                except (ValueError, KeyError) as e:
                    print(f"Пропущена битая задача: {d.get('title', '?')} ({e})")
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []

    def export_csv(self, filename="tasks_export.csv"):
        """Экспортирует все задачи в CSV-файл внутри папки exports/.

        Создаёт папку exports/ если её нет. Использует модуль `os` для работы
        с путями. Каждая строка CSV содержит title, priority, done, tags, type.

        Args:
            filename: Имя файла CSV. По умолчанию 'tasks_export.csv'.
        """
        if not self.tasks:
            print("Нет задач для экспорта.")
            return

        export_dir = "exports"
        os.makedirs(export_dir, exist_ok=True)
        filepath = os.path.join(export_dir, filename)

        with open(filepath, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["title", "priority", "done", "tags", "type"])
            for task in self.tasks:
                writer.writerow(
                    [
                        task.title,
                        task.priority,
                        task.done,
                        ", ".join(task.tags),
                        task.__class__.__name__,
                    ]
                )

        print(f"Экспортировано {len(self.tasks)} задач в {filepath}")