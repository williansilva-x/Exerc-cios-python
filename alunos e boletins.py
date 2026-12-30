print("ALUNOS E BOLETINS")
print(" 1- Cadastrar aluno \n 2- Mostrar boletim \n 3- Mostrar top 3 \n 0- sair ")
alunos=[]
while True:
    acao=input("O que deseja fazer: ")
    if acao=="1":
        nome=input("Digite o nome do aluno: ")
        soma=0
        for i in range(1, 4):
            nota=float(input(f"Digite a {i}º nota: "))
            while nota<0 or nota>10:
                nota=float(input("Insira uma nota de 1 a 10: "))
            soma+=nota
        media = soma/3
        alunos.append((media, nome))
    elif acao=="2":
        for media, nome in alunos:
            if media>=7:
                print(f"O aluno {nome} com a nota {media:.1f} foi: Aprovado")
            elif media>=5:
                 print(f"O aluno {nome} com a nota {media:.1f} ficou: Em recuperação")
            else:
                 print(f"O aluno {nome} com a nota {media:.1f} foi: reprovado")
    elif acao == "3":
        ordem=sorted(alunos, reverse=True)
        top3 = ordem[:3]
        for posicao, (media, nome) in enumerate(top3, start=1):
            print(f"O aluno {nome} ficou em {posicao}º com a nota {media:.1f}!")
    elif acao=="0":
        print("Saindo...")
        break
    else:
        print("Insira um valor válido")