start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for num in range(max(2, start), end + 1):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num, end=" ")