from pathlib import Path
import sys
from aoc.solution import Solution
from itertools import product
import re

sys.setrecursionlimit(10000)


class Op:
  def __init__(self, op: str, operands: list): self.op, self.operands = op, operands

  def apply(self, expr: str) -> str:
    match self.op:
      case 'push': return expr + str(self.operands[0]) if expr != '0' else str(self.operands[0])
      case 'prod': return str(int(expr) * self.operands[0])
      case 'div': return str(int(expr) // self.operands[0])
      case 'map': return expr.replace(str(self.operands[0]), str(self.operands[1]))
      case 'oct': return oct(int(expr))[2:]
      case 'bksp': return expr[:-1] if len(expr) > 1 else '0'
    return expr

  def __repr__(self): return f"{self.op} {self.operands}"


class Day5(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.ops = []
    TOKEN = re.compile(r"(?P<push>\[(\d+)\]) | (?P<prod>\[\*(\d+)\]) | (?P<div>\[/(\d+)\]) | (?P<map>\[(\d+)->(\d+)\]) | (?P<oct>\[oct\]) | (?P<bksp>\[bksp\])", re.VERBOSE)
    for m in TOKEN.finditer(self.input):
      args = [int(g) for g in m.groups()[m.lastindex:] if g is not None]
      self.ops.append(Op(m.lastgroup, args))  # type: ignore
      print(m.lastgroup, args)

  def dfs(self, x: str, depth: int | None = None):
    self.ans.add(int(x))
    if depth == 0 or x in self.visited: return
    self.visited.add(x)
    for op in self.ops:
      y = op.apply(x)
      self.dfs(y if len(y) <= 4 else x, depth - 1 if depth != None else None)

  def part1(self):
    self.visited, self.ans = set(), set()
    self.dfs('0', 3)
    return sum(self.ans)

  def part2(self):
    self.visited, self.ans = set(), set()
    self.dfs('0')
    return sum(self.ans)


if __name__ == "__main__":
  print(Day5(Path("inputs/day5/day5.txt")))
