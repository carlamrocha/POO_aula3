
from utilitarios import ( 
    cadastrar_categoria,
    cadastrar_transacao,
    saldo_total,
)

#Categorias
categoria_receitas = cadastrar_categoria("Receitas")
categoria_contas = cadastrar_categoria("Contas fixas")
categoria_viagens = cadastrar_categoria("Viagens")
categoria_lazer = cadastrar_categoria("Lazer")

#transacoes
cadastrar_transacao(
    descricao="Salário jan 2024",
    valor=1000.0,
    categoria=categoria_receitas
)

cadastrar_transacao(
    descricao="Mesada",
    valor=50.0,
    categoria=categoria_receitas
)

cadastrar_transacao(
    descricao="Ingressos Show",
    valor=-150.0,
    categoria=categoria_lazer
)

cadastrar_transacao(
    descricao="Contas de luz",
    valor=-100.0,
    categoria=categoria_contas
)

cadastrar_transacao(
    descricao="Disney",
    valor=-400.0,
    categoria=categoria_viagens
)

total = saldo_total()
print("Saldo Total:", total)




