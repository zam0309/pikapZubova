import unittest
from rk2 import Proc, Db, ProcDb, get_one_to_many, get_many_to_many, task1, task2, task3


class TestRK(unittest.TestCase):
    def setUp(self):
        self.dbs = [
            Db(1, 'Заказы'),
            Db(2, 'Клиенты'),
            Db(3, 'Пустая'),
        ]
        self.procs = [
            Proc(1, 'поиск_заказов', 30, 1),
            Proc(2, 'удаление_клиента', 20, 2),
            Proc(3, 'архивация', 40, 1),
            Proc(4, 'подсчет_клиентов', 25, 2),
            Proc(5, 'выгрузка_отчетов', 50, 1),
        ]
        self.procs_dbs = [
            ProcDb(1, 1),
            ProcDb(1, 3),
            ProcDb(1, 5),
            ProcDb(2, 2),
            ProcDb(2, 4),
            ProcDb(2, 1),
        ]
        self.one_to_many = get_one_to_many(self.procs, self.dbs)
        self.many_to_many = get_many_to_many(self.procs, self.dbs, self.procs_dbs)

    def test_task1(self):
        expected = [
            ('архивация', 40, 'Заказы'),
            ('выгрузка_отчетов', 50, 'Заказы'),
            ('подсчет_клиентов', 25, 'Клиенты'),
            ('поиск_заказов', 30, 'Заказы'),
            ('удаление_клиента', 20, 'Клиенты'),
        ]
        self.assertEqual(task1(self.one_to_many), expected)

    def test_task2(self):
        expected = [('Заказы', 3), ('Клиенты', 2)]
        self.assertEqual(task2(self.one_to_many, self.dbs), expected)

    def test_task3(self):
        expected = {
            'поиск_заказов': ['Заказы', 'Клиенты'],
            'подсчет_клиентов': ['Клиенты'],
            'выгрузка_отчетов': ['Заказы'],
        }
        self.assertEqual(task3(self.many_to_many, self.procs), expected)


if __name__ == '__main__':
    unittest.main()
