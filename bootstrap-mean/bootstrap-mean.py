import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    rng = np.random.default_rng(seed)
    resample_indices = rng.integers(low=0, high=len(x),size=(n_bootstrap, len(x)))
    samples = np.asarray(x)[resample_indices]
    means = np.mean(samples, axis=1)

    # print(means)
    qs = [(1-ci)/2, 1-(1-ci)/2]
    low, high = np.quantile(means, qs)
    # print(low, high)
    return {"bootstrap_mean" : np.mean(means), "lower" : low, "upper" : high}
