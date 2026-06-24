from src.data_generator import generate
from src.baseline import greedy
from src.pareto import run
import os

os.makedirs('outputs',exist_ok=True)

m,n,pins,grid=generate()

base=greedy(m,grid)
opt=run(base,m,pins,n,grid)

print('done')
