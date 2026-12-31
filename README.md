# Data Pilot

Construí este projeto para praticar análise de vendas com Python. Organizei o aplicativo em um painel e uma conversa. Deixo o Python calcular as métricas e o modelo escolher a ferramenta e explicar o resultado.

## Funcionalidades

- Painel Streamlit com receita, pedidos, ticket médio e gráfico mensal em Plotly.
- Filtro por categoria compartilhado com o chat.
- Conversa com chamadas de ferramentas pelo OpenRouter.
- Minha melhoria foi a consulta de receita por período.

## Dados

Usei as planilhas BaseVendasCompleta.xlsx e CadastroProdutos.xlsx do desafio. A base de vendas contém itens de notas fiscais de janeiro a novembro de 2019. Para gerar os CSVs locais, preciso das duas planilhas originais.

Considero cada nota fiscal distinta um pedido. A base não informa status, clientes ou cidades, então não calculo cancelamentos nem clientes únicos. A receita é quantidade multiplicada pelo valor unitário.

## Instalação

Preciso de Python 3.10 ou superior. Na pasta do projeto, executo:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
python importar_excel.py "caminho\BaseVendasCompleta.xlsx" "caminho\CadastroProdutos.xlsx"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Preencho OPENROUTER_API_KEY no .env. O modelo padrão é openrouter/free. Se trocar de modelo, confiro se ele aceita chamadas de ferramentas. Mantenho meu .env local e uso o exemplo no repositório.

## Organização

- dados.py prepara os dados e salva o CSV limpo.
- metricas.py centraliza os cálculos do painel e do chat.
- chat.py descreve e executa as ferramentas pelo nome.
- app.py apresenta as duas telas.
- importar_excel.py converte as planilhas em CSV.

## Ferramentas

Uso receita para faturamento, pedidos para contar notas distintas, ticket_medio para receita por pedido, receita_mensal para a evolução e receita_periodo para consultar datas inclusivas no formato AAAA-MM-DD.

Na base completa, conferi R$ 3.539.134,47 de receita, 10.958 notas e ticket médio de R$ 322,97. Posso comparar esses valores com o painel e o chat. Para testar os cálculos, executo python -m unittest -v depois de importar os dados.
