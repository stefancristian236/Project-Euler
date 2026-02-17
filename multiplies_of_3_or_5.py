#If we list all the numbers bellow 10 that are multiple of 10 that are multiples 
#of 3 or 5 we get the sum 23
#Find the sum of all the multiples of 3 or 5 below 1000
#Problem #1

sum = 0;

for number in range(1, 1000):
    if (number % 3 == 0) or (number % 5 == 0):
        sum += number

print(sum)