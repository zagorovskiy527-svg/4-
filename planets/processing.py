"""Поиск объектов по координатам, классу и названию планеты."""


def planet_in(planet, x_min, y_min, x_max, y_max):
    """Проверяет, пересекает ли описанный вокруг планеты квадрат прямоугольник от `(x_min, y_min)` до `(x_max, y_max)`. Касание границ учитывается. Вблизи углов возможны совпадения без пересечения самого диска."""
    p_left   = planet.x - planet.radius 
    p_right  = planet.x + planet.radius 
    p_bottom = planet.y - planet.radius 
    p_top    = planet.y + planet.radius

    if p_right < x_min:
        return False
    if p_left > x_max:
        return False
    if p_top < y_min:
        return False
    if p_bottom > y_max:
        return False

    return True


def find_planets_in_area(planets, x_min, y_min, x_max, y_max):
    """Возвращает список планет, прошедших проверку `planet_in` для заданных границ. Сохраняет исходный порядок."""
    result = []
    for planet in planets:
        if planet_in(planet, x_min, y_min, x_max, y_max):
            result.append(planet)
    return result


def filter_by_type(objects, cls):
    """Возвращает список объектов, для которых `isinstance(obj, cls)` истинно. Включает экземпляры подклассов."""
    result = []
    for obj in objects:
        if isinstance(obj, cls):
            result.append(obj)
    return result


def find_craters_by_planet(craters, planet_name):
    """Возвращает список кратеров, у которых название планеты точно совпадает с `planet_name` с учётом регистра."""
    result = []
    for crater in craters:
        if crater.planet_name == planet_name:
            result.append(crater)
    return result