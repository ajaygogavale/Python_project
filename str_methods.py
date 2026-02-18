
a=" Hello world "
print(a.capitalize())
print(a.casefold())
print(a.center(20,"*"))
print(a.count("o"))
print("encode",a.encode())
print("index",a.index("world"))
print(a.isalnum())
print(a.isalpha())
print(a.isascii())
print(a.islower())
print("join",a.join(["a","b"]))
print(a.replace("world","python"))
print("split",a.split())
print(a.swapcase())
print(a.title())
print(a.upper())
print("strip",a.strip())

# slicing
print("\n********* slicing ***********")
print(a[7:])
print(a[:5])
print(a[::2])
print(a[-6:])
print(a[:-5])
print(a[::-1])

st1="ajayg"
first=st1[0]
last=st1[-1]
middle_st=int(len(st1)/2)
middle=st1[middle_st]
print("given string is "+ st1 +" first word is: "+first+" middle word is : "+middle+" Third word is :"+last)