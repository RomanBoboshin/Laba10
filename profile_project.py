
import cProfile
import pstats
import sys
import timeit
from io import StringIO
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from src.recipecli.factories.transformers import (
    create_slicer, create_marinator, create_heater,
)
from src.recipecli.pipeline.processor import CookingPipeline

DATA_FILE = ROOT_DIR / "data" / "input.txt"
PROFILE_PROF = ROOT_DIR / "data" / "profile.prof"
PROFILE_TXT = ROOT_DIR / "data" / "profile_report.txt"

DEFAULT_INGREDIENTS = ["курица", "лук", "морковь", "картофель"]


def load_ingredients() -> list:
    if DATA_FILE.exists():
        return [line.strip() for line in
                DATA_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    return list(DEFAULT_INGREDIENTS)


def run_cprofile() -> None:
    print("=" * 60)
    print("cProfile: CookingPipeline.process x 100 итераций")
    print("=" * 60)

    data = load_ingredients()
    pipeline = CookingPipeline([
        create_slicer(2.0),
        create_marinator("red_wine"),
        create_heater(180),
    ])

    pr = cProfile.Profile()
    pr.enable()
    for _ in range(100):
        pipeline.process(data)
    pr.disable()

    stream = StringIO()
    ps = pstats.Stats(pr, stream=stream).sort_stats("cumulative")
    ps.print_stats(20)
    report = stream.getvalue()
    print(report)

    PROFILE_TXT.parent.mkdir(parents=True, exist_ok=True)
    PROFILE_TXT.write_text(report, encoding="utf-8")
    pr.dump_stats(str(PROFILE_PROF))
    print(f"Текстовый отчёт:  {PROFILE_TXT}")
    print(f"Бинарный профиль: {PROFILE_PROF}")


def run_timeit() -> None:
    print("\n" + "=" * 60)
    print("timeit: замер 1000 вызовов каждой операции")
    print("=" * 60)

    data = load_ingredients()
    slicer = create_slicer(2.0)
    marinator = create_marinator("red_wine")
    heater = create_heater(180)
    pipeline = CookingPipeline([slicer, marinator, heater])

    t_slicer = timeit.timeit(lambda: slicer(data), number=1000)
    t_mar = timeit.timeit(lambda: marinator(data), number=1000)
    t_heat = timeit.timeit(lambda: heater(data), number=1000)
    t_pipe = timeit.timeit(lambda: pipeline.process(data), number=1000)

    print(f"1000 x slicer:    {t_slicer:.4f} сек")
    print(f"1000 x marinator: {t_mar:.4f} сек")
    print(f"1000 x heater:    {t_heat:.4f} сек")
    print(f"1000 x pipeline:  {t_pipe:.4f} сек")


if __name__ == "__main__":
    run_cprofile()
    run_timeit()