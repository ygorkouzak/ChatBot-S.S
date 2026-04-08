from google.cloud import bigquery

_client = bigquery.Client(project="gcp-maas-proj-manutencao")

_QUERY = """
    SELECT
        TJ_ORDEM,
        TJ_CODBEM,
        TJ_SERVICO,
        TJ_SITUACA,
        TJ_DTPRINI,
        TJ_HOPRINI,
        TJ_DTPRFIM,
        TJ_HOPRFIM,
        TJ_OBSERVA
    FROM `gcp-maas-proj-manutencao.silver.MAAS_STJ`
    WHERE TJ_SOLICI = @codigo
    LIMIT 10
"""


def consultar_ss(codigo: str) -> str:
    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter("codigo", "STRING", codigo)
        ]
    )

    rows = list(_client.query(_QUERY, job_config=job_config).result())

    if not rows:
        return f"Nenhuma S.S encontrada para o código *{codigo}*."

    linhas = [f"🔍 *S.S {codigo}* — {len(rows)} registro(s) encontrado(s):\n"]

    for i, row in enumerate(rows, 1):
        linhas.append(
            f"*{i}.* Ordem: {row.TJ_ORDEM}\n"
            f"   Bem: {row.TJ_CODBEM}\n"
            f"   Serviço: {row.TJ_SERVICO}\n"
            f"   Situação: {row.TJ_SITUACA}\n"
            f"   Início: {row.TJ_DTPRINI} {row.TJ_HOPRINI}\n"
            f"   Fim: {row.TJ_DTPRFIM} {row.TJ_HOPRFIM}\n"
            f"   Obs: {row.TJ_OBSERVA or '-'}"
        )

    return "\n".join(linhas)
