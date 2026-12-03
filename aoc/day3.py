from pathlib import Path
from aoc.solution import Solution
import numpy as np

class Day3(Solution):
  grid = []
  N = 0
  def __init__(self, path: Path):
    super().__init__(path)
    self.grid = [line for line in self.input.split('\n')]
    self.N = len(self.grid)
  def part1(self):
    cnt = 0
    for r in range(self.N):
      for c in range(self.N):
        for k in range(1, self.N):
          if max(r+k, c+k) >= self.N: continue
          if self.grid[r][c]==self.grid[r+k][c]==self.grid[r][c+k]==self.grid[r+k][c+k]=='#': cnt+=1
    return cnt
  def part2(self):
    cnt = 0
    trees = set()
    for r in range(self.N):
      for c in range(self.N):
        if self.grid[r][c] == '#': trees.add(tuple(np.array([r, c], dtype=int)))
    for t1 in trees:
      for t2 in trees:
        if t1 == t2: continue
        a, b = np.array(t1), np.array(t2)
        v1 = b-a
        v2 = np.array([-v1[1], v1[0]], dtype=int)
        if tuple(b+v2) in trees and tuple(b+v2-v1) in trees: cnt+=1
    return cnt//4

if __name__ == "__main__":
  print(Day3(Path("inputs/day3.txt")))