def check_even_odd(numbers):
    for num in numbers:
        if num % 2 == 0:
            print(f"{num} is even")
        else:
            print(f"{num} is odd")

if __name__ == "__main__":
    numbers = [10, 15, 23, 42, 89, 100]
    print("Checking even/odd numbers:\n")
    check_even_odd(numbers)
