num = int(input("Enter your number: "))

if num > 1:
    for i in range(2, int(num / 2) + 1):
        if num % i == 0:
            print("%d is not prime." % num)
            break
    else:
        print("%d is prime." % num)
else:
    print("%d is not prime." % num)
