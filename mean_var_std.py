import numpy as np


def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    m = np.array(list).reshape(3, 3)

    def stats(func):
        return [func(m, axis=0).tolist(), func(m, axis=1).tolist(), func(m).tolist()]

    return {
        'mean': stats(np.mean),
        'variance': stats(np.var),
        'standard deviation': stats(np.std),
        'max': stats(np.max),
        'min': stats(np.min),
        'sum': stats(np.sum),
    }
