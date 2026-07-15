"""
Модуль worker.py
================
Класс Worker (WORKER) и его специализированные подклассы Manager и Specialist.

Демонстрируемые принципы ООП:
  • НАСЛЕДОВАНИЕ  — Worker наследуется от Person; Manager, Specialist — от Worker;
  • ИНКАПСУЛЯЦИЯ  — поля защищены (_position, _salary, _year_hired),
                    доступ через свойства с проверкой значений;
  • ПОЛИМОРФИЗМ   — методы bonus() и info() переопределяются в подклассах;
  • АБСТРАКЦИЯ    — общие свойства вынесены в базовый класс Person.

Поля класса:
    fio        — фамилия и инициалы работника (из Person);
    position   — название занимаемой должности;
    salary     — зарплата;
    year_hired — год поступления на работу.
"""

from datetime import date
from person import Person


class Worker(Person):
    """Класс, описывающий работника организации."""

    # ------------------------------------------------------------------ #
    #  Конструкторы
    # ------------------------------------------------------------------ #
    def __init__(self, fio="Не указано", position="Не указана",
                 salary=0.0, year_hired=None):
        """Конструктор по умолчанию (все параметры имеют значения по умолчанию)."""
        super().__init__(fio)                       # инициализация части Person
        self._position = position                   # защищённые атрибуты
        self._salary = 0.0
        self.salary = salary                        # через сеттер (валидация)
        self._year_hired = (year_hired if year_hired is not None
                            else date.today().year)

    @classmethod
    def from_string(cls, line, sep=";"):
        """Дополнительный конструктор из строки 'Иванов И.И.;Инженер;50000;2015'."""
        p = [x.strip() for x in line.split(sep)]
        return cls(p[0], p[1], float(p[2]), int(p[3]))

    @classmethod
    def from_input(cls):
        """Дополнительный конструктор: данные с клавиатуры."""
        fio = input("  Фамилия и инициалы: ").strip()
        position = input("  Должность: ").strip()
        salary = float(input("  Зарплата: "))
        year_hired = int(input("  Год поступления на работу: "))
        return cls(fio, position, salary, year_hired)

    # ------------------------------------------------------------------ #
    #  Инкапсуляция: свойства с проверкой значений
    # ------------------------------------------------------------------ #
    @property
    def position(self):
        return self._position

    @position.setter
    def position(self, value):
        if not str(value).strip():
            raise ValueError("Должность не может быть пустой")
        self._position = str(value).strip()

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не может быть отрицательной")
        self._salary = float(value)

    @property
    def year_hired(self):
        return self._year_hired

    @year_hired.setter
    def year_hired(self, value):
        value = int(value)
        if not (1900 <= value <= date.today().year):
            raise ValueError("Некорректный год поступления на работу")
        self._year_hired = value

    # ------------------------------------------------------------------ #
    #  Методы задания
    # ------------------------------------------------------------------ #
    def experience(self, current_year=None):
        """Стаж работы в организации (в годах)."""
        if current_year is None:
            current_year = date.today().year
        return current_year - self._year_hired

    def bonus(self):
        """Базовая премия (5% от оклада). Переопределяется в подклассах."""
        return self._salary * 0.05

    # ------------------------------------------------------------------ #
    #  Служебные методы
    # ------------------------------------------------------------------ #
    def edit(self, fio=None, position=None, salary=None, year_hired=None):
        """Изменение полей класса (только переданные аргументы)."""
        if fio is not None:
            self.fio = fio
        if position is not None:
            self.position = position
        if salary is not None:
            self.salary = salary
        if year_hired is not None:
            self.year_hired = year_hired

    def display(self):
        """Отображение полей класса на экране."""
        print(f"  {self.fio:<20} | {self._position:<18} | "
              f"{self._salary:>10.2f} руб. | принят в {self._year_hired} г. | "
              f"стаж {self.experience()} г.")

    def info(self):
        """Реализация абстрактного метода Person (полиморфизм)."""
        return f"Работник {self.fio}, должность: {self._position}"

    def __del__(self):
        """Деструктор."""
        # print(f"Объект работника «{self.fio}» удалён.")
        pass


# ====================================================================== #
#  ПОЛИМОРФИЗМ: специализированные подклассы
# ====================================================================== #
class Manager(Worker):
    """Руководитель: премия зависит от размера команды."""

    def __init__(self, fio="Не указано", position="Менеджер",
                 salary=0.0, year_hired=None, team_size=0):
        super().__init__(fio, position, salary, year_hired)
        self._team_size = int(team_size)

    @property
    def team_size(self):
        return self._team_size

    def bonus(self):
        """Переопределённый расчёт: 15% оклада + 1000 за каждого подчинённого."""
        return self._salary * 0.15 + self._team_size * 1000

    def info(self):
        return (f"Руководитель {self.fio}, "
                f"в подчинении {self._team_size} чел.")


class Specialist(Worker):
    """Специалист: премия зависит от грейда."""

    _GRADE_COEFF = {"junior": 0.05, "middle": 0.10, "senior": 0.20}

    def __init__(self, fio="Не указано", position="Специалист",
                 salary=0.0, year_hired=None, grade="middle"):
        super().__init__(fio, position, salary, year_hired)
        self._grade = grade

    @property
    def grade(self):
        return self._grade

    def bonus(self):
        """Переопределённый расчёт по грейду."""
        return self._salary * self._GRADE_COEFF.get(self._grade, 0.05)

    def info(self):
        return f"Специалист ({self._grade}) {self.fio}"
