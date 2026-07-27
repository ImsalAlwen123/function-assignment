#question-01
def list_length(lst):
    print("Length of the list is:", len(lst))
my_list = [10, 20, 30, 40, 50]
list_length(my_list)

#question-02
lst = [10, 20, 30, 40, 50]

for i in lst:
    print(i, end=" ")
    
#question-03
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
num = int(input("Enter a number: "))
print("Factorial of", num, "is", factorial(num))

# question4
pkr = float(input("Enter amount in PKR: "))
exchange_rate = 280
usd = pkr / exchange_rate
print("Amount in USD =", round(usd, 2))

# question5

num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is an Even number.")
else:
    print(num, "is an Odd number.")



