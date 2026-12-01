from abc import abstractmethod
from pathlib import Path


class Solution:
  input: str
  def __init__(self, input_file: Path):
    with open(input_file) as f: self.input = f.read()
    
  def __str__(self):
    return f"part 1: {self.part1()}\npart 2: {self.part2()}"
  
  @abstractmethod
  def part1(self): pass
  @abstractmethod
  def part2(self): pass