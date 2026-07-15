"""
Модуль test_worker.py
=====================
Модульные тесты для класса Worker и его подклассов (модуль unittest).

Запуск:  python3 -m unittest test_worker -v
или:     python3 test_worker.py
"""

import unittest
from datetime import date

from person import Person
from worker import Worker, Manager, Specialist


class TestWorker(unittest.TestCase):
    """Тесты базового класса Worker."""

    def setUp(self):
        self.w = Worker("Иванов И.И.", "Инженер", 50000, 2015)

    # --- Конструкторы ---
    def test_default_constructor(self):
        w = Worker()
        self.assertEqual(w.fio, "Не указано")
        self.assertEqual(w.salary, 0.0)
        self.assertEqual(w.year_hired, date.today().year)

    def test_from_string(self):
        w = Worker.from_string("Петров П.П.;Техник;42000;2020")
        self.assertEqual(w.fio, "Петров П.П.")
        self.assertEqual(w.position, "Техник")
        self.assertEqual(w.salary, 42000.0)
        self.assertEqual(w.year_hired, 2020)

    # --- Методы задания ---
    def test_experience(self):
        self.assertEqual(self.w.experience(2025), 10)

    # --- Инкапсуляция / валидация ---
    def test_negative_salary_raises(self):
        with self.assertRaises(ValueError):
            self.w.salary = -100

    def test_empty_fio_raises(self):
        with self.assertRaises(ValueError):
            self.w.fio = "   "

    def test_bad_year_raises(self):
        with self.assertRaises(ValueError):
            self.w.year_hired = 1800

    # --- Изменение полей ---
    def test_edit(self):
        self.w.edit(salary=60000, position="Ведущий инженер")
        self.assertEqual(self.w.salary, 60000.0)
        self.assertEqual(self.w.position, "Ведущий инженер")
        self.assertEqual(self.w.fio, "Иванов И.И.")   # не менялось

    # --- Наследование ---
    def test_inheritance(self):
        self.assertIsInstance(self.w, Person)


class TestPolymorphism(unittest.TestCase):
    """Тесты полиморфизма подклассов."""

    def test_bonus_differs(self):
        base = Worker("Р. Р.", "Рабочий", 100000, 2020)
        mgr = Manager("М. М.", "Менеджер", 100000, 2020, team_size=5)
        spec = Specialist("С. С.", "Разработчик", 100000, 2020, grade="senior")

        self.assertAlmostEqual(base.bonus(), 5000)          # 5%
        self.assertAlmostEqual(mgr.bonus(), 15000 + 5000)   # 15% + 5*1000
        self.assertAlmostEqual(spec.bonus(), 20000)         # 20% (senior)

    def test_polymorphic_call(self):
        """Один и тот же вызов info()/bonus() ведёт себя по-разному."""
        staff = [
            Worker("A", "Рабочий", 40000, 2019),
            Manager("B", "Менеджер", 80000, 2015, team_size=3),
            Specialist("C", "Аналитик", 60000, 2018, grade="junior"),
        ]
        # У каждого объекта своя реализация — исключений быть не должно
        for person in staff:
            self.assertIsInstance(person.info(), str)
            self.assertGreaterEqual(person.bonus(), 0)

    def test_subclass_isinstance(self):
        mgr = Manager("М. М.", "Менеджер", 100000, 2020)
        self.assertIsInstance(mgr, Worker)
        self.assertIsInstance(mgr, Person)


if __name__ == "__main__":
    unittest.main(verbosity=2)
