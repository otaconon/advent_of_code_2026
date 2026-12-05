import importlib
from pathlib import Path

import pytest

INPUTS = Path(__file__).parent.parent / "inputs"

EXPECTED = {
  1: ((186276, 193050),),
  2: ((16, None), (11, None), (30, None), (35, None), (None, 32), (None, 33), (None, 55), (None, 103)),
  3: ((5, None), (2, None), (30, None), (None, 1), (None, 6), (None, 5)),
  4: ((3, None), (2, None), (5, None), (4, None), (1, None), (1, None), (None, 16)),
  5: ((4268, 35332647),)
}

def get_solution(day: int, example: int):
  module = importlib.import_module(f"aoc.day{day}")
  cls = getattr(module, f"Day{day}")
  return cls(INPUTS / f"day{day}" / f"day{day}_example{example}.txt")

CASES = [
  pytest.param(day, example, part, expected, id=f"day{day}-example{example}-part{part}")
  for day, examples in EXPECTED.items()
  for example, answers in enumerate(examples, start=1)
  for part, expected in enumerate(answers, start=1)
  if expected is not None
]

@pytest.mark.parametrize("day, example, part, expected", CASES)
def test_example(day, example, part, expected):
  sol = get_solution(day, example)
  assert getattr(sol, f"part{part}")() == expected