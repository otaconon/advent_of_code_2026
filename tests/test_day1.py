import importlib
from pathlib import Path

import pytest

INPUTS = Path(__file__).parent.parent / "inputs"

EXPECTED = {
  1: (186276, 193050),
}

def get_solution(day: int):
  module = importlib.import_module(f"aoc.day{day}")
  cls = getattr(module, f"Day{day}")
  return cls(INPUTS / f"day{day}_example.txt")

CASES = [
  pytest.param(day, part, expected, id=f"day{day}-part{part}")
  for day, answers in EXPECTED.items()
  for part, expected in enumerate(answers, start=1)
]

@pytest.mark.parametrize("day, part, expected", CASES)
def test_example(day, part, expected):
  if expected is None:
    pytest.skip("not solved yet")
  sol = get_solution(day)
  assert getattr(sol, f"part{part}")() == expected