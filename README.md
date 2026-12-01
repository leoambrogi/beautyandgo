# Beauty and Go — Análise de Dados com Python

## 1. Apresentação da empresa 

A Beauty and Go é uma empresa do segmento de cosméticos, que atua na comercialização de produtos de beleza, higiene pessoal e autocuidado. A empresa atende consumidores de todos os gêneros, buscando oferecer produtos de qualidade e um bom atendimento.

Seu modelo de negócio envolve vendas pela internet e presencialmente. A empresa utiliza um galpão residencial como depósito, onde realiza o armazenamento e a organização dos produtos comercializados.

Entre os produtos vendidos estão shampoos, condicionadores, blushes, batons, óleos de cabelo, espumas de barbear, sabonetes e perfumes.

## 2. Objetivo do projeto

O objetivo deste trabalho é desenvolver um programa em Python capaz de organizar e analisar os dados de vendas da Beauty and Go, utilizando informações armazenadas em arquivos CSV e JSON.

A análise busca apresentar informações que possam auxiliar a administração da empresa na avaliação de seu desempenho comercial e no acompanhamento das metas estabelecidas.

O período analisado compreende 2 de agosto de 2026 a 5 de setembro de 2026. Os registros utilizados foram simulados para fins acadêmicos.

## 3. Arquivos do projeto

O projeto está organizado em cinco arquivos principais:

- **vendas.csv:** contém os registros de vendas da empresa, incluindo data, produto, quantidade vendida, preço unitário e categoria.
- **configuracao.json:** armazena as informações da empresa, o período analisado, a meta de faturamento, o orçamento de despesas e as categorias dos produtos.
- **contexto.txt:** apresenta o cenário da empresa, seu funcionamento e a origem dos dados utilizados no projeto.
- **analise.py:** contém o programa desenvolvido em Python, responsável por ler os arquivos e realizar os cálculos necessários para a análise.
- **README.md:** apresenta as informações gerais do projeto e as instruções para sua utilização.


## 4. Funcionamento do programa

O programa foi desenvolvido em Python e utiliza os módulos `csv` e `json` para realizar a leitura e organização dos dados da empresa.

Inicialmente, são carregadas as informações do contexto empresarial, do arquivo de configuração e dos registros de vendas. Em seguida, o programa realiza cálculos e organiza os resultados para apresentar uma análise do desempenho comercial da Beauty and Go.

As principais operações realizadas são:

1. Leitura dos arquivos CSV e JSON.
2. Cálculo do valor total de cada venda, considerando a quantidade e o preço unitário.
3. Cálculo do faturamento total do período.
4. Identificação da quantidade total de unidades vendidas e do número de registros.
5. Identificação do produto com maior quantidade vendida.
6. Cálculo do faturamento individual de cada produto.
7. Comparação do faturamento entre as categorias de produtos.
8. Identificação do produto que gera o maior faturamento.
9. Cálculo da média de faturamento por registro de venda.
10. Comparação do faturamento obtido com a meta estabelecida pela empresa.
11. Comparação entre o faturamento total e o orçamento previsto para despesas.

Ao final, os resultados são apresentados no terminal por meio de mensagens que permitem acompanhar o desempenho comercial da empresa.

## 5. Metas e informações administrativas

Para o período analisado, foram estabelecidos os seguintes parâmetros:

- **Meta de faturamento:** R$ 15.000,00.
- **Orçamento previsto para despesas:** R$ 8.000,00.

Esses valores serão utilizados como referência para acompanhar o desempenho comercial da empresa.

## 6. Como executar o programa

Para executar o projeto, é necessário ter o Python instalado no computador e manter os arquivos na mesma pasta.

Após abrir a pasta do projeto no Visual Studio Code, basta abrir o terminal e executar o comando:

python analise.py

O programa realizará a leitura dos arquivos e apresentará os resultados da análise no terminal.

Não é necessário instalar bibliotecas externas, pois o projeto utiliza os módulos `csv` e `json`, disponíveis na instalação padrão do Python.

## 7. Considerações finais

O desenvolvimento deste projeto permite aplicar conhecimentos de programação em Python na organização e análise de informações empresariais.

A utilização conjunta dos arquivos CSV e JSON demonstra como diferentes tipos de dados podem ser integrados para gerar informações úteis à administração, contribuindo para o acompanhamento dos resultados e a tomada de decisões.
