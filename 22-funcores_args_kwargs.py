"""
Docstring for 22-funcores_args_kwargs
    args - Utilizamos ele quando não temos certeza de quantos argumentos queremos ter em uma função
            Esses argumentos são passados como tupla

    kwargs - Além dos valores podemos passar as respectivas chaves para cada argumento
            Esse argumentos são passados como um dicionário
"""

def sum(*num):
    sum_total = 0
    for n in num:
        sum_total += n
    print(f"A soma é de: {sum_total}")

sum(3,2,1,10)


#Kwargs

def presentation(**data):
    for key, value in data.items():
        print(f"{key} - {value}")

presentation(name="Python", category="Backend", level="Iniciandte")