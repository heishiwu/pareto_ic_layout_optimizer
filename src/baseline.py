import math

def greedy(modules,grid):
    w,h=grid
    cx,cy=w/2,h/2
    cells=[(x,y) for x in range(w) for y in range(h)]
    cells.sort(key=lambda c:math.hypot(c[0]-cx,c[1]-cy))
    return {m:cells[i] for i,m in enumerate(modules.module_id)}
