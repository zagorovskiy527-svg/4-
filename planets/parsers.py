"""Преобразование текстовых записей в объекты Planet, Moon и Crater."""

from models import Planet, Moon, Crater


def extract_quoted(text):
    """Возвращает пару из текста внутри первой пары двойных кавычек и списка оставшихся полей, разделённых пробелами."""
    start = text.find('"')
    end = text.find('"', start + 1)
    quoted = text[start + 1:end]
    rest = (text[:start] + text[end + 1:]).split()
    return quoted, rest


def parse_planet(text):
    """Создаёт планету из записи без слова «планета». Пример записи — `Земля "Земля" 2024.01.15 4.0 10.0 10.0`."""
    name, parts = extract_quoted(text)
    return Planet(name, parts[1], float(parts[2]),
                  float(parts[3]), float(parts[4]))


def parse_moon(text):
    """Создаёт спутник из записи без слова «луна». После даты ожидаются название планеты без пробелов и расстояние до неё."""
    name, parts = extract_quoted(text)
    planet_name = parts[2].strip('"')
    return Moon(name, parts[1], planet_name, float(parts[3]))


def parse_crater(text):
    """Создаёт кратер из записи без слова «кратер». После даты ожидаются название планеты без пробелов, диаметр и глубина."""
    name, parts = extract_quoted(text)
    planet_name = parts[2].strip('"')
    return Crater(name, parts[1], planet_name,
                  float(parts[3]), float(parts[4]))


PARSERS = {
    "планета": parse_planet,
    "луна": parse_moon,
    "кратер": parse_crater,
}


def parse_line(text):
    """Выбирает обработчик по первому слову строки и возвращает объект. Допустимы «планета», «луна» и «кратер» в любом регистре. При неизвестном типе вызывает ValueError."""
    parts = text.split(" ", 1)

    obj_type = parts[0]
    body = parts[1]

    obj_type = obj_type.lower()

    if obj_type == "планета":
        return parse_planet(body)
    elif obj_type == "луна":
        return parse_moon(body)
    elif obj_type == "кратер":
        return parse_crater(body)
    else:
        raise ValueError(f"Неизвестный тип объекта: {obj_type}")