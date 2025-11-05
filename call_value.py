def modify_value(x):
    x = x + 10
    print("Inside function, x =", x)

a = 5
print("Before function call, a =", a)
modify_value(a)
print("After function call, a =", a)
