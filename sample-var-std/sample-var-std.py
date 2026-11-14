import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n = len(x)
    mean = sum(x) / len(x)
    variance = (1/(n-1)) * sum([(elem - mean) ** 2 for elem in x])
    standard_deviation = math.sqrt(variance)
    
    return {"variance" : variance, "standard_deviation" : standard_deviation}