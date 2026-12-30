precos = input("preço: ").split(",")
for i in range(len(precos)):
    precos[i] = int(precos[i])
itens = input("item: ").split(",")
orcamento_por_item = int(input("orçamento: "))

itens_acessiveis = []
nao_pode_pagar = 0
total_necessario = 0


# Escreva seu código abaixo
for i in range(len(precos)):
    if precos[i]<=orcamento_por_item:
        itens_acessiveis.append(itens[i])
        total_necessario+=precos[i]
    else:
        nao_pode_pagar+=1
print("Pode comprar:", itens_acessiveis)
print("Orçamento total necessário:", total_necessario)
print("Não pode pagar:", nao_pode_pagar)