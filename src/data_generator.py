import numpy as np
import pandas as pd

def generate(n_modules=30,n_nets=50,grid=(12,12),seed=1):
    rng=np.random.default_rng(seed)
    m=pd.DataFrame({
        "module_id":[f"M{i}" for i in range(n_modules)],
        "area":rng.integers(1,3,n_modules)
    })
    nets=[]
    pins=[]
    for i in range(n_nets):
        nid=f"N{i}"
        mods=rng.choice(m.module_id,3,replace=False)
        for mm in mods:
            pins.append({"net_id":nid,"module_id":mm})
        nets.append({"net_id":nid})
    return m,pd.DataFrame(nets),pd.DataFrame(pins),grid
