def modify_list(lst):
    lst.append(10)
    print("Inside function, list =", lst)

my_list = [1, 2, 3]
print("Before function call, list =", my_list)
modify_list(my_list)
print("After function call, list =", my_list)
