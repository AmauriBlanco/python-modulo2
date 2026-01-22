def factorial(num):
    if num == 1:
        return 1
    return (num * factorial(num - 1))

number = int(input("Digite o número\n"))
print(f"O fatorial de {number} é {factorial(number)}")

