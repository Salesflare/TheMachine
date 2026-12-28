"""One name in another script, order or spelling (machine/spelled.py)."""
import unittest

from machine import spelled

ALIKE = """김민준|Kim Min-jun
김민준|Minjun Kim
Kim Min-jun|Minjun Kim
Kim Min Jun|Min-Jun Kim
이서연|Seoyeon Lee
박지훈|Ji-hoon Park
최수진|Soojin Choi
정은지|Eunji Jeong
정은지|Jung Eun-ji
강혜경|Hye-kyung Kang
권오현|Kwon Oh-hyun
남궁민|Min Namkoong
王伟|Wang Wei
王伟|Wei Wang
李小龙|Xiaolong Li
曾志伟|Zhiwei Zeng
欧阳修远|Xiuyuan Ouyang
陳大文|Dawen Chen
Иван Петров|Ivan Petrov
Петров Иван|Иван Петров
Юлия Соколова|Julia Sokolova
Юлия Соколова|Iuliia Sokolova
Дмитрий Медведев|Dmitry Medvedev
Алексей Щербаков|Alexey Shcherbakov
Александр Чайковский|Alexander Tchaikovsky
Сергій Бондаренко|Serhii Bondarenko
Пётр Фёдоров|Peter Fyodorov
Γιώργος Παπαδόπουλος|Giorgos Papadopoulos
Γιάννης Νικολάου|Yannis Nikolaou
Χρήστος Ευαγγέλου|Christos Evangelou
Ντίνα Μπακογιάννη|Dina Bakogianni
Jørgen Sørensen|Joergen Soerensen
Jørgen Sørensen|Jorgen Sorensen
Jürgen Weiß|Juergen Weiss
Åse Müller|Aase Mueller
Łukasz Wałęsa|Lukasz Walesa
Đức Nguyễn|Duc Nguyen
Anh Thi Nguyen|Nguyễn Thị Anh"""

NOT = """Tina Berg|Dina Berg
Karl Berg|Carl Berk
Kim Min-jun|Kim Min-joon
Ann Lee|Ann Li
Kim Min-ji|Ji-min Kim
김민지|Ji-min Kim
김민준|김민정
김민준|Minjung Kim
王伟|王薇
Иван Петров|Igor Petrov
Иван Петров|Ivana Petrova
Müller|Mueller
Jan|Jan Peeters
田中さくら|Sakura Tanaka"""


def keys_alike(a, b):
    """As the Graph holds two names against each other (machine/graph/spellings.py)."""
    from machine.graph import spellings
    return any(one != other for one, other in spellings._alike([a, b], spellings.scripts([a, b])))


class Spelled(unittest.TestCase):
    def test_one_name(self):
        for line in ALIKE.splitlines():
            with self.subTest(line):
                a, b = line.split('|')
                self.assertTrue(keys_alike(a, b))
                self.assertEqual((spelled.among(a, [(1, b)]), spelled.among(b, [(1, a)])), ([1], [1]))

    def test_two_names(self):
        for line in NOT.splitlines():
            with self.subTest(line):
                self.assertFalse(keys_alike(*line.split('|')))

    def test_a_last_name_alone_is_searched_too(self):
        people = [(1, 'Hans Müller'), (2, 'Eva Mueller'), (3, 'Иван Петров'), (4, 'Ivan Petroff'), (5, 'Ann Muelleria')]
        self.assertEqual(spelled.among('Muller', people), [1, 2])
        self.assertEqual(spelled.among('Müller', people), [1, 2])
        self.assertEqual(spelled.among('Petrov', people), [3])
        self.assertEqual(spelled.among('петров', people), [4])
        self.assertEqual(spelled.among('김', people), [])


if __name__ == '__main__':
    unittest.main()
