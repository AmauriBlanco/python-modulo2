power = lambda num: num ** 2
print(power(5))

is_even = lambda x: x % 2 == 0
print(is_even(4))
print(is_even(5))

div_num = lambda x, y: x / y
print(div_num(10, 5))
print(div_num(22, 2))

reverse_string = lambda s: s[::-1]
print(reverse_string("Amauri"))

movies_list = ["Matrix", "Teste2", "Teste3", "Interestelar"]

ratings = {
    "Matrix": [8.4, 9.0, 7,5],
    "Teste2": [3.4, 5.0, 5,5],
    "Teste3": [2.4, 2.0, 9,5],
    "Interestelar": [9.4, 9.0, 8,0]   
}

average_rating = lambda movie_name: sum(ratings[movie_name]) / len(ratings[movie_name])

print(f"A média do filme Matrix é: {average_rating("Matrix")}")
