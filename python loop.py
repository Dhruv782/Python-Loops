# Python Program for Multiple Number Operations

while True:
    print("\n===== MENU =====")
    print("1. Print numbers from 1 to 10")
    print("2. Multiplication Table")
    print("3. Factorial of a Number")
    print("4. Fibonacci Series")
    print("5. Check Prime Number")
    print("6. Reverse a Number")
    print("7. Count Digits")
    print("8. Sum of Even Numbers (1-100)")
    print("9. Pyramid Pattern")
    print("10. Find All Divisors")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Numbers from 1 to 10:")
        for i in range(1, 11):
            print(i)

    elif choice == 2:
        num = int(input("Enter a number: "))
        print("Multiplication Table:")
        for i in range(1, 11):
            print(num, "x", i, "=", num * i)

    elif choice == 3:
        num = int(input("Enter a number: "))
        fact = 1
        for i in range(1, num + 1):
            fact *= i
        print("Factorial =", fact)

    elif choice == 4:
        n = int(input("Enter value of N: "))
        a, b = 0, 1
        print("Fibonacci Series:")
        for i in range(n):
            print(a, end=" ")
            a, b = b, a + b
        print()

    elif choice == 5:
        num = int(input("Enter a number: "))
        if num <= 1:
            print("Not a Prime Number")
        else:
            prime = True
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    prime = False
                    break
            if prime:
                print("Prime Number")
            else:
                print("Not a Prime Number")

    elif choice == 6:
        num = int(input("Enter a number: "))
        rev = 0
        while num > 0:
            digit = num % 10
            rev = rev * 10 + digit
            num //= 10
        print("Reversed Number =", rev)

    elif choice == 7:
        num = int(input("Enter a number: "))
        count = 0
        while num > 0:
            count += 1
            num //= 10
        print("Number of Digits =", count)

    elif choice == 8:
        total = 0
        for i in range(2, 101, 2):
            total += i
        print("Sum of Even Numbers from 1 to 100 =", total)

    elif choice == 9:
        rows = int(input("Enter number of rows: "))
        print("Pyramid Pattern:")
        for i in range(1, rows + 1):
            print("*" * i)

    elif choice == 10:
        num = int(input("Enter a number: "))
        print("Divisors are:")
        for i in range(1, num + 1):
            if num % i == 0:
                print(i)

    elif choice == 11:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice! Please try again.")