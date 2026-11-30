import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    data = np.asarray(data)
    
    first = np.where(data > threshold, 1, 0)
    #second = np.where(np.min(data) > threshold, 1, 0)
    any_mask = np.any(data > threshold, axis=1, keepdims=True)
    all_mask = np.all(data > threshold, axis=1, keepdims=True)
    second = np.where(any_mask, data, 0)
    third = np.where(all_mask, data, 0)

    
    #print(first)
    #print(any_mask)
    #print(all_mask)
    #print(second)
    #print(third)
    return np.stack([first, second, third]).astype(np.float64)

    
