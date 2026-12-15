# ==========================================
# SISTEMA DE CONTROLE DE ESTOQUE
# Autor: Gabriel dos Reis Andrade
# RU: 5321849
# ==========================================

from datetime import datetime

# Produtos cadastrados inicialmente
estoque = {
    "Caneta": 100,
    "Caderno": 50,
    "Borracha": 30,
    "Lapis": 80
}


# Função para validar datas
def validar_data(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False


# Função para localizar produto
# Ignora letras maiúsculas e minúsculas
def localizar_produto(nome_digitado):
    for produto in estoque:
        if produto.lower() == nome_digitado.lower():
            return produto
    return None


while True:

    print("\n===================================")
    print("      CONTROLE DE ESTOQUE")
    print("===================================")
    print("1 - Cadastrar Produto")
    print("2 - Entrada de Produto")
    print("3 - Saída de Produto")
    print("4 - Consultar Estoque")
    print("5 - Sair")

    opcao = input("\nEscolha uma opção: ")

    # CADASTRAR PRODUTO
    if opcao == "1":

        while True:

            nome = input("\nNome do produto: ").strip()

            if nome == "":
                print("Erro: o nome não pode ficar vazio.")
                continue

            if localizar_produto(nome):
                print("Erro: produto já cadastrado.")
                continue

            break

        while True:

            try:
                quantidade = int(input("Quantidade inicial: "))

                if quantidade < 0:
                    print("Erro: a quantidade não pode ser negativa.")
                    continue

                break

            except ValueError:
                print("Erro: digite apenas números.")

        estoque[nome] = quantidade

        print("\nProduto cadastrado com sucesso!")
        print(f"Produto: {nome}")
        print(f"Quantidade inicial: {quantidade}")

    # ENTRADA DE PRODUTO
    elif opcao == "2":

        print("\nProdutos cadastrados:")

        for produto in estoque:
            print("-", produto)

        while True:

            produto_digitado = input(
                "\nSelecione o produto: "
            ).strip()

            produto = localizar_produto(produto_digitado)

            if produto:
                break

            print("Produto não encontrado. Tente novamente.")

        while True:

            try:

                quantidade = int(
                    input("Quantidade recebida: ")
                )

                if quantidade <= 0:
                    print("Digite um valor maior que zero.")
                    continue

                break

            except ValueError:
                print("Digite apenas números.")

        while True:

            data = input(
                "Data da entrada (DD/MM/AAAA): "
            )

            if validar_data(data):
                break

            print("Data inválida! Digite novamente.")

        confirmacao = input(
            "Confirmar entrada? (S/N): "
        ).upper()

        if confirmacao == "S":

            estoque[produto] += quantidade

            print("\nEntrada registrada com sucesso!")
            print(f"Produto: {produto}")
            print(f"Quantidade recebida: {quantidade}")
            print(f"Data: {data}")
            print(f"Estoque atual: {estoque[produto]}")

        else:
            print("Operação cancelada.")

    # SAÍDA DE PRODUTO
    elif opcao == "3":

        print("\nProdutos cadastrados:")

        for produto in estoque:
            print("-", produto)

        while True:

            produto_digitado = input(
                "\nSelecione o produto: "
            ).strip()

            produto = localizar_produto(produto_digitado)

            if produto:
                break

            print("Produto não encontrado. Tente novamente.")

        while True:

            try:

                quantidade = int(
                    input("Quantidade retirada: ")
                )

                if quantidade <= 0:
                    print("Digite um valor maior que zero.")
                    continue

                break

            except ValueError:
                print("Digite apenas números.")

        while True:

            responsavel = input(
                "Responsável: "
            ).strip()

            if responsavel != "":
                break

            print("Informe o responsável.")

        while True:

            data = input(
                "Data da saída (DD/MM/AAAA): "
            )

            if validar_data(data):
                break

            print("Data inválida! Digite novamente.")

        if quantidade > estoque[produto]:

            print(
                f"\nErro: quantidade insuficiente em estoque!"
            )
            print(
                f"Disponível: {estoque[produto]}"
            )
            continue

        confirmacao = input(
            "Confirmar saída? (S/N): "
        ).upper()

        if confirmacao == "S":

            estoque[produto] -= quantidade

            print("\nSaída registrada com sucesso!")
            print(f"Produto: {produto}")
            print(f"Quantidade retirada: {quantidade}")
            print(f"Responsável: {responsavel}")
            print(f"Data: {data}")
            print(f"Estoque atual: {estoque[produto]}")

        else:
            print("Operação cancelada.")

    # CONSULTAR ESTOQUE
    elif opcao == "4":

        print("\n========= ESTOQUE ATUAL =========")

        for produto, quantidade in estoque.items():
            print(
                f"{produto}: {quantidade} unidades"
            )

    # SAIR
    elif opcao == "5":

        print("\nSistema encerrado com sucesso!")
        break

    # OPÇÃO INVÁLIDA
    else:

        print("\nErro: opção inválida!")