from collections import defaultdict
import numpy as np
def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    dict = defaultdict()
    for i in range(len(ordering)):
        dict[ordering[i]] = i
    
    print(dict)
    
    return np.asarray([dict[value] for value in values])
    