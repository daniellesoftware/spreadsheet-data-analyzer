import csv
from collections import defaultdict

def analisar_planilha(arquivo_entrada, arquivo_saida):
    faturamento_total = 0.0
    custo_total = 0.0
    vendas_por_categoria = defaultdict(float)
    lucro_por_vendedor = defaultdict(float)
    produto_mais_vendido = ("", 0)

    with open(arquivo_entrada, mode="r", encoding="utf-8") as file:
        leitor = csv.DictReader(file)
        
        for linha in leitor:
            produto = linha["Produto"]
            categoria = linha["Categoria"]
            qtd = int(linha["Quantidade"])
            preco = float(linha["Preco_Unitario"])
            custo = float(linha["Custo_Unitario"])
            vendedor = linha["Vendedor"]

            receita = qtd * preco
            custo_operacional = qtd * custo
            lucro = receita - custo_operacional

            faturamento_total += receita
            custo_total += custo_operacional
            vendas_por_categoria[categoria] += receita
            lucro_por_vendedor[vendedor] += lucro

            if qtd > produto_mais_vendido[1]:
                produto_mais_vendido = (produto, qtd)

    lucro_liquido = faturamento_total - custo_total
    margem_lucro = (lucro_liquido / faturamento_total) * 100 if faturamento_total > 0 else 0
    melhor_vendedor = max(lucro_por_vendedor.items(), key=lambda x: x[1])

    relatorio = [
        "==========================================",
        "   RELATÓRIO EXECUTIVO DE VENDAS (KPIs)   ",
        "==========================================",
        f"Faturamento Total:  R$ {faturamento_total:,.2f}",
        f"Custo Total:        R$ {custo_total:,.2f}",
        f"Lucro Líquido:      R$ {lucro_liquido:,.2f}",
        f"Margem de Lucro:    {margem_lucro:.1f}%",
        "------------------------------------------",
        f"Produto Líder (Qtd): {produto_mais_vendido[0]} ({produto_mais_vendido[1]} un.)",
        f"Top Vendedor (Lucro): {melhor_vendedor[0]} (R$ {melhor_vendedor[1]:,.2f})",
        "------------------------------------------",
        "Faturamento por Categoria:"
    ]

    for cat, valor in vendas_por_categoria.items():
        relatorio.append(f"  - {cat}: R$ {valor:,.2f}")

    relatorio.append("==========================================")

    texto_final = "\n".join(relatorio)
    print(texto_final)

    with open(arquivo_saida, mode="w", encoding="utf-8") as out:
        out.write(texto_final)

if __name__ == "__main__":
    analisar_planilha("vendas.csv", "relatorio_executivo.txt")
