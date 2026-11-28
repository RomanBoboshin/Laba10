from typing import Callable, List

Operation = Callable[[List[str]], List[str]]


class Recipe:
    """Класс-анализатор рецепта: хранит ингредиенты и историю операций."""

    def __init__(self, ingredients: List[str]) -> None:
        self._ingredients: List[str] = list(ingredients)
        self._history: List[str] = []

    def __call__(self, operation: Operation) -> "Recipe":
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self

    @property
    def ingredients(self) -> List[str]:
        return list(self._ingredients)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        if not self._ingredients:
            return "Recipe(Пусто)"

        preview = ", ".join(self._ingredients[:3])
        if len(self._ingredients) > 3:
            preview += ", ..."
        return f"Recipe({preview})"

    def history(self) -> List[str]:
        return list(self._history)