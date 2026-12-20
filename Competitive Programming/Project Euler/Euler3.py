n = 600851475143

prime_factors = set()

def factorize(num):
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            prime_factors.add(i)
            factorize(int(num / i))
            return
    prime_factors.add(num)

factorize(n)
print(prime_factors)