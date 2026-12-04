from pathlib import Path
from aoc.solution import Solution
from itertools import combinations as combs
from itertools import permutations as perms
import math

'''
let f be a fragment of length n of s
then we need s[i] = frag[i%n]
'''


def get_divisors(n):
  if n == 0: return [1]
  divisors = []
  for i in range(1, math.isqrt(n) + 1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i:  # Avoid duplicates for perfect squares
        divisors.append(n // i)
  return sorted(divisors)


class Day4(Solution):
  def __init__(self, path: Path):
    super().__init__(path)
    self.barcodes = [line for line in self.input.split('\n')]

  def solve(self, code):
    for i in range(len(code)):
      frag = ['?']*i
      for j, c in enumerate(code):
        if frag[j%i] != '?':
          continue
        frag[j%i] = c
    return j

  def part1(self):
    def check(frag, code): return all(
        code[i] == frag[i % len(frag)] or code[i] == '?' for i in range(len(code)))
    # best = lambda code: min(len(perm) for i in range(len(code)) for comb in combs(code,i+1) for perm in perms(comb) if check(perm, code))
    return sum(self.solve(code) for code in self.barcodes)

  def part2(self):
    barcodes = "".join(self.barcodes)
    return self.solve(barcodes)


if __name__ == "__main__":
  print(Day4(Path("inputs/day4/day4.txt")))
