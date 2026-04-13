"""
张量 -> numpy ndarray
    张量对象.numpy            共享内存
    张量对象.numpy.copy()     不共享内存,链式编程写法

numpy ndarray -> 张量
    from_numpy()            共享内存
    torch.tensor(ndarray)   不共享内存

提取标量张量的内容
    标量张量.item()

掌握:
    张量 -> numpy ndarray:   张量对象.numpy(标准写法：张量对象.detach().numpy)
    numpy ndarray -> 张量:   torch.tensor(ndarray)
    提取标量张量的内容:        标量张量.item()
"""
import torch
import numpy as np

def test1():
    t1 = torch.tensor([1,2,3,4,5])
    print(f't1 = {t1}, type(t1) = {type(t1)}')

    #n1 = t1.numpy()                                   #共享内存
    n1 = t1.numpy().copy()                             #不共享内存
    print(f'n1 = {n1}, type(n1) = {type(n1)}')

    n1[0] = 100
    print(f'n1 = {n1}, type(n1) = {type(n1)}')
    print(f't1 = {t1}, type(t1) = {type(t1)}')
def test2():
    n1 = np.array([1,2,3,4,5])
    print(f'n1 = {n1}, type(n1) = {type(n1)}')

    #t1 = torch.from_numpy(n1).type(torch.float32)      #共享内存
    t1 = torch.from_numpy(n1)
    print(f't1 = {t1}, type(t1) = {type(t1)}')

    t2 = torch.tensor(n1)                              #不共享内存
    print(f't2 = {t2}, type(t2) = {type(t2)}')

    n1[0] = 100
    print(f'n1 = {n1}, type(n1) = {type(n1)}')
    print(f't1 = {t1}, type(t1) = {type(t1)}')
    print(f't2 = {t2}, type(t2) = {type(t2)}')


def test3():
    t1 = torch.tensor(100)
    print(f't1 = {t1}, type(t1) = {type(t1)}')

    a = t1.item()
    print(f'a = {a}, type(a) = {type(a)}')

if __name__ == '__main__':
    test1()
    test2()
    test3()