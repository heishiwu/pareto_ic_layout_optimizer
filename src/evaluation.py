import numpy as np

def hpwl(placement,pins,nets):
    s=0
    for nid,g in pins.groupby("net_id"):
        c=[placement[m] for m in g.module_id]
        xs=[x for x,y in c]
        ys=[y for x,y in c]
        s+=(max(xs)-min(xs))+(max(ys)-min(ys))
    return s

def congestion(placement,pins,grid):
    w,h=grid
    g=np.zeros((h,w))
    for _,r in pins.iterrows():
        x,y=placement[r.module_id]
        g[y,x]+=1
    return float(g.mean())
