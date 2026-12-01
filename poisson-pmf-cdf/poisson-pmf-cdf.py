import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    pdf = np.asarray([math.e ** -lam * lam ** i / math.factorial(i) for i in range(k+1)])
    print(pdf)
    cdf = np.sum(pdf)
    return {"pmf" : pdf[-1], "cdf" : cdf}
