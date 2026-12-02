#!/usr/bin/env bash
set -e

# Пример 1: полный конвейер с подробным выводом
python main.py -i data/input.txt -o data/output.txt --mode process --thickness 2 --sauce red_wine --temperature 180 -v

# Пример 2: режим анализа
python main.py -i data/input.txt --mode analyze --thickness 2

# Пример 3: статистика
python main.py -i data/input.txt --mode stats