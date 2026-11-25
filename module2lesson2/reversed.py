string = input("Enter a string : ")
string2 = ""
for i in string:
    string2 = i + string2
print(string)
print(string2)  
print()
num = int(input("Enter a number : "))
temp = num
reverse = 0
digit = temp % 10
print("Last digit", digit)
while temp == 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10 



print(f"Reverse of the {num} is {reverse}")