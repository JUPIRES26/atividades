# Exercício 2.3
nome = input("Qual é o seu nome? ")
print("Olá,", nome)


# Exercício 2.4
a = 3
b = 5
resultado = (2 * a) * (3 * b)
print("O resultado de 2a x 3b é:", resultado)



# Exercício 2.5
valor1 = 10
valor2 = 20
valor3 = 30

soma = valor1 + valor2 + valor3

print("A soma das três variáveis é:", soma)



# Exercício 2.6
salario = 750.00
porcentagem_aumento = 15

aumento = salario * (porcentagem_aumento / 100)

novo_salario = salario + aumento

print("Salário antigo: R$", salario)
print("Valor do aumento: R$", aumento)
print("Novo salário com 15% de aumento: R$", novo_salario)




# Exercício 3.4
salario = float(input("Digite o valor do salário: R$ "))

deve_pagar = salario > 1200.00

print("Deve pagar imposto?", deve_pagar)





# Exercício 3.6
materia1 = float(input("Nota da matéria 1: "))
materia2 = float(input("Nota da matéria 2: "))
materia3 = float(input("Nota da matéria 3: "))

aprovado = materia1 > 7 and materia2 > 7 and materia3 > 7

print("O aluno foi aprovado?", aprovado)




# Programa 3.1 
divida = 0
compra = 100
divida = divida + compra
co111pra = 200
divida = divida + compra
compra = 300
divida = divida + compra
compra = 0
print(divida)




# Exercício 3.7
num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))

soma = num1 + num2

print("A soma dos dois números é:", soma)




# Exercício 3.8
metros = float(input("Digite o valor em metros: "))

milimetros = metros * 1000

print(f"{metros} metros equivalem a {milimetros:.0f} milímetros.")




# Exercício 3.9
dias = int(input("Quantidade de dias: "))
horas = int(input("Quantidade de horas: "))
minutos = int(input("Quantidade de minutos: "))
segundos = int(input("Quantidade de segundos: "))

total_segundos = (dias * 24 * 3600) + (horas * 3600) + (minutos * 60) + segundos

print("O total convertido em segundos é:", total_segundos)




# Exercício 3.10
salario = float(input("Digite o salário atual: R$ "))
porcentagem = float(input("Digite a porcentagem de aumento: "))

valor_aumento = salario * (porcentagem / 100)
novo_salario = salario + valor_aumento

print(f"Valor do aumento: R$ {valor_aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")




# Exercício 3.11
preco_mercadoria = float(input("Digite o preço da mercadoria: R$ "))
percentual_desconto = float(input("Digite o percentual de desconto: "))

valor_desconto = preco_mercadoria * (percentual_desconto / 100)
preco_a_pagar = preco_mercadoria - valor_desconto

print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Preço a pagar: R$ {preco_a_pagar:.2f}")




# Exercício 3.12
distancia = float(input("Digite a distância a percorrer (em km): "))
velocidade_media = float(input("Digite a velocidade média esperada (em km/h): "))

tempo_horas = distancia / velocidade_media

print(f"O tempo estimado de viagem é de {tempo_horas:.2f} horas.")




# Exercício 3.13
celsius = float(input("Digite a temperatura em °C: "))

fahrenheit = ((9 * celsius) / 5) + 32

print(f"{celsius}°C equivale a {fahrenheit:.1f}°F.")




# Exercício 3.14
km_percorridos = float(input("Quantidade de km percorridos: "))
dias_alugados = int(input("Quantidade de dias de aluguel: "))

preco_dias = dias_alugados * 60
preco_km = km_percorridos * 0.15
total_pagar = preco_dias + preco_km

print(f"Total a pagar pelo aluguel: R$ {total_pagar:.2f}")




# Exercício 3.15
cigarros_por_dia = int(input("Quantidade de cigarros fumados por dia: "))
anos_fumando = int(input("Quantos anos já fumou: "))

total_cigarros = anos_fumando * 365 * cigarros_por_dia

total_minutos_perdidos = total_cigarros * 10

dias_perdidos = total_minutos_perdidos / (24 * 60)

print(f"Um fumante perderá aproximadamente {dias_perdidos:.1f} dias de vida.")




# Exercício 4.2
velocidade = float(input("Digite a velocidade do carro (em km/h): "))

if velocidade > 80:
    print("Você foi multado por excesso de velocidade!")
    
    km_acima = velocidade - 80
    
    multa = km_acima * 5
    
    print(f"O valor da sua multa é de: R$ {multa:.2f}")
else:
    print("Velocidade dentro do limite permitido. Boa viagem!")



    # Exercício 4.3
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))

