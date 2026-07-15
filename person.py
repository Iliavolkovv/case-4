"""
Модуль person.py
================
Базовый (абстрактный) класс Person.

Реализует АБСТРАКЦИЮ: выделяет общие для любого человека свойства
и поведение (ФИО, строковое представление), не зная ничего о работе.
Класс Worker наследуется от Person (НАСЛЕДОВАНИЕ).

ИНКАПСУЛЯЦИЯ: поле _fio защищено (соглашение об одном подчёркивании),
доступ к нему возможен только через свойство fio с проверкой значения.
"""

from abc import ABC, abstractmethod


class Person(ABC):
    """Абстрактный базовый класс «Человек»."""

    def __init__(self, fio="Не указано"):
        self._fio = ""          # защищённый атрибут
        self.fio = fio          # присваивание через сеттер (валидация)

    # --- Инкапсуляция: свойство вместо прямого доступа к полю ---
    @property
    def fio(self):
        """Фамилия и инициалы."""
        return self._fio

    @fio.setter
    def fio(self, value):
        if value is None or not str(value).strip():
            raise ValueError("ФИО не может быть пустым")
        self._fio = str(value).strip()

    # --- Абстрактный метод: обязателен к реализации в потомках ---
    @abstractmethod
    def info(self):
        """Краткая информация о человеке. Переопределяется в потомках."""
        raise NotImplementedError

    def __str__(self):
        return self.info()
