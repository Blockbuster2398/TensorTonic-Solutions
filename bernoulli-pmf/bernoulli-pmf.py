import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = np.asarray([p if item == 1 else 1-p for item in x])
    mean = p
    variance = p * (1-p)

    return {"pmf" : pmf, "mean" : float(mean), "variance" : float(variance)}
