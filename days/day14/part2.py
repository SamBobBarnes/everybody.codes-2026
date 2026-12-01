from days.base_part import BasePart

class Part2(BasePart):
  def __init__(self):
    super().__init__(14,2,True)

  def run(self):
    input = self.get_input_lines()
    width = len(input[0])
    height = len(input)
    total = 0

    for y,row in enumerate(input):
      for x,char in enumerate(row):
        if x == 0 or x == width-1:
          total += 1
        if y == 0 or y == height-1:
          total += 1

        if x != width - 1 and input[y][x+1] != char: # to the right
          total += 1
        if y != height - 1 and input[y+1][x] != char: # down
          total += 1




    return f"{total}"
