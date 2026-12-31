import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    X = np.asarray(X)
    X_c = X - np.mean(X, axis=0)
    print(X_c)
    C = (1 / (X.shape[0]-1)) * (X_c.T @ X_c)
    print(C)
    E = np.linalg.eigh(C)
    print(E)
    ind = np.argsort(-E[0])
    sorted_vectors = E[1][:, ind]
    print(sorted_vectors)
    X_p = X_c @ sorted_vectors
    return X_p[:, :k]
    