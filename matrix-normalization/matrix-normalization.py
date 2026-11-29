import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    matrix = np.asarray(matrix)
    if norm_type == "l1":
        norm = np.sum(matrix, axis=axis, keepdims=True, dtype=np.float16)
    elif norm_type == "l2":
        norm = np.sqrt(np.sum(matrix ** 2, axis=axis, keepdims=True))
    else:
        norm = np.max(matrix, axis=axis, keepdims=True)
    print(norm)
    norm = np.where(norm != 0, norm, 1)
    print(norm)
    return np.divide(matrix, norm)