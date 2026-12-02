from days.base_part import BasePart, Point

class Part2(BasePart):
  def __init__(self):
    super().__init__(14,2,True)

  def run(self):
    input = self.get_input_lines()
    width = len(input[0])
    height = len(input)
    total = 0
    edges:dict[str,list[tuple[Point,Point]]] = {}

    for y,row in enumerate(input):
      for x,char in enumerate(row):
        if char not in edges:
          edges[char] = []
        if x == 0:
          edges[char].append((Point(x,y),Point(x,y+1))) #left edge
        if x == width-1:
          edges[char].append((Point(x+1,y),Point(x+1,y+1))) #right edge
        if y == 0:
          edges[char].append((Point(x,y),Point(x+1,y))) #top edge
        if y == height-1:
          edges[char].append((Point(x,y+1),Point(x+1,y+1))) #bottom edge
          total += 1

        if x != width - 1 and input[y][x+1] != char: # to the right
          edges[char].append((Point(x+1,y),Point(x+1,y+1))) #right edge
          if input[y][x+1] not in edges:
            edges[input[y][x+1]] = []
          edges[input[y][x+1]].append((Point(x+1,y),Point(x+1,y+1)))
        if y != height - 1 and input[y+1][x] != char: # down
          edges[char].append((Point(x,y+1),Point(x+1,y+1))) #bottom edge
          if input[y+1][x] not in edges:
            edges[input[y+1][x]] = []
          edges[input[y+1][x]].append((Point(x,y+1),Point(x+1,y+1)))

    # compress edges
    for char, edge_list in edges.items():
      comp_edges = []
      sorted_edges = sorted(edge_list,key=(lambda x: (x[0].x,x[0].y)))
      vert_edges = list(filter(lambda x: x[0].x == x[1].x,sorted_edges))
      hor_edges = list(filter(lambda x: x[0].y == x[1].y,sorted_edges))
      unique_x = list(dict.fromkeys(map(lambda x: x[0].x,vert_edges)))
      unique_y = list(dict.fromkeys(map(lambda x: x[0].y,hor_edges)))

      for x in unique_x:
        x_edges = list(filter(lambda e: e[0].x == x,vert_edges))
        edge = (Point(-1,-1),Point(-1,-1))
        for e in x_edges:
          if edge[0] == Point(-1,-1):
            edge = (e[0].clone(),e[1].clone()) # new edge
            continue
          if e[0] != edge[1]:
            comp_edges.append(edge)
            edge = (e[0].clone(),e[1].clone())
            continue

          edge = (edge[0].clone(),e[1])

        comp_edges.append(edge)

      for y in unique_y:
        y_edges = list(filter(lambda e: e[0].y == y,hor_edges))
        edge = (Point(-1,-1),Point(-1,-1))
        for e in y_edges:
          if edge[0] == Point(-1,-1):
            edge = (e[0].clone(),e[1].clone()) # new edge
            continue
          if e[0] != edge[1]:
            comp_edges.append(edge)
            edge = (e[0].clone(),e[1].clone())
            continue

          edge = (edge[0].clone(),e[1])

        comp_edges.append(edge)

      edges[char] = comp_edges


    # todo find seams

    # todo find min units to connect all to edge

    return f"{total}"
