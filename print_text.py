import math

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

limit = int(math.sqrt(end))

# Find primes up to sqrt(end)
is_prime = [True] * (limit + 1)
is_prime[0] = False
if limit >= 1:
    is_prime[1] = False

for i in range(2, int(math.sqrt(limit)) + 1):
    if is_prime[i]:
        for j in range(i * i, limit + 1, i):
            is_prime[j] = False

primes = [i for i in range(2, limit + 1) if is_prime[i]]

# Create array for the given range
size = end - start + 1
segment = [True] * size

for p in primes:
    first = max(p * p, ((start + p - 1) // p) * p)

    for j in range(first, end + 1, p):
        segment[j - start] = False

for i in range(size):
    if start + i < 2:
        segment[i] = False

for i in range(size):
    if segment[i]:
        print(start + i, end=" ")