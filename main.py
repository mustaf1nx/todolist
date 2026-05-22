"""Точка входа to-do приложения.

Интерактивное меню в командной строке для управления задачами:
добавление, удаление, отметка о выполнении, фильтрация, экспорт.
"""

from core.todolist import ToDoList
from models.task import Task
from models.deadline_task import DeadlineTask
from models.recurring_task import RecurringTask


def ask_int(prompt):
    """Запрашивает у пользователя целое число.

    Args:
        prompt: Текст подсказки.

    Returns:
        int или None: Введённое число или None при ошибке.
    """
    try:
        return int(input(prompt))
    except ValueError:
        print("Нужно число!")
        return None


def main():
    """Запускает основной цикл интерактивного меню."""

    todo = ToDoList()
    todo.load()

    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Добавить задачу с дедлайном")
        print("4. Добавить повторяющуюся задачу")
        print("5. Удалить задачу")
        print("6. Отметить выполненной")
        print("7. Изменить приоритет")
        print("8. Показать по приоритету")
        print("9. Показать только невыполненные")
        print("10. Показать задачи по тегу")
        print("11. Экспорт в CSV")
        print("0. Выход")

        choice = input("> ").strip()

        if choice == "1":
            todo.show()

        elif choice == "2":
            title = input("Название: ").strip()
            priority = ask_int("Приоритет (1=высокий, 2=средний, 3=низкий): ")
            if priority is None:
                continue
            tags_input = input("Теги через запятую (или Enter): ").strip()
            tags = {t.strip() for t in tags_input.split(",") if t.strip()}
            task = Task(title, priority, tags=tags)
            todo.add_task(task)
            todo.save()

        elif choice == "3":
            title = input("Название: ").strip()
            if not title:
                print("Название не может быть пустым.")
                continue
            deadline = input("Дедлайн (например 20.05.2026): ").strip()
            priority = ask_int("Приоритет (1-3): ")
            if priority is None or priority not in (1, 2, 3):
                print("Приоритет должен быть 1, 2 или 3.")
                continue
            try:
                task = DeadlineTask(title, deadline, priority)
            except ValueError as e:
                print(f"Ошибка: {e}")
                continue
            todo.add_task(task)
            todo.save()

        elif choice == "4":
            title = input("Название: ").strip()
            period = input("Период (daily/weekly/monthly): ").strip()
            priority = ask_int("Приоритет (1-3): ")
            if priority is None:
                continue
            task = RecurringTask(title, period, priority)
            todo.add_task(task)
            todo.save()

        elif choice == "5":
            index = ask_int("Индекс: ")
            if index is None:
                continue
            todo.delete(index)
            todo.save()

        elif choice == "6":
            index = ask_int("Индекс: ")
            if index is None:
                continue
            todo.mark_done(index)
            todo.save()

        elif choice == "7":
            index = ask_int("Индекс: ")
            if index is None:
                continue
            priority = ask_int("Приоритет (1=высокий, 2=средний, 3=низкий): ")
            if priority is None:
                continue
            todo.set_priority(index, priority)
            todo.save()

        elif choice == "8":
            todo.show_sorted()

        elif choice == "9":
            todo.show_pending()

        elif choice == "10":
            tag = input("Введите тег: ").strip()
            if not tag:
                print("Тег не может быть пустым.")
                continue
            found = list(todo.tasks_by_tag(tag))
            if not found:
                print(f"Нет задач с тегом '{tag}'")
                continue
            for i, task in enumerate(found):
                print(f"{i}. {task}")

        elif choice == "11":
            todo.export_csv()

        elif choice == "0":
            print("Bye Bye!!!")
            break

        else:
            print("IDK????!?!??!?!")


if __name__ == "__main__":
    main()
