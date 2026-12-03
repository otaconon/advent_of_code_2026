from pathlib import Path
from aoc.solution import Solution
import numpy as np

class Day3(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.grid = [line for line in self.input.split('\n')]
    
  def part1(self):
    g, N = self.grid, len(self.grid)
    return sum(g[r][c] == g[r+k][c] == g[r][c+k] == g[r+k][c+k] == '#' for r in range(N) for c in range(N) for k in range(1, N - max(r, c)))
  
  def part2(self):
    trees = {(r, c) for r in range(len(self.grid)) for c in range(len(self.grid[0])) if self.grid[r][c]=='#'}
    get_corners = lambda r1, c1, r2, c2: ((r1, c1), (r2, c2), (r1-(c2-c1), c1+(r2-r1)), (r2-(c2-c1), c2+(r2-r1)))
    return sum(all((r, c) in trees for r, c in get_corners(*t1, *t2)) for t1 in trees for t2 in trees if t1 != t2) // 4

if __name__ == "__main__":
  print(Day3(Path("inputs/day3/day3.txt")))