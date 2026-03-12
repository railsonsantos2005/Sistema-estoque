# Estrutura principal do estoque
estoque: list[dict[str, object]] = []

def adicionar_produto(descricao: str, quantidade: int, valor: float) -> None:
    for produto in estoque:
        if produto["descricao"] == descricao:
            print("Produto já existe no estoque!")
            return

    novo_produto: dict[str, object] = {
        "descricao": descricao,
        "quantidade": quantidade,
        "valor": valor
    }

    estoque.append(novo_produto)
    print("Produto adicionado com sucesso!")


def consultar_estoque(descricao: str) -> dict[str, object] | None:
    for produto in estoque:
        if produto["descricao"] == descricao:
            return produto

    print("Produto não encontrado.")
    return None


def atualizar_preco(descricao: str, novo_valor: float) -> bool:
    for produto in estoque:
        if produto["descricao"] == descricao:
            produto["valor"] = novo_valor
            print("Preço atualizado com sucesso!")
            return True

    print("Produto não encontrado.")
    return False


# exemplo de uso
adicionar_produto("Mouse", 10, 50.0)
adicionar_produto("Teclado", 5, 120.0)

print(consultar_estoque("Mouse"))

atualizar_preco("Mouse", 60.0)

print(consultar_estoque("Mouse"))