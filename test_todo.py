"""Юнит-тесты для классов Task, DeadlineTask, ToDoList и операций сохранения."""

import unittest
import os
from models.task import Task
from models.deadline_task import DeadlineTask
from models.recurring_task import RecurringTask
from core.todolist import ToDoList


class TestTask(unittest.TestCase):
    """Тесты для базового класса Task."""

    def test_task_creation(self):
        """Базовое создание задачи: проверяем title, priority, done."""
        
        task = Task("домашка", priority=1)
        self.assertEqual(task.title, "домашка")
        self.assertEqual(task.priority, 1)
        self.assertFalse(task.done)

    def test_invalid_priority_raises(self):
        with self.assertRaises(ValueError):
            Task("плохая", priority=99)

    def test_task_with_tags(self):
        task = Task("учёба", priority=2, tags={"важно", "срочно"})
        self.assertIn("важно", task.tags)
        self.assertEqual(len(task.tags), 2)


class TestDeadlineTask(unittest.TestCase):
    """Тесты для подкласса DeadlineTask."""

    def test_valid_deadline(self):
        task = DeadlineTask("сдать", deadline="20.05.2026", priority=1)
        self.assertEqual(task.deadline, "20.05.2026")

    def test_invalid_deadline_raises(self):
        with self.assertRaises(ValueError):
            DeadlineTask("плохая", deadline="завтра", priority=1)

    def test_deadline_inherits_task(self):
        task = DeadlineTask("проверка", deadline="01.01.2027", priority=2)
        self.assertIsInstance(task, Task)


class TestToDoList(unittest.TestCase):
    """Тесты для контейнера ToDoList."""

    def setUp(self):
        self.todo = ToDoList()
        self.todo.tasks = []

    def test_add_task(self):
        task = Task("новая", priority=2)
        self.todo.add_task(task)
        self.assertEqual(len(self.todo.tasks), 1)

    def test_delete_task(self):
        self.todo.add_task(Task("удалить меня", priority=2))
        self.todo.delete(0)
        self.assertEqual(len(self.todo.tasks), 0)

    def test_mark_done(self):
        self.todo.add_task(Task("сделать", priority=2))
        self.todo.mark_done(0)
        self.assertTrue(self.todo.tasks[0].done)

    def test_tasks_by_tag(self):
        self.todo.add_task(Task("a", priority=2, tags={"work"}))
        self.todo.add_task(Task("b", priority=2, tags={"home"}))
        result = list(self.todo.tasks_by_tag("work"))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "a")


class TestPersistence(unittest.TestCase):
    """Тесты для save/load."""

    def setUp(self):
        self.test_file = "test_todo.json"
        self.todo = ToDoList()
        self.todo.tasks = []

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load(self):
        self.todo.add_task(Task("test", priority=1, tags={"t1"}))
        self.todo.save(self.test_file)

        another = ToDoList()
        another.load(self.test_file)

        self.assertEqual(len(another.tasks), 1)
        self.assertEqual(another.tasks[0].title, "test")
        self.assertIn("t1", another.tasks[0].tags)


if __name__ == "__main__":
    unittest.main()
