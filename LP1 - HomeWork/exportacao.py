# --- 1. DECLARAÇÃO DE DADOS ---

# Listas com os nomes (Rótulos)
produtos = ["Café", "Leite", "Arroz"]
paises = ["Brasil", "Argentina", "Uruguai", "Paraguai"]

# Criação das matrizes 3x4 preenchidas com zeros
# Baseado no slide 7 do material 'Listas em Python - Matriz'
matriz_qtd = [[0] * 4 for i in range(3)]
matriz_valor = [[0] * 4 for i in range(3)]

# --- 2. FUNÇÕES ---

def exibir_matriz(matriz, nome_matriz):
    print(f"\n--- MATRIZ DE {nome_matriz} ---")
    
    # Imprime cabeçalho (Países)
    print(f"Produto    |  Brasil  | Argentina| Uruguai  | Paraguai")
    print("-" * 55)

    # Percorre as linhas e colunas para mostrar os dados
    # Baseado no slide 10 de 'Listas em Python - Matriz'
    for i in range(3):
        # Imprime o nome do produto
        print(f"{produtos[i]:10} |", end=" ")
        
        for j in range(4):
            # Imprime o valor formatado
            print(f"{matriz[i][j]:8.1f} |", end=" ")
        
        print() # Pula para a próxima linha

def preencher_matriz(matriz, nome_matriz):
    print(f"\n--- PREENCHER {nome_matriz} ---")
    
    # Laços aninhados para percorrer linha (i) e coluna (j)
    for i in range(3):
        for j in range(4):
            # Validação com Try-Except (baseado no arquivo funcoesPython)
            while True:
                try:
                    texto = f"Digite {nome_matriz} de {produtos[i]} para {paises[j]}: "
                    dado = float(input(texto))
                    matriz[i][j] = dado
                    break # Sai do while se der certo
                except:
                    print("Erro: Digite apenas números.")

def alterar_dado(matriz, nome_matriz):
    print(f"\n--- ALTERAR DADO EM {nome_matriz} ---")
    exibir_matriz(matriz, nome_matriz)
    
    while True:
        try:
            # Pede qual produto (linha)
            print("\nEscolha o Produto (Linha):")
            print("0: Café, 1: Leite, 2: Arroz")
            linha = int(input("Digite o número do produto (0-2): "))

            # Pede qual país (coluna)
            print("Escolha o País (Coluna):")
            print("0: Brasil, 1: Argentina, 2: Uruguai, 3: Paraguai")
            coluna = int(input("Digite o número do país (0-3): "))

            # Verifica se os índices existem (slide 8 de Matrizes)
            if (0 <= linha < 3) and (0 <= coluna < 4):
                novo_valor = float(input("Digite o novo valor: "))
                matriz[linha][coluna] = novo_valor
                print("Dado alterado com sucesso!")
                break
            else:
                print("Posição inválida. Tente novamente.")
        except:
            print("Erro: Digite números válidos.")

def encontrar_maior(matriz, nome_matriz):
    # Lógica baseada no Exemplo 4 do slide 11 de 'Listas em Python - Matriz'
    maior = matriz[0][0]
    prod_nome = produtos[0]
    pais_nome = paises[0]

    for i in range(3):
        for j in range(4):
            if matriz[i][j] > maior:
                maior = matriz[i][j]
                prod_nome = produtos[i]
                pais_nome = paises[j]

    print(f"\n--- MAIOR {nome_matriz} ---")
    print(f"Produto: {prod_nome}")
    print(f"País: {pais_nome}")
    print(f"Valor: {maior}")

# --- 3. MENU PRINCIPAL ---

# Estrutura While True baseada no slide 21 de 'Estruturas de Repetição'
while True:
    print("\n" + "="*30)
    print("MENU EXPORTAÇÃO")
    print("="*30)
    print("1 - Preencher Matriz QUANTIDADE")
    print("2 - Preencher Matriz VALOR")
    print("3 - Mostrar Matrizes")
    print("4 - Alterar dado na Matriz QUANTIDADE")
    print("5 - Alterar dado na Matriz VALOR")
    print("6 - Ver MAIOR Quantidade exportada")
    print("7 - Ver MAIOR Valor monetário")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")

    # Estrutura de Seleção (If/Elif) baseada no 'LPI-Unidade3'
    if opcao == "1":
        preencher_matriz(matriz_qtd, "QUANTIDADE")
    
    elif opcao == "2":
        preencher_matriz(matriz_valor, "VALOR MONETÁRIO")
        
    elif opcao == "3":
        exibir_matriz(matriz_qtd, "QUANTIDADE")
        exibir_matriz(matriz_valor, "VALOR MONETÁRIO")

    elif opcao == "4":
        alterar_dado(matriz_qtd, "QUANTIDADE")

    elif opcao == "5":
        alterar_dado(matriz_valor, "VALOR MONETÁRIO")

    elif opcao == "6":
        encontrar_maior(matriz_qtd, "QUANTIDADE")

    elif opcao == "7":
        encontrar_maior(matriz_valor, "VALOR MONETÁRIO")

    elif opcao == "0":
        print("Saindo do programa...")
        break # Encerra o loop While
        
    else:
        print("Opção inválida!")