if b > maior:
    maior = b
if c > maior:
    maior = c

menor = a
if b < menor:
    menor = b
if c < menor:
    menor = c

print(f"O maior número digitado foi: {maior}")
print(f"O menor número digitado foi: {menor}")




# Exercício 4.4
salario = float(input("Digite o salário atual do funcionário: R$ "))

if salario > 1250.00:
    porcentagem = 10
else:
    porcentagem = 15

valor_aumento = salario * (porcentagem / 100)
novo_salario = salario + valor_aumento

print(f"Porcentagem de aumento aplicada: {porcentagem}%")
print(f"Valor do aumento: R$ {valor_aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")




# Exercício 4.6
distancia = float(input("Digite a distância que deseja percorrer (em km): "))

if distancia <= 200:
    preco_por_km = 0.50
else:
    preco_por_km = 0.45

preco_passagem = distancia * preco_por_km

print(f"Tarifa aplicada: R$ {preco_por_km:.2f} por km")
print(f"Preço total da passagem: R$ {preco_passagem:.2f}")



# Exercício 4.8
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operacao = input("Escolha a operação desejada (+, -, *, /): ")

if operacao == "+":
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")
elif operacao == "-":
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")
elif operacao == "*":
    resultado = num1 * num2
    print(f"Resultado: {num1} * {num2} = {resultado}")
elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
    else:
        print("Erro: Não é possível dividir por zero.")
else:
    print("Operação inválida!")




# Exercício 4.9
valor_casa = float(input("Qual o valor da casa a comprar? R$ "))
salario = float(input("Qual o seu salário mensal? R$ "))
anos_pagar = int(input("Em quantos anos deseja pagar? "))

meses = anos_pagar * 12
prestacao = valor_casa / meses

limite_prestacao = salario * 0.30

print(f"\nValor da prestação mensal: R$ {prestacao:.2f}")
print(f"Limite máximo permitido (30% do salário): R$ {limite_prestacao:.2f}")

if prestacao <= limite_prestacao:
    print("Empréstimo APROVADO!")
else:
    print("Empréstimo RECUZADO. A prestação excede 30% do seu salário.")



# Exercício 5.1
x = 1

while x <= 100:
    print(x)
    x = x + 1 



# Exercício 5.2
x = 50

while x <= 100:
    print(x)
    x = x + 1




# Exercício 5.3
x = 10

while x >= 0:
    print(x)
    x = x - 1

print("Fogo!")




# Exercício 5.4
fim = int(input("Digite o último número da contagem: "))

x = 1

while x <= fim:
    print(x)
    x = x + 2 






# Exercício 5.5
contador = 1

print("Os 10 primeiros múltiplos de 3 são:")

while contador <= 10:
    multiplo = contador * 3
    print(multiplo)
    contador = contador + 1





# Exercício 5.6
tabuada = 2
contador = 1

while contador <= 10:
    resultado = tabuada * contador
    
    print(f"{tabuada} x {contador} = {resultado}")
    contador = contador + 1






# Exercício 5.7
tabuada = int(input("Montar a tabuada de qual número? "))
inicio = int(input("Começar em qual número? "))
fim = int(input("Terminar em qual número? "))

contador = inicio

while contador <= fim:
    resultado = tabuada * contador
    print(f"{tabuada} x {contador} = {resultado}")
    contador = contador + 1





# Exercício 5.8
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

resultado = 0
contador = 1

while contador <= num2:
    resultado = resultado + num1
    contador = contador + 1

print(f"O resultado da multiplicação é: {resultado}")





# Exercício 5.9
dividendo = int(input("Digite o dividendo (número a ser dividido): "))
divisor = int(input("Digite o divisor (número que vai dividir): "))

dividendo_original = dividendo

quociente = 0

while dividendo >= divisor:
    dividendo = dividendo - divisor
    quociente = quociente + 1

resto = dividendo

print(f"\nDivisão: {dividendo_original} ÷ {divisor}")
print(f"Resultado inteiro (Quociente): {quociente}")
print(f"Resto da divisão: {resto}")



# Exercício 5.11
deposito_inicial = float(input("Digite o depósito inicial: R$ "))
taxa_juros = float(input("Digite a taxa de juros da poupança (ex: 0.5 para 0.5%): "))

saldo = deposito_inicial
mes = 1

print("\n--- Evolução do Saldo Mês a Mês ---")
while mes <= 24:
    
    juro_do_mes = saldo * (taxa_juros / 100)
    saldo = saldo + juro_do_mes
    
    print(f"Mês {mes:02d}: R$ {saldo:.2f}")
    mes = mes + 1

