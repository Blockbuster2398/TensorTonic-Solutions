import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    X = np.asarray(X)
    means = np.mean(X, axis=axis, keepdims=True)
    print(means)
    sd = np.sqrt((1/X.shape[axis]) * np.sum((X - means) ** 2, axis=axis))
    print(sd)
    # scores = (X - means) / sd
    scores = np.where(sd > eps, (X-means) / sd, 0)
    return scores