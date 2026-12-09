import logging
from typing import Callable, Iterable, List, Optional

Operation = Callable[[List[str]], List[str]]

logger = logging.getLogger("recipecli")


class CookingPipeline:
    """Кулинарный конвейер: последовательно применяет операции."""

    def __init__(self, operations: List[Operation]) -> None:
        self._operations = list(operations)

    def process(
            self,
            ingredients: List[str],
            verbose: bool = False,
            on_step: Optional[Callable[[str, List[str]], None]] = None,
    ) -> List[str]:
        current = list(ingredients)

        logger.debug(f"Начальные ингредиенты: {current}")

        for op in self._operations:
            current = op(current)

            logger.debug(f"После '{op.__name__}': {current}")

            if on_step is not None:
                on_step(op.__name__, current)

        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterable[Operation]:
        return iter(self._operations)