total_juros = saldo - deposito_inicial

print("-" * 35)
print(f"Total ganho com juros no período: R$ {total_juros:.2f}")
print(f"Saldo final total: R$ {saldo:.2f}")





# Exercício 5.12
deposito_inicial = float(input("Digite o depósito inicial: R$ "))
deposito_mensal = float(input("Digite o valor do depósito mensal: R$ "))
taxa_juros = float(input("Digite a taxa de juros (em %): "))

saldo = deposito_inicial
total_investido = deposito_inicial
mes = 1

print("\n--- Evolução com Depósitos Mensais ---")
while mes <= 24:
  
    saldo = saldo + deposito_mensal
    total_investido = total_investido + deposito_mensal
    
    juro_do_mes = saldo * (taxa_juros / 100)
    saldo = saldo + juro_do_mes
    
    print(f"Mês {mes:02d}: R$ {saldo:.2f}")
    mes = mes + 1

total_juros = saldo - total_investido

print("-" * 38)
print(f"Total investido do próprio bolso: R$ {total_investido:.2f}")
print(f"Total ganho apenas com juros: R$ {total_juros:.2f}")
print(f"Saldo final total: R$ {saldo:.2f}")





# Exercício 5.13
divida_inicial = float(input("Digite o valor inicial da dívida: R$ "))
juro_mensal = float(input("Digite o juro mensal da dívida (em %): "))
pagamento_mensal = float(input("Digite o valor que será pago mensalmente: R$ "))

if pagamento_mensal <= (divida_inicial * (juro_mensal / 100)):
    print("\nErro: O pagamento mensal é muito baixo! A dívida crescerá para sempre.")
else:
    divida = divida_inicial
    meses = 0
    total_pago = 0
    total_juros_pago = 0

    while divida > 0:
        
        juro_do_mes = divida * (juro_mensal / 100)
        divida = divida + juro_do_mes
        total_juros_pago = total_juros_pago + juro_do_mes
        
        if divida >= pagamento_mensal:
            divida = divida - pagamento_mensal
            total_pago = total_pago + pagamento_mensal
        else:
            
            total_pago = total_pago + divida
            divida = 0
            
        meses = meses + 1

    print("\n--- Resumo da Quitação da Dívida ---")
    print(f"Quantidade de meses para pagar: {meses} meses")
    print(f"Total efetivamente pago: R$ {total_pago:.2f}")
    print(f"Total de juros pagos no período: R$ {total_juros_pago:.2f}")




# Exercício 5.14
soma = 0
quantidade = 0

print("Digite vários números inteiros (ou digite 0 para sair):")

while True:
    numero = int(input("Digite um número: "))
    
    if numero == 0:
        break
        
    soma = soma + numero
    quantidade = quantidade + 1

if quantidade > 0:
    media = soma / quantidade
    print("\n--- Estatísticas Finais ---")
    print(f"Quantidade de números digitados: {quantidade}")
    print(f"Soma de todos os números: {soma}")
    print(f"Média aritmética: {media:.2f}")
else:
    print("\nNenhum número válido foi digitado para calcular as estatísticas.")






# Exercício 5.18
valor = int(input("Digite o valor a pagar: R$ "))

cedulas = 0
atual = 100
apagar = valor

while True:
    if atual <= apagar:
        apagar -= atual
        cedulas += 1
    else:
        if cedulas > 0:
            print(f"{cedulas} cédula(s) de R$ {atual}")
        if apagar == 0:
            break
        # Nova sequência lógica incluindo o 100
        if atual == 100:
            atual = 50
        elif atual == 50:
            atual = 20
        elif atual == 20:
            atual = 10
        elif atual == 10:
            atual = 5
        elif atual == 5:
            atual = 1
        cedulas = 0






# Exercício 5.19
valor = float(input("Digite o valor a pagar: "))

apagar = int(round(valor * 100))

cédulas = 0
atual = 10000 

while True:
    if atual <= apagar:
        apagar -= atual
        cédulas += 1
    else:
        if cédulas > 0:
        
            if atual >= 100:
                print(f"{cédulas} cédula(s)/moeda(s) de R${atual / 100:.2f}")
            else:
                print(f"{cédulas} moeda(s) de {atual} centavo(s)")
        if apagar == 0:
            break
            
        if atual == 10000: atual = 5000   
        elif atual == 5000: atual = 2000 
        elif atual == 2000: atual = 1000  
        elif atual == 1000: current = 500   
        elif atual == 500:  atual = 100   
        elif atual == 100:  atual = 50    
        elif atual == 50:   atual = 10    
        elif atual == 10:   atual = 5     
        elif atual == 5:    atual = 2     
        elif atual == 2:    atual = 1     
        
        cédulas = 0





