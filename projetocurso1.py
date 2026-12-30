n1=int(input("Insira um número ímpar: "))
while n1 % 2 == 0:
    print("somente ímpares")
    n1=int(input("Insira um número ímpar: "))

for i in range(1, n1+1, 2):
    ast = "*"
    print(ast*i)
