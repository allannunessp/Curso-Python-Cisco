# 2.1.5 - LAB   Trabalhando com a função print()

print("Olá, Python!")
print("Allan Nunes da Silva")

# foi explicado o uso do \n para quebrar linhas e o uso do \t para tabulação

print("Meu nome é", "Python.", end=" ")
print("Monty Python.")

# Agora é o uso do sep= 

print("Meu", "nome", "é", "Monty", "Python.", sep="-")

print("Meu", "nome", "é", sep="_", end="*")
print("Monty", "Python.", sep="*", end="*\n")

# O sep="", pode ser usado para concatenar strings sem espaços entre elas

print("Multiplicada\n" * 2)

# Em Python é possivel deixar uma número mais legivel com _ ex: 1_000_000_000

print(1_000_000_000)

print(0o123) # octal

# Podemos usar o "E" , como 3 x 108 , seria 3E8

print(3E8) # 3 x 10^8

print(1e-22) # 1 x 10^-22