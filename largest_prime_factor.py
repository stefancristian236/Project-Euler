#lasrgest prime factor of 600851475143

number = 600851475143
divider = 2

while number > 1:
    if number % divider == 0:
        number = number / divider
    else:
        divider += 1

print(divider)