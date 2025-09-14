# 1. Take two numbers as input and print their sum
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)

# 2. Calculate the area of a rectangle
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
print("Area of rectangle =", length * breadth)

# 3. Convert Celsius to Fahrenheit
# Formula: F = (C × 9/5) + 32
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit =", fahrenheit)

# 4. Calculate the simple interest
# Formula: SI = (P × R × T) / 100
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time (years): "))
si = (p * r * t) / 100
print("Simple Interest =", si)

# 5. Check if a number is positive, negative, or zero
num = float(input("Enter a number: "))
if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# 6. Find the remainder when one number is divided by another
a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
print("Remainder =", a % b)


#7 Swap two variables.
var1=input('enter something : ')
var2=input('enter another one : ')
a=var1
var1=var2
var2=a
print(f'swapping the variables : var1:  {var1},var2: {var2}')

#8 Check if a number is even or odd.
num=int(input('enter a number : '))
if num%2==0:
    print('the number is even.')
else:
    print('the number is odd.')

#9 Calculate the average of three numbers.
num1=int(input('enter number_1 : '))
num2=int(input('enter number_2 : '))
num3=int(input('enter number_3 : '))
average=(num1+num2+num3)/3
print('the average of the given numbers is : ',average)

#10 Find the largest/smallest of two numbers
num1=int(input('enter a number : '))
num2=int(input('enter another number : '))
smallest=min(num1,num2)
largest=max(num1,num2)
print(f'largest number is :{largest},the smallest number is : {smallest}')

#11 Calculate square/cube of a number
num=int(input('enter a number : '))
square=num*num
cube=num*num*num
print(f'square of the given number is : {square}\n,cube of the given number is : {cube}')

#12 Find the area/circumference of a circle.
import math
radius=int(input('enter the radius of the circle : '))
area=math.pi*radius*radius
circumference=2*math.pi*radius
print(f'area and circumference of a circle is : {area},{circumference}')

#13 Print ASCII value of a character.
character=input('enter a character : ')
ascii=ord(character)
print(f'ascii value of the given character is : {ascii}')
#14 Print first 10 natural numbers.
for i in range(1,11):
    print(i)

#15 Sum/product of first n natural numbers.
num=int(input('enter a number : '))
sum=(num*(num+1))/2
product=1
for i in range(1,num+1):
    product*=i
print('product of n natural numbers is :',product)
print('sum of n natural numbers is : ',sum)

#16 Check vowel/consonant.
vowel = ['A','E','I','O','U','a','e','i','o','u']
str=input('enter a character :')

if str in vowel:
    print("given character is vowel ")
else:
    print("given character ic consonent")


#17  Check divisibility by 5 and 11.
num=int(input('enter a number : '))
if num%5==0 & num%11==0:
    print("the given number is divisible by 5 & 11")
else:
    print("the  number is not divisible by 5 & 11")

#18 Check leap year.
year=int(input('enter current year : '))
if year%400==0 or (year%100!=0 & year%4==0):
    print('given year is leap year ')
else:
    print('given year is not a leap year')

#19 Determine grade from marks
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: F")

#20 Check if a character is alphabet/digit
ch=input("enter a character :")
if ch.isalpha():
    print('given character is alphabet')
elif ch.isdigit():
    print('given character is digit')
else:
    print('special character')

#21 Find the day of week (1–7)
day = int(input("Enter day number (1–7): "))

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

if 1 <= day <= 7:
    print("Day is:", days[day-1])
else:
    print("Invalid day number")
 
#22 Print multiplication table of a number
num=int(input('enter a number : '))
for i in range(1,11):
    print(num ,"x", i ,'=', num*i)

#23 Print numbers from 1 to n / n to 1
num=int(input('enter a number : '))
for i in range(0,num):
    print(i)
print('reverse order')
for i in range(num,0,-1):
    print(i)

# 24. Print reverse of a string / characters of a string
s = input("Enter a string: ")
print("Reversed string:", s[::-1])
print("Characters in string:")
for ch in s:
    print(ch)

# 25. Convert to uppercase/lowercase
s = input("Enter a string: ")
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())

# 26. Count vowels in a string
s = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = 0
for ch in s:
    if ch in vowels:
        count += 1
print("Number of vowels:", count)

# 27. Find max/min in array
arr = list(map(int, input("Enter numbers separated by space: ").split()))

maximum = arr[0]
minimum = arr[0]
for num in arr:
    if num > maximum:
        maximum = num
    if num < minimum:
        minimum = num

print("Max:", maximum)
print("Min:", minimum)

# 28. Sum/average of array elements
total = 0
for num in arr:
    total += num
average = total / len(arr)

print("Sum:", total)
print("Average:", average)

# 29. Reverse an array
reversed_arr = []
for i in range(len(arr)-1, -1, -1):
    reversed_arr.append(arr[i])

print("Reversed array:", reversed_arr)


# 30. Sum of all even/odd numbers from 1 to n
n = int(input("Enter n: "))
even_sum = sum(i for i in range(1, n+1) if i % 2 == 0)
odd_sum = sum(i for i in range(1, n+1) if i % 2 != 0)
print("Sum of even numbers:", even_sum)
print("Sum of odd numbers:", odd_sum)

