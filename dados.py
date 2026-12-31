"""Preparo os dados do painel e do chat."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent / "data"


def preparar_dados():
    vendas = pd.read_csv(DATA / "sales.csv", sep=";", decimal=",")
    produtos = pd.read_csv(DATA / "produtos.csv", sep=";", decimal=",")
    vendas["data"] = pd.to_datetime(vendas["data"], errors="raise")
    if vendas.isna().any().any():
        raise ValueError("Há campos vazios nas vendas.")
    # Removo linhas iguais e preservo os diferentes itens de cada nota.
    vendas = vendas.drop_duplicates()
    # Valido o cadastro para evitar multiplicar linhas na junção.
    vendas = vendas.merge(produtos, on="produto_id", how="left", validate="many_to_one")
    if vendas["categoria"].isna().any():
        raise ValueError("Há produtos sem categoria.")
    vendas["receita"] = (vendas["quantidade"] * vendas["valor_unitario"]).round(2)
    return vendas


def salvar_limpo():
    preparar_dados().to_csv(DATA / "sales_limpo.csv", sep=";", decimal=",", index=False, date_format="%Y-%m-%d")


def ler_limpo():
    return pd.read_csv(DATA / "sales_limpo.csv", sep=";", decimal=",", parse_dates=["data"])


if __name__ == "__main__":
    salvar_limpo()
