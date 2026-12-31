# Data Pilot

Construí este projeto para praticar análise de vendas com Python. Organizei o aplicativo em um painel e uma conversa. Deixo o Python calcular as métricas e o modelo escolher a ferramenta e explicar o resultado.

## Funcionalidades

- Painel Streamlit com receita, pedidos, ticket médio e gráfico mensal em Plotly.
- Filtro por categoria compartilhado com o chat.
- Conversa com ferramentas pelo OpenRouter.
- Consulta de receita por período com data inicial e final.

## Dados

Usei as planilhas BaseVendasCompleta.xlsx e CadastroProdutos.xlsx do desafio. A base de vendas contém itens de notas fiscais de janeiro a novembro de 2019. Para executar o projeto, preciso das duas planilhas originais.

Considero cada nota fiscal distinta um pedido. A base não informa status, clientes ou cidades, então não calculo cancelamentos nem clientes únicos. Calculo a receita multiplicando a quantidade pelo valor unitário de cada item.

## Como executar no VS Code (Windows)

### 1. Baixar e abrir o projeto

1. No GitHub, clico em **Code → Download ZIP** e extraio a pasta.
2. No VS Code, acesso **File → Open Folder** e escolho a pasta que contém app.py e requirements.txt.
3. Abro **Terminal → New Terminal**. Os comandos abaixo são executados nessa pasta, no PowerShell.

### 2. Criar o ambiente Python

Confiro se tenho Python 3.12 instalado.

```powershell
py -3.12 --version
```

Se ele não estiver instalado e eu estiver usando o gerenciador do Python para Windows, posso instalá-lo com o comando abaixo. Também posso baixar o Python 3.12 em [python.org](https://www.python.org/downloads/).

```powershell
py install 3.12
```

Crio o ambiente virtual e instalo as dependências.

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\python.exe -m pip install --upgrade pip
.\.venv312\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Importar as planilhas

Substituo os caminhos pelos locais reais dos meus arquivos. A importação gera os CSVs na pasta data.

```powershell
.\.venv312\Scripts\python.exe importar_excel.py "C:\caminho\BaseVendasCompleta.xlsx" "C:\caminho\CadastroProdutos.xlsx"
```

### 4. Configurar o OpenRouter

Crio o arquivo .env a partir do exemplo e abro no Bloco de Notas.

```powershell
Copy-Item .env.example .env
notepad .env
```

Preencho a chave obtida em [OpenRouter Keys](https://openrouter.ai/keys) e salvo o arquivo.

```env
OPENROUTER_API_KEY=cole_sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

Mantenho o .env local e uso apenas o .env.example no repositório. O painel funciona sem a chave, mas a conversa precisa dela e de acesso à internet.

### 5. Iniciar o painel

```powershell
.\.venv312\Scripts\python.exe -m streamlit run app.py
```

Abro [http://localhost:8501](http://localhost:8501) no navegador. No menu lateral, alterno entre **Painel** e **Conversa**. Para encerrar o aplicativo, pressiono Ctrl + C no terminal.

Posso testar a conversa com a pergunta “Qual foi a receita total?”. Com a base completa e sem filtro, espero R$ 3.539.134,47 de receita, 10.958 pedidos e ticket médio de R$ 322,97.

### Se algo falhar

- Se o pandas tentar compilar, confiro se estou usando o Python 3.12 do ambiente .venv312.
- Se faltarem os CSVs, repito a importação com os caminhos das duas planilhas.
- Se a conversa falhar, confiro se o arquivo se chama .env, se a chave foi preenchida e se reiniciei o Streamlit. Também posso tentar novamente quando o modelo gratuito estiver indisponível.

## Organização

- dados.py prepara os dados e salva o CSV limpo.
- metricas.py centraliza os cálculos do painel e do chat.
- chat.py descreve e executa as ferramentas pelo nome.
- app.py apresenta as duas telas.
- importar_excel.py converte as planilhas em CSV.

## Ferramentas

Uso receita para faturamento, pedidos para contar notas distintas, ticket_medio para receita por pedido, receita_mensal para a evolução e receita_periodo para consultar datas inclusivas no formato AAAA-MM-DD.

Para conferir os cálculos após importar a base original, executo

```powershell
.\.venv312\Scripts\python.exe -m unittest -v
```
