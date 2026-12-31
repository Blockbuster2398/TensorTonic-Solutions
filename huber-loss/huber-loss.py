import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    error = np.abs(np.asarray(y_true) - np.asarray(y_pred))
    # print(error)
    return np.mean(np.where(error <= delta, (error ** 2)/2, delta * error - (delta ** 2)/2))