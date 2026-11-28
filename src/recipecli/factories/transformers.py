from typing import Callable, List


Ingredients = List[str]
Operation = Callable[[List[str]], List[str]]


def create_slicer(thickness: float) -> Operation:
    """Возвращает операцию нарезки ингредиентов заданной толщины."""
    def slicer(ingredients: List[str]) -> List[str]:
        return [f"{ing}_sliced_{thickness}mm" for ing in ingredients]
    return slicer


def create_marinator(sauce: str) -> Operation:
    """Возвращает операцию маринования ингредиентов в соусе."""
    def marinator(ingredients: List[str]) -> List[str]:
        return [f"{ing}_in_{sauce}" for ing in ingredients]
    return marinator


def create_heater(temperature: int) -> Operation:
    """Возвращает операцию нагрева ингредиентов до температуры."""
    def heater(ingredients: List[str]) -> List[str]:
        return [f"{ing}_heated_{temperature}C" for ing in ingredients]
    return heater


def create_pipeline(operations: List[Operation]) -> Operation:
    """Возвращает операцию, последовательно применяющую список операций."""
    def pipeline(ingredients: List[str]) -> List[str]:
        result = list(ingredients)
        for op in operations:
            result = op(result)
        return result
    return pipeline