import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    matrix = np.asarray(matrix)
    if norm_type == 'l1':
        divisors = np.sum(matrix, axis=axis, keepdims=True)
    elif norm_type == 'l2':
        divisors = np.sqrt(np.sum(matrix * matrix, axis=axis, keepdims=True))
    else:
        divisors = np.max(matrix, axis=axis, keepdims=True)
    print(divisors)
    return matrix / (np.where(divisors != 0, divisors, 1))