# Exercício 5.21
while True:
    valor = int(input("Digite o valor a pagar (ou 0 para sair): "))
    if valor == 0:
        print("Encerrando o caixa eletrônico.")
        break
        
    cédulas = 0
    atual = 50
    apagar = valor
    
    while True:
        if atual <= apagar:
            apagar -= atual
            cédulas += 1
        else:
            if cédulas > 0:
                print(f"{cédulas} cédula(s) de R${atual}")
            if apagar == 0:
                break
            if atual == 50:
                atual = 20
            elif atual == 20:
                atual = 10
            elif atual == 10:
                atual = 5
            elif atual == 5:
                atual = 1
            cédulas = 0
    print("-" * 30)





# Exercício 5.22
while True:
    print("\n--- MENU DE TABUADAS ---")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")
    
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 5:
        print("Saindo do programa...")
        break
    elif opcao < 1 or opcao > 5:
        print("Opção inválida! Tente novamente.")
        continue
        
    n = int(input("Tabuada de qual número? "))
    i = 1
    
    while i <= 10:
        if opcao == 1:
            print(f"{n} + {i} = {n + i}")
        elif opcao == 2:
            print(f"{n + i} - {n} = {i}")  
        elif opcao == 3:
            print(f"{n} x {i} = {n * i}")
        elif opcao == 4:
            print(f"{n * i} / {n} = {i}") 
        i += 1





# Exercício 5.23
número = int(input("Digite um número inteiro: "))

if número < 2:
    primo = False
elif número == 2:
    primo = True
elif número % 2 == 0:
    primo = False
else:
    primo = True
    divisor = 3
    while divisor < número:
        if número % divisor == 0:
            primo = False
            break
        divisor += 2 

if primo:
    print(f"O número {número} é PRIMO.")
else:
    print(f"O número {número} NÃO é primo.")





# Exercício 5.24
n = int(input("Quantos números primos você deseja encontrar? "))

encontrados = 0
testado = 2

while encontrados < n:
    
    if testado == 2:
        primo = True
    elif testado % 2 == 0:
        primo = False
    else:
        primo = True
        divisor = 3
        while divisor < testado:
            if testado % divisor == 0:
                primo = False
                break
            divisor += 2
            
    if primo:
        print(testado, end=" ")
        encontrados += 1
        
    testado += 1
print("\nFim da lista.")






# Exercício 5.25
n = float(input("Digite um número para calcular a raiz quadrada: "))

b = 2.0  

while True:
    p = (b + (n / b)) / 2
    quadrado_p = p * p
    
    
    diferenca = n - quadrado_p
    if diferenca < 0:
        diferenca = -diferenca
        
    if diferenca < 0.0001:
        break
    b = p

print(f"A raiz quadrada aproximada de {n} é {p:.4f}")






# Exercício 5.26
dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

resto = dividendo

while resto >= divisor:
    resto -= divisor

print(f"O resto da divisão inteira é: {resto}")





# Exercício 5.27
dado = input("Digite um número (ou palavra) para verificar se é palíndromo: ")

processado = dado.replace(" ", "").lower()
invertido = processado[::-1]

if processado == invertido:
    print(f"Sim! '{dado}' é um palíndromo.")
else:
    print(f"Não! '{dado}' não é um palíndromo.")





# Exercício 6.2
lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

lista3 = lista1 + lista2

print("Exercício 6.2:")
print(f"Lista 1: {lista1}")
print(f"Lista 2: {lista2}")
print(f"Lista 3 (combinada): {lista3}")






# Exercício 6.3
lista_a = [1, 2, 3, 4]
lista_b = [3, 4, 5, 6]

lista_resultado = []

for elemento in lista_a:
    if elemento not in lista_resultado:
        lista_resultado.append(elemento)

for elemento in lista_b:
    if elemento not in lista_resultado:
        lista_resultado.append(elemento)

print("\nExercício 6.3:")
print(f"Lista A: {lista_a}")
print(f"Lista B: {lista_b}")
print(f"Lista 3 (sem repetidos): {lista_resultado}")




# Exercicio 6.7
expressao = input("Digite a expressão com parênteses: ")

pilha = []

correto = True

for caractere in expressao:
    if caractere == "(":
        
        pilha.append("(")
    elif caractere == ")":
        
        if len(pilha) > 0:
            pilha.pop() 
        else:
            
            correto = False
            break

if correto and len(pilha) == 0:
    print("OK")
else:
    print("Erro")