START
# Laba10

![Python](https://img.shields.io/badge/python-3.10%2B-blue)

CLI-утилита для обработки ингредиентов и рецептов. Лабораторная работа № 10
на основе ЛР № 8.

## Вариант

Closure_3 — «Ингредиенты / рецепты».
Тип данных: `list[str]`.
Формат файла: `.txt` по строке. Выбран `.txt`, потому что ингредиенты — плоский
список строк без дополнительных полей.

## Установка

Внешних зависимостей нет. Нужен Python 3.10+.

    git clone https://github.com/RomanBoboshin/Laba10
    cd Laba10

## Запуск

    python main.py --help
    python main.py -i data/input.txt -o data/output.txt --mode process --thickness 2 --sauce red_wine --temperature 180 -v
    python main.py -i data/input.txt --mode analyze --thickness 2
    python main.py -i data/input.txt --mode stats

Входной файл `data/input.txt` — по одному ингредиенту на строку.

## Аргументы

- `-i, --input` — путь к входному файлу (обязательный).
- `-o, --output` — путь к выходному файлу (по умолчанию `data/output.txt`).
- `-m, --mode` — режим: `process`, `analyze`, `stats` (по умолчанию `process`).
- `-v, --verbose` — подробный вывод.
- `--thickness` — толщина нарезки в мм.
- `--sauce` — соус для маринования.
- `--temperature` — температура нагрева в °C.

Если ни один из `--thickness`, `--sauce`, `--temperature` не задан, данные
возвращаются без изменений.

## Режимы

- `process` — применяет операции через `CookingPipeline` и пишет результат в файл.
- `analyze` — применяет операции через класс `Recipe`, показывает историю и размер.
- `stats` — выводит статистику по данным.

## Коды выхода

- `0` — успех.
- `1` — файл не найден / это папка / нет прав на чтение.
- `2` — нет прав на запись.
- `3` — битый формат файла.

## Логирование

Журнал пишется в `data/app.log` в режиме дозаписи.

## Тесты

    python -m unittest discover tests -v

## Репозиторий

https://github.com/RomanBoboshin/Laba10

