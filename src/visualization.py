import matplotlib.pyplot as plt

def plot(p,grid,path,title):
    xs=[c[0] for c in p.values()]
    ys=[c[1] for c in p.values()]
    plt.scatter(xs,ys)
    plt.title(title)
    plt.savefig(path)
    plt.close()
