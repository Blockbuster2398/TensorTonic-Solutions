import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    
    x = np.asarray(x)  
    n = x.shape[0]
    mean = np.sum(x)/n
    s = np.sqrt((1/(n-1)) * (np.sum((x - mean) ** 2)))
    print(f"S:{s}")
    match s:
        case 0 if mean == mu0:
            return 0
        case 0:
            return (mean - mu0) * float('inf')
        case _:
            print("default")
            return (mean - mu0) / (s / math.sqrt(n))