"""Centralizo os cálculos do painel e do chat."""
import pandas as pd


def filtrar(dados, categoria=None, inicio=None, fim=None):
    if categoria:
        dados = dados[dados["categoria"] == categoria]
    if inicio:
        dados = dados[dados["data"] >= pd.Timestamp(inicio)]
    if fim:
        dados = dados[dados["data"] < pd.Timestamp(fim) + pd.Timedelta(days=1)]
    return dados


def receita(dados):
    return round(float(dados["receita"].sum()), 2)


def pedidos(dados):
    # Conto notas distintas porque uma nota pode conter vários itens.
    return int(dados["nota_fiscal"].nunique())


def ticket_medio(dados):
    total = pedidos(dados)
    return round(receita(dados) / total, 2) if total else 0.0


def receita_mensal(dados):
    mensal = dados.groupby(dados["data"].dt.to_period("M"))["receita"].sum()
    return [{"mes": str(m), "receita": round(float(v), 2)} for m, v in mensal.items()]


def receita_periodo(dados, inicio, fim):
    if pd.Timestamp(inicio) > pd.Timestamp(fim):
        raise ValueError("A data inicial deve preceder a final.")
    return receita(filtrar(dados, inicio=inicio, fim=fim))
