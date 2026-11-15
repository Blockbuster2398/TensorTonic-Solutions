import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here

    bc = math.factorial(n)/(math.factorial(k) * math.factorial(n-k))
    pmf = bc * (p ** k) * (1-p) ** (n-k)

    cdf = 0
    pmf2 = 0
    while k >= 0:
        bc = math.factorial(n)/(math.factorial(k) * math.factorial(n-k))
        pmf2 = bc * (p ** k) * (1-p) ** (n-k)
        cdf += pmf2
        k -= 1
    
    return {"pmf" : pmf, "cdf" : cdf}