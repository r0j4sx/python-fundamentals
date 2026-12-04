num = 0
print(type(num))
num = num +1
print(f"the valueo of num is {num}")
num = num + 3
print(f"the valueo of num is {num}")
num = num + 5
print(f"the valueo of num is {num}")
num = num + 7
print(f"the valueo of num is {num}")

num = 0
increment = 1
print(type(num))
# Escribe
num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")

num = 0
increment = 1
for i in range(4):   
    num = num + increment
    increment += 2
    print(f"the value of num is {num}")



num = 0

for i in range(4):   
    num = num + (2 * i + 1)
    
    print(f"the value of num is {num}")
