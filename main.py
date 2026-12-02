import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import List

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))



from src.recipecli.factories.transformers import (create_slicer, create_marinator,create_heater,create_pipeline)
from src.recipecli.decorators.tools import (log_calls, count_calls ,retry)
from src.recipecli.analyzers.analyzer import (Recipe)
from src.recipecli.pipeline.processor import (CookingPipeline)
from src.recipecli import __version__


LOG_PATH = ROOT_DIR / "data" / "app.log"


class DataFormatError(Exception):
    pass


def write_log(level: str, message: str) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] [{level}] {message}\n")


def load_data(path: Path) -> List[str]:
    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"Путь указывает на папку, а не на файл: {path}")

    try:
        text = path.read_text(encoding="utf-8")
    except PermissionError as exc:
        raise PermissionError(f"Нет прав на чтение файла: {path}") from exc

    if text.strip() == "":
        write_log("WARNING", f"Файл пустой: {path}")
        print(f"Предупреждение: файл пустой: {path}", file=sys.stderr)
        return []

    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise DataFormatError(f"Битый JSON в файле {path}: {exc}") from exc

        if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
            raise DataFormatError(f"JSON должен быть списком строк: {path}")
        return data

    return [line.strip() for line in text.splitlines() if line.strip()]


def save_data(path: Path, data: List[str]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        content = "\n".join(data)
        if data:
            content += "\n"
        path.write_text(content, encoding="utf-8")
    except PermissionError as exc:
        raise PermissionError(f"Нет прав на запись в файл: {path}") from exc


def build_operations(args: argparse.Namespace) -> list:
    operations = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))
    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))
    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    return operations


def mode_process(data: List[str], args: argparse.Namespace) -> List[str]:
    operations = build_operations(args)

    if not operations:
        print("Операции не заданы — возвращаю исходные данные")
        return data

    def on_step(name: str, current: List[str]) -> None:
        write_log("INFO", f"Применён фильтр: {name}; элементов после: {len(current)}")

    pipeline = CookingPipeline(operations)
    return pipeline.process(data, verbose=args.verbose, on_step=on_step)


def mode_analyze(data: List[str], args: argparse.Namespace) -> List[str]:
    operations = build_operations(args)
    recipe = Recipe(data)

    for op in operations:
        recipe(op)
        write_log("INFO", f"Анализатор применил: {op.__name__}; размер: {len(recipe)}")

    print(f"Размер рецепта: {len(recipe)}")
    print(f"История операций: {recipe.history()}")
    print(f"Рецепт: {recipe}")

    return recipe.ingredients


def mode_stats(data: List[str], args: argparse.Namespace) -> List[str]:
    total = len(data)
    unique = len(set(data))
    lengths = [len(item) for item in data] or [0]
    avg_len = sum(lengths) / len(lengths) if data else 0
    shortest = min(data, key=len) if data else ""
    longest = max(data, key=len) if data else ""

    lines = [
        f"Всего ингредиентов: {total}",
        f"Уникальных: {unique}",
        f"Средняя длина строки: {avg_len:.2f}",
        f"Самый короткий: {shortest}",
        f"Самый длинный: {longest}",
    ]

    for line in lines:
        print(line)

    return lines


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CLI для обработки рецептов и ингредиентов")
    parser.add_argument("-i", "--input",required=True,help="Путь к входному файлу (.txt или .json)",)
    parser.add_argument("-o", "--output",default="data/output.txt",help="Путь к выходному файлу",)
    parser.add_argument("-m", "--mode",choices=["process", "analyze", "stats"],default="process",help="Режим работы",)
    parser.add_argument("-v", "--verbose",action="store_true",help="Подробный вывод",)
    parser.add_argument("--thickness",type=float,default=None,help="Толщина нарезки в мм, например 5.0",)
    parser.add_argument("--sauce",type=str,default=None,help="Соус для маринования, например soy_sauce",)
    parser.add_argument("--temperature",type=int,default=None,help="Температура нагрева в °C, например 180",)
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    write_log("INFO", f"Запуск recipecli v{__version__}")
    write_log("INFO", f"Аргументы: {vars(args)}")
    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        data = load_data(input_path)
    except FileNotFoundError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    except IsADirectoryError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    except PermissionError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    except DataFormatError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка формата: {exc}", file=sys.stderr)
        return 3
    except OSError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка ввода-вывода: {exc}", file=sys.stderr)
        return 1

    write_log("INFO", f"Загружен файл: {input_path} ({len(data)} элементов)")

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    try:
        save_data(output_path, result)
    except PermissionError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        write_log("ERROR", str(exc))
        print(f"Ошибка записи: {exc}", file=sys.stderr)
        return 2

    write_log("INFO", f"Сохранено: {output_path} ({len(result)} элементов)")
    write_log("INFO", "Завершение работы")

    return 0


if __name__ == "__main__":
    sys.exit(main())