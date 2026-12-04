from collections import Counter
from pathlib import Path
from aoc.solution import Solution
from math import prod

class Day1(Solution):
  def part1(self): return prod(k for k, _ in Counter(map(int, self.input.split())).most_common(3))
  def part2(self) -> int: return prod(k for k, _ in Counter(map(int, self.input.split())).most_common()[-3:])


if __name__ == "__main__":
  print(Day1(Path("inputs/day1/day1.txt")))