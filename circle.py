import math


def area(r):
    '''
    Вычисляет площадь окружности
    Параметры:
        r (int) : радиус
    Возвращаемое значение:
        area (int) : площадь 
    '''
    return math.pi * r * r


def perimeter(r):
    '''
    Вычисляет периметр окружности
    Параметры:
        r (int) : радиус
    Возвращаемое значение:
        perimeter (int) : периметр 
    '''
    return 2 * math.pi * r


