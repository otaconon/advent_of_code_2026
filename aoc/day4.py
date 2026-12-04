from pathlib import Path
from aoc.solution import Solution
from itertools import combinations as combs
from itertools import permutations as perms
import math

class Day4(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.barcodes = [line for line in self.input.split('\n')]

  def solve(self, code): return min(i for i in range(1, len(code)+1) if all(len(set(code[r::i]) - {'?'}) <= 1 for r in range(i)))
  def part1(self): return sum(self.solve(code) for code in self.barcodes)
  def part2(self): return self.solve("".join(self.barcodes))


if __name__ == "__main__":
  print(Day4(Path("inputs/day4/day4.txt")))
