# 1 função
def welcome():
    print("Bem vindo ao sistema!")

#media de notas
def calculate_average():
    num_ratings = int(input("Digite quantas avaliações deseja fazer pro filme: \n"))
    total = 0
    for _ in range(num_ratings):
        note = float(input("Digite a nota para o filme: \n"))
        total += note

    if num_ratings > 0:
        average = total / num_ratings
    else:
        average = 0
    return average
    
