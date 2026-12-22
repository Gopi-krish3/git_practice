start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

is_prime = [True] * (end + 1)

is_prime[0] = False
if end >= 1:
    is_prime[1] = False

for i in range(2, int(end ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i * i, end + 1, i):
            is_prime[j] = False

for num in range(max(2, start), end + 1):
    if is_prime[num]:
        print(num, end=" ")