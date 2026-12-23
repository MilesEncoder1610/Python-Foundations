def Fact_recursion(n):
    if n == 0 or n == 1:
        return 1
    return n * Fact_recursion(n - 1)


def Fact_iteration(n):
    prod = 1
    for i in range(2, n):
        prod *= i

def prime_helper(n):
    list1=[1]*(n-1)
    for i in range(n-1):
        if(list1[i]==1):
            yield i+2
        for j in range((i+1)**2,n-1,i+2):
            list1[j]+=1
        
def Fact_primes(n):
    Fact=1
    primes=prime_helper(n)
    for i in primes:
        exp=0
        j=1
        while n//i**j:
            exp+=n//(i**j)
            j+=1
        Fact*=i**exp
    return Fact