from collections import Counter
import numpy as np
from collections import defaultdict
def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x.sort()
    l = len(x)
    mean = (sum(x)/len(x))
    if l % 2 == 0:
        median = (x[int(l/2)] + x[int(l/2)-1])/2
    else:
        median = (x[int(l/2)])
    counts = defaultdict(int)
    for val in x:
        counts[val] += 1
    highest_value = 0
    
    mode = None
    for key, value in counts.items():
        if value > highest_value:
            mode = key
            highest_value = value

    return {"mean" : float(mean), "median" : float(median), "mode" : float(mode)}