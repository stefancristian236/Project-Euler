#find the sum of even valued terms in a fibonacii sequence
#problem #2

sum = 0
a = 0
b = 1
aux = 0

while aux <= 4000000:
    if aux % 2 == 0:
        sum += aux
    aux = a + b
    a = b
    b = aux

print (sum) #4613732