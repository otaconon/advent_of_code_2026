from pathlib import Path

from aoc.day1 import Day1

def test_example():
  sol = Day1(Path('inputs/day1_example.txt'))
  assert sol.part1() == 186276
  assert sol.part2() == 193050