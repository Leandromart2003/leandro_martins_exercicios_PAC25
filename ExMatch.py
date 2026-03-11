# Exercício 1
# dia = input("Dia: ").lower() [cite: 83]
# match dia: [cite: 142]
#     case "sábado" | "domingo": print("Fim de semana") [cite: 84]
#     case _: print("Dia útil") [cite: 83]

# Exercício 2
# nota = int(input("Nota (0-100): ")) [cite: 86]
# match nota: [cite: 142]
#     case n if n >= 90: print("Excelente") [cite: 87]
#     case n if n >= 70: print("Bom") [cite: 91]
#     case n if n >= 50: print("Suficiente") [cite: 89]
#     case _: print("Insuficiente") [cite: 90]

# Exercício 3
# pedido = {"tipo": "venda", "valor": 250} [cite: 97]
# match pedido: [cite: 142]
#     case {"tipo": "compra", "valor": v}: print(f"Compra de {v}€") [cite: 94]
#     case {"tipo": "venda", "valor": v}: print(f"Venda de {v}€") [cite: 97]
#     case _: print("Pedido desconhecido") [cite: 96]

# Exercício 4
# valor = [10, 20, 30] [cite: 106]
# match valor: [cite: 142]
#     case int(): print("Número inteiro") [cite: 100]
#     case float(): print("Número decimal") [cite: 101]
#     case str() if valor.isnumeric(): print("String numérica") [cite: 102]
#     case str(): print("String textual") [cite: 103]
#     case list(): print("Lista") [cite: 106]
#     case _: print("Tipo desconhecido") [cite: 105]

# Exercício5
# msg = input("Mensagem: ").lower() [cite: 108]
# match msg: [cite: 142]
#     case "olá" | "bom dia": print("Saudação") [cite: 109]
#     case m if m.endswith("?"): print("Pergunta") [cite: 113]
#     case m if "tchau" in m or "adeus" in m: print("Despedida") [cite: 111]
#     case _: print("Mensagem genérica") [cite: 112]

# Exercício6
# serv = {"status": "ok", "tempo_resposta": 350} [cite: 120]
# match serv: [cite: 142]
#     case {"status": "ok", "tempo_resposta": t} if t > 200: print("Servidor lento") [cite: 120]
#     case {"status": "ok"}: print("Servidor ativo") [cite: 116]
#     case {"status": "erro"}: print("Servidor indisponível") [cite: 118]
#     case _: print("Estado desconhecido") [cite: 119]

# Exercício 7
# prod = {"categoria": "eletrônico", "preco": 1500} [cite: 127]
# match prod: [cite: 142]
#     case {"categoria": "eletrônico", "preco": p} if p > 1000: print("Produto de luxo") [cite: 127]
#     case {"categoria": "eletrônico"}: print("Produto comum") [cite: 124]
#     case {"categoria": "alimento"}: print("Produto alimentar") [cite: 125]
#     case _: print("Categoria desconhecida") [cite: 126]

# Exercício 8
# op = input("Operação: ") [cite: 130]
# v1 = float(input("Num 1: ")) [cite: 130]
# v2 = float(input("Num 2: ")) [cite: 130]
# match op: [cite: 142]
#     case "soma": print(v1 + v2) [cite: 129]
#     case "subtrai": print(v1 - v2) [cite: 129]
#     case "multiplica": print(v1 * v2) [cite: 129]
#     case "divide": print(v1 / v2) [cite: 130]

# Exercício9
# req = {"metodo": "POST", "conteudo": ""} [cite: 137]
# match req: [cite: 142]
#     case {"metodo": "GET"}: print("Requisição GET recebida") [cite: 133]
#     case {"metodo": "POST", "conteudo": c} if c != "": print("Requisição POST com dados válidos") [cite: 134]
#     case {"metodo": "POST"}: print("Requisição POST sem dados") [cite: 137]
#     case _: print("Método não suportado") [cite: 136]

# Exercício10
# j1 = input("Jogador 1: ") [cite: 140]
# j2 = input("Jogador 2: ") [cite: 141]
# match (j1, j2): [cite: 142]
#     case (a, b) if a == b: print("Empate") [cite: 146]
#     case ("pedra", "tesoura") | ("tesoura", "papel") | ("papel", "pedra"): print("Jogador 1 venceu") [cite: 147]
#     case _: print("Jogador 2 venceu") [cite: 142]