"""Расчет очков для факультетов Хогвартса"""
HARRY_POINTS = 20
HERMIONE_POINTS = 25
RON_POINTS = 18
DRACO_POINTS = 30

def calc_points(*points: int) -> int:
    """
    Вычисляет общие очки для учащихся одного факультета
    """
    return sum(points)

def print_points(facultet: str, points: int) -> None:
    """
    Выводит очки для факультета
    """
    print(f"{facultet} заработал {points} очков")

def sort_students() -> None:
    """
    Сортирует студентов по факультетам
    """
    gryffindor = calc_points(HARRY_POINTS, HERMIONE_POINTS, RON_POINTS)
    slytherin = calc_points(DRACO_POINTS)

    print_points("gryffindor", gryffindor)
    print_points("slytherin", slytherin)

if __name__ == "__main__":
    sort_students()
