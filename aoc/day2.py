from pathlib import Path
from collections import Counter

from aoc.solution import Solution

class Day2(Solution):
  waypts = "roygbv"
  idx = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
  
  def dist(self, cmds: str): return sum((self.idx[cmds[i]] - self.idx[cmds[i-1] if i-1>=0 else 'r']-1)%6+1 for i in range(len(cmds)))
  def part1(self): return self.dist(self.input)
  def part2(self): return self.dist("".join(c * self.input.count(c) for c in "rvbgyo"))

def main():
  sol = Day2(Path("inputs/day2.txt"))
  print(sol)

if __name__ == "__main__":
  main()