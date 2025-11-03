str, n = input().strip().split()
n = int(n)
print(str * n)

str = input()
print(str.swapcase())

print("!@#$%^&*(\\'\"<>?:;")

a, b = map(int, input().strip().split())
print(f"{a} + {b} = {a+b}")

str1, str2 = input().strip().split()
print(f"{str1}{str2}")

str = input()
for ch in str:
    print(ch)

a = int(input())
print(f"{a} is even" if a%2==0 else f"{a} is odd")

def over_write(my_string, overwrite_string, s):
    return my_string[:s] + overwrite_string + my_string[s+len(overwrite_string):]

print(over_write("He11oWor1d", "lloWorl", 2))
print(over_write("Program29b8UYP", "merS123", 7))