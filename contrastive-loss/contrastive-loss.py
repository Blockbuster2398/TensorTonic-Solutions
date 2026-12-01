import numpy as np

def contrastive_loss(a: list, b: list, y: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y = np.asarray(y)
    distance = np.sqrt(np.sum((np.asarray(a) - np.asarray(b)) ** 2, axis=-1))
    loss = (y * distance * distance) + (1 - y) * np.where(margin-distance > 0, margin-distance, 0) ** 2
    print(loss)
    if reduction == "mean":
        return np.mean(loss)
    else:
        return np.sum(loss)