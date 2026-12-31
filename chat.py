"""Conecto as ferramentas de métricas ao OpenRouter."""
import json
import os
from urllib.request import Request, urlopen
import metricas


def ferramenta(nome, descricao, propriedades=None, obrigatorios=None):
    return {"type": "function", "function": {
        "name": nome, "description": descricao,
        "parameters": {"type": "object", "properties": propriedades or {},
                       "required": obrigatorios or [], "additionalProperties": False}}}


# Explico quando usar cada função para ajudar o modelo a escolher.
FERRAMENTAS = [
    ferramenta("receita", "Soma a receita dos itens no filtro atual. Use para faturamento total."),
    ferramenta("pedidos", "Conta notas fiscais distintas no filtro atual."),
    ferramenta("ticket_medio", "Divide a receita pelas notas fiscais distintas."),
    ferramenta("receita_mensal", "Agrupa a receita por mês para mostrar a evolução."),
    ferramenta("receita_periodo", "Soma a receita entre duas datas inclusivas.",
               {"inicio": {"type": "string", "description": "Data inicial AAAA-MM-DD"},
                "fim": {"type": "string", "description": "Data final AAAA-MM-DD"}}, ["inicio", "fim"]),
]
FUNCOES = {nome: getattr(metricas, nome) for nome in
           ("receita", "pedidos", "ticket_medio", "receita_mensal", "receita_periodo")}


def responder(pergunta, dados, historico):
    chave = os.getenv("OPENROUTER_API_KEY")
    if not chave:
        raise ValueError("Configure OPENROUTER_API_KEY no .env.")
    mensagens = [{"role": "system", "content": "Responda em português. Use ferramentas para consultar números e explique apenas os resultados calculados. Os dados já estão filtrados pela categoria. Não há clientes ou cancelamentos na base."},
                 *historico[-6:], {"role": "user", "content": pergunta}]
    usou = False
    for _ in range(5):
        corpo = json.dumps({"model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
                            "messages": mensagens, "tools": FERRAMENTAS, "tool_choice": "auto"}).encode("utf-8")
        req = Request("https://openrouter.ai/api/v1/chat/completions", data=corpo,
                      headers={"Authorization": f"Bearer {chave}", "Content-Type": "application/json"})
        with urlopen(req, timeout=60) as resposta:
            mensagem = json.load(resposta)["choices"][0]["message"]
        chamadas = mensagem.get("tool_calls") or []
        if not chamadas:
            return (mensagem.get("content") or "Sem resposta.") if usou else "Não recebi uma consulta aos dados. Reformule a pergunta."
        mensagens.append({"role": "assistant", "content": mensagem.get("content"), "tool_calls": chamadas})
        for chamada in chamadas:
            try:
                f = chamada["function"]
                resultado = FUNCOES[f["name"]](dados, **json.loads(f["arguments"]))
                usou = True
            except (KeyError, ValueError, TypeError) as erro:
                resultado = {"erro": str(erro)}
            mensagens.append({"role": "tool", "tool_call_id": chamada["id"],
                              "content": json.dumps(resultado, ensure_ascii=False)})
    return "Não consegui concluir a consulta. Tente novamente."
