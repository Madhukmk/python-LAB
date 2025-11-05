def USD_INR(n):
    return round(n * 87.59 ,2)
n = float(input("Enter Money in USD: "))
print("The amount in INR is: ", USD_INR(n))