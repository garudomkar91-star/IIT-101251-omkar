numbers = input("Enter numbers: ")

numbers = numbers.split(",")

even = 0
odd = 0

for n in numbers:
    num = int(n)

    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)