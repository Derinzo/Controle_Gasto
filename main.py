from database import criar_tabelas, adicionar_categoria, adicionar_transacao, listar_transacoes, calcular_saldo

criar_tabelas()

for cat in ["Moradia", "Alimentação", "Transporte", "Assinaturas", "Lazer"]:
    try:
        adicionar_categoria(cat)
    except Exception:
        pass

adicionar_transacao("Salário", 2500.00, "receita", None, "2026-07-29")
adicionar_transacao("Mercado do mês", 350.00, "gasto", 2, "2026-07-29")

for t in listar_transacoes():
    print(dict(t))
    saldo = calcular_saldo()
print(f"Saldo atual: R$ {saldo:.2f}")