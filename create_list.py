a = [1,2,3,4,5];
b = [1,2,"jyothiesh",3.5,0];
c = [22,3.452,True,"Hello",9];
d = ["Madhu","Kiran",13,35.6,False];
e = ["Akira",23.5,1,True,False];
print("First element : %d"%(a[0]));
a.insert(2,23);
a.append(45);
print(a)
a.remove(45);
a.sort();
print(a)
b.reverse()
print(b)
count = a.count(76);
print(count);
index = c.index(3.452)
print(index);
squares = [x**2 for x in range(5)]
print(squares)  # Output: [0, 1, 4, 9, 16]
