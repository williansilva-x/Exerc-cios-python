def find_occurrences(text, pattern):
    pos=[]
    upos= len(text)-len(pattern)
    for i in range(0, upos+1):
        if text[i:len(pattern)+i] == pattern:
            pos.append(i)
    tup=(len(pos)>0,len(pos),pos)
    return tup
texto=input("Digite um texto para indentificar repetições: ")
repeticoes=input("Digite as repetições a serem encontradas: ")
print(find_occurrences(texto, repeticoes))