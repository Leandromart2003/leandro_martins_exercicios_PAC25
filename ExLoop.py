# Exercício 1
# print("Pares: ", end="") [cite: 39]
# for i in range(2, 62, 2): print(i, end=" ") [cite: 39]
# print("\nÍmpares: ", end="") [cite: 39]
# for i in range(1, 61, 2): print(i, end=" ") [cite: 39]

# Exercício 2
# for i in range(10): [cite: 40]
#     n = int(input("Número: ")) [cite: 40]
#     if n % 2 == 0: print("Par") [cite: 40]
#     else: print("Ímpar") [cite: 40]

# Exercício 3
# soma = 0 [cite: 41]
# for i in range(10): [cite: 41]
#     soma += float(input("Nota: ")) [cite: 41]
# print(f"Média: {soma / 10}") [cite: 41]

# Exercício 4
# n = int(input("Número: ")) [cite: 42]
# divs = 0 [cite: 42]
# for i in range(1, n + 1): [cite: 42]
#     if n % i == 0: divs += 1 [cite: 42]
# if divs == 2: print("É primo") [cite: 42]
# else: print("Não é primo") [cite: 42]

# Exercício 5
# for i in range(1, 10001): print(i) [cite: 43]

# # Exercício 6
# encontrados = 0 [cite: 44]
# num = 2 [cite: 44]
# while encontrados < 10: [cite: 44]
#     divs = 0 [cite: 44]
#     for i in range(1, num + 1): [cite: 44]
#         if num % i == 0: divs += 1 [cite: 44]
#     if divs == 2: [cite: 44]
#         print(num) [cite: 44]
#         encontrados += 1 [cite: 44]
#     num += 1 [cite: 44]

# Exercício 7
# for i in range(10, 1001, 10): print(i) [cite: 45]

# Exercício 8
# for i in range(10, 1001, 10): print(i) [cite: 46]
# for i in range(15, 996, 10): print(i) [cite: 46]

# Exercício 9
# while True: [cite: 47, 48]
#     n = int(input("Valor (1-100): ")) [cite: 47]
#     if 1 <= n <= 100: break [cite: 47]

# Exercício 10
# n = int(input("Número: ")) [cite: 49]
# divs = 0 [cite: 49]
# for i in range(1, n + 1): [cite: 49]
#     if n % i == 0: divs += 1 [cite: 49]
# print(f"Possui {divs} divisores") [cite: 49]

# Exercício 11
# for i in range(1, 6): print(str(i) * i) [cite: 50, 51, 52, 53, 54, 55]

# Exercício 12
# num = int(input("Número base: ")) [cite: 57]
# contador = 0 [cite: 56]
# for i in range(1, num): [cite: 57]
#     print(f"{num}+{i}={num+i}, {num}-{i}={num-i}, {num}*{i}={num*i}, {num}/{i}={num/i:.2f}") [cite: 57]
#     contador += 4 [cite: 56]
# print(f"Total de operações: {contador}") [cite: 56]

# Exercício 13
# n = int(input("Tabuada: ")) [cite: 58]
# for i in range(1, 11): print(f"{n} x {i} = {n*i}") [cite: 58]

# Exercício 14
# for n in range(1, 101): [cite: 59]
#     for i in range(1, 11): print(f"{n} x {i} = {n*i}") [cite: 59]

# Exercício 15
# for i in range(256): [cite: 60]
#     print(f"{i}: {chr(i)}") [cite: 60]
#     if (i + 1) % 20 == 0: [cite: 61]
#         input("Pressione Enter para continuar...") [cite: 61]

# Exercício 16
# soma = 0 [cite: 62]
# cont = 0 [cite: 62]
# while cont < 30: [cite: 62]
#     n = int(input("Par (1-50): ")) [cite: 63]
#     if 1 <= n <= 50 and n % 2 == 0: [cite: 63]
#         soma += n [cite: 62]
#         cont += 1 [cite: 62]
# print(f"Média: {soma / 30}") [cite: 62]

# Exercício 17
# for i in range(1, 1001): [cite: 65]
#     if i % 5 == 0 and i % 3 != 0: print(i) [cite: 64]

# Exercício 18
# n = int(input("Até que número verificar perfeitos: ")) [cite: 66]
# for i in range(1, n + 1): [cite: 66]
#     soma = sum([d for d in range(1, i) if i % d == 0]) [cite: 67]
#     if soma == i: print(f"{i} é perfeito") [cite: 68]

# Exercício 19
# a, b = 1, 1 [cite: 70]
# for _ in range(60): [cite: 69]
#     print(a) [cite: 70]
#     a, b = b, a + b [cite: 72, 73, 74]

# Teste Final 1


# Teste Final 2
