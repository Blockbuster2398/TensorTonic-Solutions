import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X)
    avgs = np.average(X, axis=0, keepdims=True)
    differences = X - avgs
    cov_matrix = differences.T @ differences / (differences.shape[0]-1)
    deviation_list = np.sqrt(np.diag(cov_matrix))
    deviation_matrix = np.outer(deviation_list.T, deviation_list)
    # print(f"Original: {X}")
    # print(f"Averages: {avgs}")
    # print(f"Covariance:: {cov_matrix}")
    # print(f"Difference: {differences}")
    # print(f"Complete Deviation {deviation_matrix}")

    result = np.where(deviation_matrix != 0, cov_matrix/deviation_matrix, float('NaN'))
    return result
    
    
    pass