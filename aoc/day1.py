from functools import reduce
from collections import Counter
import operator
from pathlib import Path

from aoc.solution import Solution

class Day1(Solution):
  def part1(self):
    ids = self.input.split('\n')
    ids_cnt = Counter(int(id.strip()) for id in ids)
    return reduce(operator.mul, sorted([id for id in ids_cnt], reverse=True, key=lambda x: ids_cnt[x])[:3])

  def part2(self) -> int:
    ids = self.input.split('\n')
    ids_cnt = Counter(int(id.strip()) for id in ids)
    return reduce(operator.mul, sorted([id for id in ids_cnt], key=lambda x: ids_cnt[x])[:3])

def main():
  sol = Day1(Path("inputs/day1.txt"))
  print(sol)

if __name__ == "__main__":
  main()