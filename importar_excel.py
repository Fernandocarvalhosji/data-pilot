"""Converto as planilhas do desafio em CSVs locais."""
import argparse
from pathlib import Path
import pandas as pd

MESES = {nome: n for n, nome in enumerate(
    ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"], 1)}


def importar(vendas, produtos, destino):
    destino.mkdir(parents=True, exist_ok=True)
    itens = pd.concat(pd.read_excel(vendas, sheet_name=None).values(), ignore_index=True)
    mes = itens["Mês"].astype(str).str.strip().str.lower().map(MESES)
    data = pd.to_datetime({"year": itens["Ano"], "month": mes, "day": itens["Dia"]}, errors="raise")
    saida = pd.DataFrame({"data": data.dt.strftime("%Y-%m-%d"),
                          "nota_fiscal": itens["Nota Fiscal"].astype("int64"),
                          "produto_id": itens["cdProduto"].astype("int64"),
                          "quantidade": itens["Quantidade"], "valor_unitario": itens["Valor Unitário"]})
    cadastro = pd.read_excel(produtos).rename(columns={"Cod Produto": "produto_id", "Grupo Produto": "grupo", "Linha Produto": "categoria"})
    saida.to_csv(destino / "sales.csv", sep=";", decimal=",", index=False)
    cadastro[["produto_id", "grupo", "categoria"]].to_csv(destino / "produtos.csv", sep=";", decimal=",", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("vendas", type=Path)
    parser.add_argument("produtos", type=Path)
    parser.add_argument("--destino", type=Path, default=Path("data"))
    args = parser.parse_args()
    importar(args.vendas, args.produtos, args.destino)
