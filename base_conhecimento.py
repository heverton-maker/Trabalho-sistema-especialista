import json
from pathlib import Path

CAMINHO = Path(__file__).with_name("base_conhecimento.json")


def carregar():
    if not CAMINHO.exists():
        raise FileNotFoundError(f"Base de conhecimento não encontrada: {CAMINHO}")

    with CAMINHO.open(encoding="utf-8") as arquivo:
        base = json.load(arquivo)

    produtos = base.get("produtos")
    regras = base.get("regras")

    if not isinstance(produtos, dict) or not produtos:
        raise ValueError("Base inválida: 'produtos' deve ser um dicionário não vazio.")
    if not isinstance(regras, list) or not regras:
        raise ValueError("Base inválida: 'regras' deve ser uma lista não vazia.")

    return base, produtos, regras


BASE, produtos, regras = carregar()
