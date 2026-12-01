
import csv
import json

# Leitura do contexto da empresa
with open("contexto.txt", "r", encoding="utf-8") as arquivo:
    contexto = arquivo.read()

print(contexto)

# Leitura das informacoes da empresa
with open("configuracao.json", "r", encoding="utf-8") as arquivo:
    configuracao = json.load(arquivo)

# Preparacao dos acumuladores
total_faturamento = 0.0
total_unidades = 0
quantidade_registros = 0

unidades_por_produto = {}
faturamento_por_produto = {}

unidades_por_categoria = {}
faturamento_por_categoria = {}

# Leitura e calculo das vendas

# Leitura e calculo das vendas
with open("vendas.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    print("Colunas encontradas:", leitor.fieldnames)

    for linha in leitor:

        produto = linha["produto"]
        categoria = linha["categoria"]
        quantidade = int(linha["quantidade"])
        preco_unitario = float(linha["preco_unitario"])

        valor_venda = quantidade * preco_unitario

        total_faturamento += valor_venda
        total_unidades += quantidade
        quantidade_registros += 1

        if produto in unidades_por_produto:
            unidades_por_produto[produto] += quantidade
            faturamento_por_produto[produto] += valor_venda
        else:
            unidades_por_produto[produto] = quantidade
            faturamento_por_produto[produto] = valor_venda

        if categoria in unidades_por_categoria:
            unidades_por_categoria[categoria] += quantidade
            faturamento_por_categoria[categoria] += valor_venda
        else:
            unidades_por_categoria[categoria] = quantidade
            faturamento_por_categoria[categoria] = valor_venda


# Identificacao do produto mais vendido
produto_mais_vendido = ""
maior_quantidade = 0

for produto in unidades_por_produto:
    if unidades_por_produto[produto] > maior_quantidade:
        maior_quantidade = unidades_por_produto[produto]
        produto_mais_vendido = produto

# Identificacao do produto com maior faturamento
produto_maior_faturamento = ""
maior_faturamento = 0.0

for produto in faturamento_por_produto:
    if faturamento_por_produto[produto] > maior_faturamento:
        maior_faturamento = faturamento_por_produto[produto]
        produto_maior_faturamento = produto

# Calculo da media de faturamento por registro
if quantidade_registros > 0:
    media_por_registro = total_faturamento / quantidade_registros
else:
    media_por_registro = 0

# Calculo do percentual de atingimento da meta
meta = configuracao["meta_faturamento"]
orcamento = configuracao["orcamento_despesas"]

if meta > 0:
    percentual_meta = (total_faturamento / meta) * 100
else:
    percentual_meta = 0

diferenca_meta = total_faturamento - meta
diferenca_orcamento = total_faturamento - orcamento

# Apresentacao dos resultados
print("\n====================================")
print("        ANALISE DE VENDAS")
print("           BEAUTY AND GO")
print("====================================")

print("Empresa:", configuracao["empresa"])
print("Periodo:", configuracao["periodo_inicio"], "a", configuracao["periodo_fim"])

# Resultados gerais
print("\nRESULTADOS GERAIS")

print("Numero de registros:", quantidade_registros)
print("Total de unidades vendidas:", total_unidades)
print(f"Faturamento total: R$ {total_faturamento:.2f}")
print(f"Media de faturamento por registro: R$ {media_por_registro:.2f}")

# Faturamento por produto
print("\nFATURAMENTO POR PRODUTO")

for produto in faturamento_por_produto:
    print(produto)
    print("Unidades vendidas:", unidades_por_produto[produto])
    print(f"Faturamento: R$ {faturamento_por_produto[produto]:.2f}")

# Faturamento por categoria
print("\nFATURAMENTO POR CATEGORIA")

for categoria in faturamento_por_categoria:
    print(categoria)
    print("Unidades vendidas:", unidades_por_categoria[categoria])
    print(f"Faturamento: R$ {faturamento_por_categoria[categoria]:.2f}")

# Desempenho dos produtos
print("\nDESEMPENHO DOS PRODUTOS")

print("Produto mais vendido:", produto_mais_vendido)
print("Quantidade vendida:", maior_quantidade, "unidades")

print("Produto com maior faturamento:", produto_maior_faturamento)
print(f"Faturamento do produto: R$ {maior_faturamento:.2f}")

# Comparacao das metas administrativas
print("\nMETAS ADMINISTRATIVAS")

print(f"Meta de faturamento: R$ {meta:.2f}")
print(f"Orcamento previsto para despesas: R$ {orcamento:.2f}")
print(f"Percentual da meta atingido: {percentual_meta:.2f}%")

if diferenca_meta >= 0:
    print(f"Meta atingida! Valor acima da meta: R$ {diferenca_meta:.2f}")
else:
    print(f"Meta nao atingida. Valor restante: R$ {meta - total_faturamento:.2f}")

# Comparacao entre faturamento e orcamento
print("\nCOMPARACAO FINANCEIRA")
print(f"Diferenca entre faturamento e orcamento de despesas: R$ {diferenca_orcamento:.2f}")

print("\n====================================")
print("           FIM DA ANALISE")
print("====================================")
