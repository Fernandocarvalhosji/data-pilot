# Data Pilot

Construí este projeto para praticar análise de vendas com Python. Organizei o aplicativo em um painel e uma conversa.

## Funcionalidades

- Painel Streamlit com receita, pedidos, ticket médio e gráfico mensal em Plotly.
- Filtro por categoria compartilhado com o chat.
- Conversa com ferramentas pelo OpenRouter.
- Consulta de receita por período com data inicial e final.

## Dados

Usei as planilhas BaseVendasCompleta.xlsx e CadastroProdutos.xlsx do desafio. A base de vendas contém itens de notas fiscais de janeiro a novembro de 2019.

## Como executar no VS Code (Windows)

### 1. Baixar e abrir o projeto

1. No GitHub, clico em **Code → Download ZIP** e extraia a pasta.
2. No VS Code, acesse **File → Open Folder** e escolha a pasta que contém app.py e requirements.txt.
3. Abra **Terminal → New Terminal**.

### 2. Criar o ambiente Python

Confira se você já tem Python 3.12 instalado.

```powershell
py -3.12 --version
```

Se ele não estiver instalado execute o comando a baixo

```powershell
py install 3.12
```

Crie o ambiente virtual e instale as dependências.

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\python.exe -m pip install --upgrade pip
.\.venv312\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Importar as planilhas

Substitua os caminhos pelos locais reais dos meus arquivos. A importação gera os CSVs na pasta data.

```powershell
.\.venv312\Scripts\python.exe importar_excel.py "C:\caminho\BaseVendasCompleta.xlsx" "C:\caminho\CadastroProdutos.xlsx"
```

### 4. Configurar o OpenRouter

Crie o arquivo .env no Bloco de Notas.

```powershell
Copy-Item .env.example .env
notepad .env
```

Preencha o bloco de notas com a chave obtida em [OpenRouter Keys](https://openrouter.ai/keys) e salve o arquivo.

```env
OPENROUTER_API_KEY=cole_sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

### 5. Iniciar o painel

```powershell
.\.venv312\Scripts\python.exe -m streamlit run app.py
```

Abra [http://localhost:8501](http://localhost:8501) no navegador. No menu lateral, altere entre **Painel** e **Conversa**. Para encerrar o aplicativo, pressiono Ctrl + C no terminal.


### Se algo falhar

- Se o pandas tentar compilar, confira se voce esta usando o Python 3.12 do ambiente .venv312.
- Se faltarem os CSVs, repita a importação com os caminhos das duas planilhas.
- Se a conversa falhar, confira se o arquivo se chama .env, se a chave foi preenchida e se reiniciou o Streamlit.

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
