 ###vazifa1
# kvadrat = lambda x: x ** 2
# son = 5
# print(kvadrat(son))  
###vazifa 2
# katta = lambda a, b: a if a > b else b

# a = 15
# b = 23
# print(katta(a, b))  
###vazifa 3
# sonlar = [2, 4, 6, 8, 10]
# natija = list(map(lambda x: x * 3, sonlar))
# print(natija)
####vazifa 4
# ismlar = ["ali", "vali", "sardor", "bobur"]
# natija = list(map(lambda x: x.upper(), ismlar))
# print(natija)
###vazifa 5
products = [
    ("laptop", 800),
    ("phone", 500),
    ("mouse", 25),
    ("keyboard", 70),
    ("monitor", 300)
]

osish = sorted(products, key=lambda x: x[1])
print("osish tartibida:", osish)
kamayish = sorted(products, key=lambda x: -x[1])
print("kamayish tartibida:", kamayish)
qimmat = list(filter(lambda x: x[1] > 100, products))
print("100$ dan qimmat:", qimmat)
####vazifa5
