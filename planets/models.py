"""Модели планет, спутников и кратеров."""

class SpaceObjects:
    """Общие сведения о космическом объекте."""
    def __init__ (self, name, date):
        """Сохраняет название объекта `name` и дату открытия `date`."""
        self.name = name
        self.date = date

    def str (self):
        """Возвращает строку с типом объекта, названием и датой."""
        return f"{self.__class__.__name__}: {self.name}, дата {self.date}"


class Planet(SpaceObjects):
    """Планета с радиусом и координатами центра на плоскости."""
    def __init__(self, name, date, radius, x, y):
        """Задаёт название `name`, дату открытия `date`, радиус `radius` и координаты центра `x`, `y`."""
        super().__init__(name, date)
        self.radius = radius
        self.x = x          
        self.y = y          

    def __str__(self):
        """Возвращает описание планеты с радиусом и координатами."""
        return (f"Планета: {self.name}, дата открытия: {self.date}, "
                f"радиус: {self.radius}, координаты: ({self.x}, {self.y})")


class Moon(SpaceObjects):
    """Спутник, связанный с планетой по её названию."""
    def __init__ (self, name, date, planet_name, distance):
        """Сохраняет название `name`, дату открытия `date`, название планеты `planet_name` и расстояние до неё `distance`."""
        super().__init__(name, date)
        self.planet_name = planet_name
        self.distance = distance

    def __str__(self):
        """Возвращает описание спутника с названием планеты и расстоянием до неё."""
        return (f"Спутник: {self.name}, дата открытия: {self.date}, "
                f"планета: {self.planet_name}, расстояние: {self.distance}")


class Crater(SpaceObjects):
    """Кратер на поверхности планеты."""
    def __init__(self, name, date, planet_name, diameter, depth):
            """Задаёт название `name`, дату `date`, название планеты `planet_name`, диаметр `diameter` и глубину `depth`."""
            super().__init__(name, date)
            self.planet_name = planet_name
            self.diameter = diameter
            self.depth = depth

    def __str__(self):
        """Возвращает описание кратера с диаметром и глубиной."""
        return (f"Кратер: {self.name}, дата: {self.date}, "
                f"планета: {self.planet_name}, "
                f"диаметр: {self.diameter}, глубина: {self.depth}")

    