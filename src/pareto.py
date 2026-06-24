import copy,random
from .evaluation import hpwl, congestion

def eval(p,pins,nets,grid):
    return (hpwl(p,pins,nets),congestion(p,pins,grid))

def mutate(p):
    a,b=random.sample(list(p.keys()),2)
    p[a],p[b]=p[b],p[a]
    return p

def run(init,modules,pins,nets,grid,iters=20):
    pop=[copy.deepcopy(init) for _ in range(6)]
    best=init
    for _ in range(iters):
        scored=[(eval(p,pins,nets,grid),p) for p in pop]
        scored.sort(key=lambda x:sum(x[0]))
        pop=[p for _,p in scored[:3]]
        pop+= [mutate(copy.deepcopy(p)) for p in pop]
        best=min(pop,key=lambda p:sum(eval(p,pins,nets,grid)))
    return best
