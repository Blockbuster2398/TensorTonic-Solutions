import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    y = np.asarray(y)
    if not num_classes: num_classes = np.max(y) + 1
    res = np.zeros((y.shape[0], num_classes))
    res[np.arange(0, y.shape[0]), y] = 1
    return res
