import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    X = np.where(np.isnan(X).all(axis=0), 0, X)
    if strategy == "mean":
        R = np.nanmean(X, axis=0)
    else:
        R = np.nanmedian(X, axis=0)
    return np.where(np.isnan(X), R, X)