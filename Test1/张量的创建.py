import torch
import numpy as np

def test1():
    t1 = torch.tensor(10)
    print(f't1:{t1}, type(t1):{type(t1)}')
    print('-' * 30)

    data = [[1,2,3],[4,5,6]]
    t2 = torch.tensor(data)
    print(f't2:{t2}, type(t2):{type(t2)}')
    print('-' * 30)

    data = np.random.randint(0,10,(2,3))
    t3 = torch.tensor(data)
    print(f't3:{t3}, type(t3):{type(t3)}')
    print('-' * 30)


def test2():
    t1 = torch.Tensor(10)
    print(f't1:{t1}, type(t1):{type(t1)}')
    print('-' * 30)

    data = [[1, 2, 3], [4, 5, 6]]
    t2 = torch.Tensor(data)
    print(f't2:{t2}, type(t2):{type(t2)}')
    print('-' * 30)

    data = np.random.randint(0, 10, (2, 3))
    t3 = torch.Tensor(data)
    print(f't3:{t3}, type(t3):{type(t3)}')
    print('-' * 30)


def test3():
    t1 = torch.IntTensor(10)
    print(f't1:{t1}, type(t1):{type(t1)}')
    print('-' * 30)

    data = [[1, 2, 3], [4, 5, 6]]
    t2 = torch.IntTensor(data)
    print(f't2:{t2}, type(t2):{type(t2)}')
    print('-' * 30)

    data = np.random.randint(0, 10, (2, 3))
    t3 = torch.IntTensor(data)
    print(f't3:{t3}, type(t3):{type(t3)}')
    print('-' * 30)

    data = np.random.randint(0, 10, (2, 3))
    t4 = torch.FloatTensor(data)
    print(f't4:{t4}, type(t4):{type(t4)}')
    print('-' * 30)


if __name__ == '__main__':
    test1()
    test2()
    test3()