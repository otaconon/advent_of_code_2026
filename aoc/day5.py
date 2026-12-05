from pathlib import Path
from typing import Callable
from aoc.solution import Solution
import re


def make_op(tok: str) -> Callable[[str], str]:
  match tok.split('->'):
    case ['oct']: return lambda x: oct(int(x))[2:]
    case ['bksp']: return lambda x: x[:-1] or '0'
    case [a, b]: a, b = str(int(a)), str(int(b)); return lambda x: x.replace(a, b)
    case [s] if s[0] == '*': n = int(s[1:]); return lambda x: str(int(x) * n)
    case [s] if s[0] == '/': n = int(s[1:]); return lambda x: str(int(x) // n)
    case [s]: s = str(int(s)); return lambda x: s if x == '0' else x + s
  return lambda x: ''


class Day5(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.ops = [make_op(t) for t in re.findall(r'\[(.*?)\]', self.input)]

  def reachable(self, max_steps: int | None = None) -> int:
    seen, current, steps = {'0'}, {'0'}, 0
    while current and steps != max_steps:
      current = {y for x in current for op in self.ops if len(y := op(x)) <= 4} - seen
      seen |= current
      steps += 1
    return sum({int(x) for x in seen})

  def part1(self): return self.reachable(3)
  def part2(self): return self.reachable()


if __name__ == "__main__":
  print(Day5(Path("inputs/day5/day5.txt")))
