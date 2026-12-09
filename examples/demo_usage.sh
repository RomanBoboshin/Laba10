#!/usr/bin/env bash
set -e

python main.py -i data/input.txt -o data/output.txt --mode process --thickness 2 --sauce red_wine --temperature 180 -v

python main.py -i data/input.txt --mode analyze --thickness 2

python main.py -i data/input.txt --mode stats