"""Модульные тесты проекта «Планеты»."""

import sys
import unittest
from pathlib import Path

# Программа использует импорты относительно каталога planets.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "planets"))

from models import Crater, Moon, Planet, SpaceObjects
from parsers import extract_quoted, parse_line
from processing import (
    filter_by_type,
    find_craters_by_planet,
    find_planets_in_area,
    planet_in,
)


class ModelTests(unittest.TestCase):
    """Строковое представление космических объектов."""
    def test_planet_description(self):
        """Проверяет название, дату, радиус и координаты планеты в строке."""
        planet = Planet("Марс", "2024.01.01", 3, -1, 2)
        self.assertEqual(
            str(planet),
            "Планета: Марс, дата открытия: 2024.01.01, радиус: 3, координаты: (-1, 2)",
        )

    def test_moon_description(self):
        """Проверяет вывод названия спутника, даты, планеты и расстояния до неё."""
        moon = Moon("Луна", "2024.02.01", "Земля", 384400)
        self.assertEqual(
            str(moon),
            "Спутник: Луна, дата открытия: 2024.02.01, планета: Земля, расстояние: 384400",
        )

    def test_crater_description(self):
        """Проверяет вывод названия кратера, даты, планеты, диаметра и глубины."""
        crater = Crater("Эллада", "2023.11.08", "Марс", 2300, 7)
        self.assertEqual(
            str(crater),
            "Кратер: Эллада, дата: 2023.11.08, планета: Марс, диаметр: 2300, глубина: 7",
        )


class ParserTests(unittest.TestCase):
    """Разбор текстовых записей и обработка ошибок."""
    def test_name_with_spaces(self):
        """Проверяет, что пробел внутри кавычек сохраняется, а остальные поля разделяются."""
        self.assertEqual(
            extract_quoted('id "Красная планета" 2024.01.01'),
            ("Красная планета", ["id", "2024.01.01"]),
        )

    def test_planet_mixed_case(self):
        """Проверяет распознавание смешанного регистра, дробного радиуса и отрицательной координаты."""
        p = parse_line('ПлАнЕтА id "Марс" 2024.01.01 3.5 -1 0')
        self.assertIsInstance(p, Planet)
        self.assertEqual((p.name, p.date), ("Марс", "2024.01.01"))
        self.assertEqual((p.radius, p.x, p.y), (3.5, -1, 0))

    def test_moon(self):
        """Проверяет тип спутника, его название, планету и расстояние."""
        moon = parse_line('луна id "Титан" 2023.03.25 "Сатурн" 1221870')
        self.assertIsInstance(moon, Moon)
        self.assertEqual((moon.name, moon.planet_name, moon.distance),
                         ("Титан", "Сатурн", 1221870))

    def test_crater(self):
        """Проверяет тип кратера, его название, планету, диаметр и глубину."""
        c = parse_line('кратер id "Гершель" 2024.03.12 "Марс" 120.5 3.2')
        self.assertIsInstance(c, Crater)
        self.assertEqual((c.name, c.planet_name, c.diameter, c.depth),
                         ("Гершель", "Марс", 120.5, 3.2))

    def test_unknown_type(self):
        """Ожидает ValueError с названием неизвестного типа объекта."""
        with self.assertRaisesRegex(ValueError, "комета"):
            parse_line('комета id "Галлея"')

    def test_invalid_radius(self):
        """Ожидает ValueError при передаче текста вместо числового радиуса."""
        with self.assertRaises(ValueError):
            parse_line('планета id "Марс" 2024.01.01 abc 1 2')


class ProcessingTests(unittest.TestCase):
    """Поиск в прямоугольной области и фильтрация объектов."""
    def test_boundary_contact(self):
        """Проверяет, что касание любой из четырёх сторон области считается пересечением."""
        for x, y in [(-1, 5), (11, 5), (5, -1), (5, 11)]:
            with self.subTest(x=x, y=y):
                self.assertTrue(planet_in(Planet("A", "", 1, x, y), 0, 0, 10, 10))

    def test_outside_area(self):
        """Проверяет исключение планет за каждой из четырёх границ области."""
        for x, y in [(-2, 5), (12, 5), (5, -2), (5, 12)]:
            with self.subTest(x=x, y=y):
                self.assertFalse(planet_in(Planet("A", "", 1, x, y), 0, 0, 10, 10))

    def test_area_preserves_order(self):
        """Проверяет порядок результатов для полного и частичного попадания в область."""
        inside = Planet("A", "", 1, 5, 5)
        outside = Planet("B", "", 1, 30, 30)
        overlap = Planet("C", "", 3, -2, 5)
        result = find_planets_in_area([inside, outside, overlap], 0, 0, 10, 10)
        self.assertEqual(result, [inside, overlap])

    def test_filter_includes_subclasses(self):
        """Проверяет отбор по конкретному классу и по общему базовому классу."""
        planet = Planet("Земля", "", 1, 0, 0)
        moon = Moon("Луна", "", "Земля", 384400)
        objects = [moon, planet]
        self.assertEqual(filter_by_type(objects, Planet), [planet])
        self.assertEqual(filter_by_type(objects, SpaceObjects), [moon, planet])

    def test_craters_exact_match(self):
        """Проверяет точное совпадение названия планеты с учётом регистра."""
        a = Crater("A", "", "Марс", 5, 1)
        b = Crater("B", "", "Луна", 4, 2)
        self.assertEqual(find_craters_by_planet([a, b], "Марс"), [a])
        self.assertEqual(find_craters_by_planet([a, b], "марс"), [])

    def test_empty_input(self):
        """Проверяет, что все три функции поиска и фильтрации возвращают пустые списки для пустого ввода."""
        self.assertEqual(find_planets_in_area([], 0, 0, 1, 1), [])
        self.assertEqual(filter_by_type([], Planet), [])
        self.assertEqual(find_craters_by_planet([], "Марс"), [])
