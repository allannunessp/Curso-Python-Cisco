# john = 3
# mary = 2
# adam = 4

# total_apples = john + mary + adam
# print(total_apples)

# miles = 4
# conversor = 1.61
# kilometers = miles * conversor
# print(kilometers)

# round() é uma função que arredonda um número para o inteiro mais próximo

# para comentar no linux é ctrl + / , windows é ctrl + k + c ... e no mac é cmd + /

# print("Conta-me qualquer coisa...")
# anything = input()
# print("Hum...", anything, "... Realmente?")


# anything = input("Conta-me qualquer coisa...")
# print("Hum...", anything, "...Realmente?")

# input so entende String

# para o uso do input() numérico ele precisa ser colocado dentro de uma função de conversão, como int() ou float(), para que o valor seja convertido para o tipo desejado. Por exemplo:

# queroNumeor = int(input("Digite um número: "))
# print("O número digitado foi:", queroNumeor)

# leg_a = float(input("Insira o comprimento da primeira perna: "))
# leg_b = float(input("Insira o comprimento da segunda perna: "))
# print("O comprimento da hipotenusa é " + str((leg_a**2 + leg_b**2) ** .5))


# v1 = float(input("Digite um valor float para a variável a: ")) 
# v2 = float(input("Digite um valor float para a variável b: "))


# print ( "A soma de a + b é: ", v1 + v2)
# print ( "A subtração de a - b é: ", v1 - v2)
# print ( "A multiplicação de a * b é: ", v1 * v2)
# print ( "A divisão de a / b é: ", v1 / v2)

# print("\nIsso é tudo, pessoal!")

hour = int(input("Hora de início (horas): "))
mins = int(input("Hora de início (minutos): "))
dura = int(input("Duração do evento (minutos): "))

print("O evento terminará às " + str((hour + (mins + dura) // 60) % 24) + ":" + str((mins + dura) % 60))