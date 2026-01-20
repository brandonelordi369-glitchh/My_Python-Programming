names = "Superman, Black Adam"
# len function
print(len(names))  # comma (,) aur space ko bhi ginta hai

# values = 216587
# print(values)       Confusion ha isme !!

fruit = "Mango"
len1 = len(fruit)
print("Mango is a", len1, "letter word.")

# Sting slicing👇

name1 = "Batman"
print(len(name1))
print(name1[0:5])
print(name1[0:6])
print(name1[0:9999999999999999999999999999999999999999999999999999999999999999999999])
print(name1[0:])
print(name1[1:6])
print(name1[2:5])
print(name1[:5])
print(name1[:6])
print(name1[:])

# negative slicing👇

print(name1[0:-3])
print(name1[:len(name1)-3])

print(name1[-3:-1])
print(name1[len(name1)-3:len(name1)-1])

print(name1[-1:-3])  # yaha pe name1 ki length me -1 karoge toh 5 ayga, aur fir -3 karoge toh 3 ayga. toh abb batao [5:3] ki slicing kaise hogi? [3:5] ki hogi. SAMJHE!!👍👍

# Quick ouizz
nm = "Harry"
print(nm[-4:-2])
