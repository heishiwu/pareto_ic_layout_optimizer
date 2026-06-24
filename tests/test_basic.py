from src.data_generator import generate

def test():
    m,n,p,g=generate()
    assert len(m)>0
