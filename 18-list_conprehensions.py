listNumbers = [i for i in range(10) if i < 4]
print(listNumbers)

movieList = ["Titanic", "The GodFather", "Inception", "Matrix"]

moviesWithE = [movie for movie in movieList if 'e' in movie.lower()]
print(moviesWithE)

moviewWatched = [movie for movie in movieList if movie != "Matrix"]
print(moviewWatched)