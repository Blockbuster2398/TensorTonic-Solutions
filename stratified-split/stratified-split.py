import numpy as np

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    """
    Returns a dictionary with X_train, X_test, y_train, and y_test.
    """
    # Write code here
    X = np.asarray(X)
    y = np.asarray(y)
    rng = np.random.default_rng(seed)
    max_label = max(y)
    test_indices = []
    train_indices = []
    for label in range(max_label+1):
        indices = np.flatnonzero(y == label)
        # print(label, indices)
        rng.shuffle(indices)
        n_test = min(round(len(indices) * test_size), len(indices)-1)
        # (n_test)
        test_indices.append(indices[0:n_test])
        train_indices.append(indices[n_test:])
    test_indices = np.sort(np.concatenate(test_indices))
    train_indices = np.sort(np.concatenate(train_indices))
    dict = {"X_train": X[train_indices], "X_test": X[test_indices], "y_train" : y[train_indices], "y_test" : y[test_indices]}
    return dict