from pathlib import Path
from aoc.solution import Solution
from itertools import permutations

class Day3(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.grid = [line for line in self.input.split('\n')]
    
  def part1(self):
    g, N = self.grid, len(self.grid)
    return sum(g[r][c] == g[r+k][c] == g[r][c+k] == g[r+k][c+k] == '#' for r in range(N) for c in range(N) for k in range(1, N - max(r, c)))
  
  def part2(self):
    trees = {complex(r, c) for r, row in enumerate(self.grid) for c, ch in enumerate(row) if ch == '#'}
    return sum(a + (b - a) * 1j in trees and b + (b - a) * 1j in trees for a, b in permutations(trees, 2)) // 4

if __name__ == "__main__":
  print(Day3(Path("inputs/day3/day3.txt")))