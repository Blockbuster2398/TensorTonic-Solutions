import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    rng = np.random.default_rng(seed)
    indices = np.arange(0, len(X))
    rng.shuffle(indices)
    print(indices)
    print("???")
    # Write code here
    X = np.asarray(X)[indices]
    y = np.asarray(y)[indices]

    if drop_last: stop = int(len(X) - len(X) % batch_size)
    else: stop = len(X)
    
    for i in range(0, stop, batch_size):
        yield (X[i:i+batch_size], y[i:i+batch_size])