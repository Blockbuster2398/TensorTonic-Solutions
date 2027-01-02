import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    result = []
    possible_indices = [i for i in range(N)]
    if shuffle:
        rng = np.random.default_rng(seed)
        rng.shuffle(possible_indices)
    strides = [int(N/k) for i in range(k)]
    for i in range(N % k):
        strides[i] += 1
    # print(possible_indices)
    strides = [0] + strides
    # print(strides)
    sum = 0
    c_s = []
    for s in strides:
        sum += s
        c_s.append(sum)
    # print(c_s)
    for i in range(len(c_s))[:-1]:
        start = c_s[i]
        stop = c_s[i+1]
        # print(start, stop)
        dict = {}
        dict["val_idx"] = possible_indices[start:stop]
        dict["train_idx"] = possible_indices[0:start] + possible_indices[stop:]
        result.append(dict)
    return result