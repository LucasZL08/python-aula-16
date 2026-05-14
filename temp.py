#Exemplo 1
def soma (a, b, c):
    "Somar 3 valores"
    resultado = a + b + c
    return resultado
 
soma(int(input(), b, c))
 
 
#Exemplo 2
def media(a, b, c, d):
    media1 = (a + b)
    media2 = (c + d)
    media_geral = (media1 + media2) / 2
   
    return media1, media2, media_geral
 
res1, res2, res3 = media(10, 20, 30, 40)
 
print(res1)
print(res2)
print(res3)

########################################################
def operacoes(a, b):
    soma = a + b
    subtracao = a - b
    multiplicacao = a * b
    
    if b != 0:
        divisao = a / b
    else:
        divisao = "Não é possível dividir por zero"
    
    return soma, subtracao, multiplicacao, divisao


# Exemplo
print(operacoes(10, 2))
#########################################################

def fahrenheit_para_celsius(f):
    c = (f - 32) * 5/9
    return c


# Exemplo
print(fahrenheit_para_celsius(77))
############################################################################

def calcular_area():
    figura = input("Digite a figura (circulo ou retangulo): ").lower()
    
    if figura == "circulo":
        raio = float(input("Digite o raio: "))
        area = 3.14 * raio ** 2
        print("Área do círculo:", area)
    
    elif figura == "retangulo":
        base = float(input("Digite a base: "))
        altura = float(input("Digite a altura: "))
        area = base * altura
        print("Área do retângulo:", area)
    
    else:
        print("Figura inválida")


# Executar
calcular_area()
################################################################################

def media_notas():
    try:
        n1 = float(input("Nota 1: "))
        n2 = float(input("Nota 2: "))
        n3 = float(input("Nota 3: "))
        n4 = float(input("Nota 4: "))
        
        media = (n1 + n2 + n3 + n4) / 4
        return media
    
    except:
        return "Erro: digite apenas números"


# Exemplo
print(media_notas())
####################################################################################

def verificar_palavra():
    while True:
        palavra = input("Digite 'stop' ou 'continue': ").lower()
        
        if palavra == "stop":
            print("Você deve parar.")
            break
        
        elif palavra == "continue":
            print("Você pode continuar.")
            break
        
        else:
            print("Entrada inválida, tente novamente.")


# Executar
verificar_palavra()
 