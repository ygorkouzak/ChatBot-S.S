import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

_db = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])


def get_sessao(numero: str) -> dict:
    result = _db.table("sessoes").select("etapa, dados").eq("numero", numero).execute()
    if result.data:
        row = result.data[0]
        if row.get("dados") is None:
            row["dados"] = {}
        return row
    return {"etapa": "inicio", "dados": {}}


def save_sessao(numero: str, sessao: dict) -> None:
    _db.table("sessoes").upsert({
        "numero": numero,
        "etapa": sessao["etapa"],
        "dados": sessao["dados"]
    }).execute()


def reset_sessao(numero: str) -> None:
    _db.table("sessoes").upsert({
        "numero": numero,
        "etapa": "inicio",
        "dados": {}
    }).execute()


def salvar_solicitacao(numero: str, dados: dict) -> None:
    _db.table("solicitacoes").insert({
        "numero": numero,
        "placa": dados.get("placa"),
        "nome": dados.get("nome"),
        "contato": dados.get("contato"),
        "tipo": dados.get("tipo"),
        "descricao": dados.get("descricao"),
        "endereco": dados.get("endereco"),
        "cidade": dados.get("cidade"),
    }).execute()
