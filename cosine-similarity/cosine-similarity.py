import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    
    a = np.asarray(a)
    b = np.asarray(b)
    a_n = np.sqrt(np.sum(a ** 2))
    b_n = np.sqrt(np.sum(b ** 2))
    if (a_n * b_n) == 0: return 0
    return np.sum(a * b / (a_n*b_n))