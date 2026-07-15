"""
Главная программа (версия с базой данных SQLite)
================================================
Выполняет по заданию:

    1) ввод данных работников с клавиатуры и сохранение в базу SQLite;
    2) вывод фамилий работников, чей стаж превышает
       введённое с клавиатуры значение (выборка выполняется в БД);
    3) если таких работников нет — вывод сообщения.

Работа с классом Worker вынесена в модуль worker.py,
работа с базой данных — в модуль database.py.
"""

from worker import Worker
from database import WorkerRepository


def input_workers():
    """Ввод списка работников с клавиатуры."""
    workers = []
    n = int(input("Введите количество работников: "))
    for i in range(n):
        print(f"\nРаботник №{i + 1}:")
        workers.append(Worker.from_input())   # конструктор from_input
    return workers


def demo_data():
    """Готовый пример данных."""
    return [
        Worker("Волков И.В", "BackOffice", 120000, 2026),
        Worker("Урсул М.О", "Back-End Разработчик", 210000, 2025),
        Worker.from_string("Сидорова С.С.;Начальник отдела;400000;2008"),
        Worker("Мороз И.И", "TechLead", 310000, 2024),
    ]


def show_all(repo):
    """Вывод всех работников из базы."""
    print("\nСписок всех работников (из базы данных):")
    print("-" * 90)
    for w in repo.get_all():
        w.display()
    print("-" * 90)


def show_experienced(repo, min_years):
    """Вывод фамилий работников со стажем больше min_years."""
    found = repo.get_experienced(min_years)
    if found:
        print(f"\nРаботники со стажем более {min_years} лет:")
        for w in found:
            print(f"  • {w.fio}  (стаж {w.experience()} г.)")
    else:
        print(f"\nРаботников со стажем более {min_years} лет не найдено.")


def main():
    print("Программа учёта работников организации (SQLite)")
    print("=" * 50)

    repo = WorkerRepository("workers.db")   # открываем/создаём базу
    repo.clear()                            # очищаем перед демонстрацией

    choice = input("Ввести данные вручную (1) или использовать пример (2)? ").strip()
    workers = input_workers() if choice == "1" else demo_data()

    repo.add_many(workers)                  # сохраняем объекты в базу
    print(f"\nВ базу сохранено записей: {repo.count()}")

    show_all(repo)

    min_years = int(input("\nВведите пороговое значение стажа (в годах): "))
    show_experienced(repo, min_years)

    repo.close()


if __name__ == "__main__":
    main()
