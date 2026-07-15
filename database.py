"""
Модуль database.py
==================
Хранение объектов класса Worker в базе данных SQLite.

Класс WorkerRepository инкапсулирует всю работу с БД:
создание таблицы, добавление, чтение, изменение и удаление записей,
а также выборку работников по стажу.
"""

import sqlite3
from datetime import date
from worker import Worker


class WorkerRepository:
    """Репозиторий для хранения работников в базе SQLite."""

    def __init__(self, db_name="workers.db"):
        """Открывает (или создаёт) базу и таблицу workers."""
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row     # доступ к полям по имени
        self._create_table()

    def _create_table(self):
        """Создаёт таблицу, если её ещё нет."""
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS workers (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                fio        TEXT    NOT NULL,
                position   TEXT    NOT NULL,
                salary     REAL    NOT NULL,
                year_hired INTEGER NOT NULL
            )
        """)
        self.conn.commit()

    # ------------------------------------------------------------------ #
    #  CRUD-операции
    # ------------------------------------------------------------------ #
    def add(self, worker):
        """Добавляет объект Worker в базу. Возвращает id новой записи."""
        cur = self.conn.execute(
            "INSERT INTO workers (fio, position, salary, year_hired) "
            "VALUES (?, ?, ?, ?)",
            (worker.fio, worker.position, worker.salary, worker.year_hired)
        )
        self.conn.commit()
        return cur.lastrowid

    def add_many(self, workers):
        """Добавляет список объектов Worker."""
        for w in workers:
            self.add(w)

    def get_all(self):
        """Возвращает список всех работников как объекты Worker."""
        rows = self.conn.execute(
            "SELECT * FROM workers ORDER BY id"
        ).fetchall()
        return [self._row_to_worker(r) for r in rows]

    def get_experienced(self, min_years, current_year=None):
        """
        Возвращает работников, чей стаж больше min_years.
        Отбор выполняется средствами SQL.
        """
        if current_year is None:
            current_year = date.today().year
        rows = self.conn.execute(
            "SELECT * FROM workers WHERE (? - year_hired) > ? ORDER BY year_hired",
            (current_year, min_years)
        ).fetchall()
        return [self._row_to_worker(r) for r in rows]

    def update(self, worker_id, worker):
        """Обновляет запись с заданным id данными объекта Worker."""
        self.conn.execute(
            "UPDATE workers SET fio=?, position=?, salary=?, year_hired=? "
            "WHERE id=?",
            (worker.fio, worker.position, worker.salary,
             worker.year_hired, worker_id)
        )
        self.conn.commit()

    def delete(self, worker_id):
        """Удаляет запись по id."""
        self.conn.execute("DELETE FROM workers WHERE id=?", (worker_id,))
        self.conn.commit()

    def clear(self):
        """Полностью очищает таблицу."""
        self.conn.execute("DELETE FROM workers")
        self.conn.commit()

    def count(self):
        """Количество записей в таблице."""
        return self.conn.execute("SELECT COUNT(*) FROM workers").fetchone()[0]

    # ------------------------------------------------------------------ #
    #  Служебное
    # ------------------------------------------------------------------ #
    @staticmethod
    def _row_to_worker(row):
        """Преобразует строку БД в объект Worker."""
        return Worker(row["fio"], row["position"],
                      row["salary"], row["year_hired"])

    def close(self):
        """Закрывает соединение с базой."""
        self.conn.close()

    def __del__(self):
        """Гарантированно закрывает соединение при удалении объекта."""
        try:
            self.conn.close()
        except Exception:
            pass
