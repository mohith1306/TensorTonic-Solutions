import numpy as np
import math

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    n=len(x)
    sum=0
    for i in x:
        sum+=i
    mean=sum/n
    total=0
    for i in x:
        total+=(i-mean)**2
    s=np.sqrt(total/(n-1))
    if s==0:
        if mean==mu0:return 0
        else: return float("inf")
    t=(mean-mu0)/(s/np.sqrt(n))
    return t
    pass