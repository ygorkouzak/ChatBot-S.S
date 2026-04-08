from sessions import get_sessao, save_sessao, reset_sessao, salvar_solicitacao
from bigquery import consultar_ss


def processar_mensagem(numero: str, texto: str) -> str:
    texto = texto.strip()
    sessao = get_sessao(numero)

    # ── ESCAPE GLOBAL: digitar "menu" em qualquer etapa ───────────
    if texto.lower() == "menu" and sessao["etapa"] not in ("inicio", "menu_principal"):
        sessao["etapa"] = "menu_principal"
        save_sessao(numero, sessao)
        return (
            "*Selecione uma das opções:*\n"
            "1 - Solicitação de Serviços\n"
            "2 - Consulta de S.S\n"
            "3 - Alteração, Cancelamento ou Atendimento"
        )

    # ── ETAPA: início ──────────────────────────────────────────────
    if sessao["etapa"] == "inicio":
        sessao["etapa"] = "menu_principal"
        save_sessao(numero, sessao)
        return (
            "Olá! Seja bem-vindo(a). 😊\n\n"
            "*Selecione uma das opções:*\n"
            "1 - Solicitação de Serviços\n"
            "2 - Consulta de S.S\n"
            "3 - Alteração, Cancelamento ou Atendimento"
        )

    # ── ETAPA: menu principal ──────────────────────────────────────
    if sessao["etapa"] == "menu_principal":
        if texto == "1":
            sessao["etapa"] = "ss_placa"
            save_sessao(numero, sessao)
            return "*===== Abertura de S.S =====*\nDigite a *Placa* do veículo:"
        if texto == "2":
            sessao["etapa"] = "consulta_ss"
            save_sessao(numero, sessao)
            return "Digite o *código da S.S* para consulta:"
        if texto == "3":
            reset_sessao(numero)
            return "Para alteração, cancelamento ou atendimento, ligue:\n📞 *0800 xxxxx xxxx*"
        return "Opção inválida. Responda com *1*, *2* ou *3*."

    # ── ETAPA: consulta de S.S ─────────────────────────────────────
    if sessao["etapa"] == "consulta_ss":
        resultado = consultar_ss(texto)
        sessao["etapa"] = "pos_consulta"
        save_sessao(numero, sessao)
        return resultado + "\n\n_Digite *0* para voltar ao menu principal._"

    if sessao["etapa"] == "pos_consulta":
        if texto == "0":
            sessao["etapa"] = "menu_principal"
            save_sessao(numero, sessao)
            return (
                "*Selecione uma das opções:*\n"
                "1 - Solicitação de Serviços\n"
                "2 - Consulta de S.S\n"
                "3 - Alteração, Cancelamento ou Atendimento"
            )
        return "Digite *0* para voltar ao menu principal."

    # ── ABERTURA DE S.S — coleta de dados ─────────────────────────
    if sessao["etapa"] == "ss_placa":
        sessao["dados"]["placa"] = texto.upper()
        sessao["etapa"] = "ss_nome"
        save_sessao(numero, sessao)
        return "Digite seu *nome completo*:"

    if sessao["etapa"] == "ss_nome":
        sessao["dados"]["nome"] = texto.upper()
        sessao["etapa"] = "ss_contato"
        save_sessao(numero, sessao)
        return "Digite seu *contato* (telefone):"

    if sessao["etapa"] == "ss_contato":
        sessao["dados"]["contato"] = texto
        sessao["etapa"] = "ss_tipo_servico"
        save_sessao(numero, sessao)
        return (
            "*Tipo de serviço:*\n"
            "1 - Corretiva\n"
            "2 - Sinistro\n"
            "3 - Preventiva\n"
            "4 - Socorro\n\n"
            "Digite o código:"
        )

    if sessao["etapa"] == "ss_tipo_servico":
        tipos = {"1": "Corretiva", "2": "Sinistro", "3": "Preventiva", "4": "Socorro"}
        if texto not in tipos:
            return "Código inválido. Digite *1*, *2*, *3* ou *4*."
        sessao["dados"]["tipo"] = tipos[texto]
        sessao["etapa"] = "ss_descricao"
        save_sessao(numero, sessao)
        return "Descreva o *serviço necessário*:"

    if sessao["etapa"] == "ss_descricao":
        sessao["dados"]["descricao"] = texto.upper()
        sessao["etapa"] = "ss_endereco"
        save_sessao(numero, sessao)
        return "Informe o *endereço*:"

    if sessao["etapa"] == "ss_endereco":
        sessao["dados"]["endereco"] = texto.upper()
        sessao["etapa"] = "ss_cidade"
        save_sessao(numero, sessao)
        return "Informe a *cidade*:"

    if sessao["etapa"] == "ss_cidade":
        sessao["dados"]["cidade"] = texto.upper()
        d = sessao["dados"]
        salvar_solicitacao(numero, d)
        sessao["etapa"] = "pos_abertura_ss"
        save_sessao(numero, sessao)
        return (
            "✅ *Solicitação de Serviço registrada!*\n\n"
            f"🚗 Placa: {d['placa']}\n"
            f"👤 Nome: {d['nome']}\n"
            f"📞 Contato: {d['contato']}\n"
            f"🔧 Tipo: {d['tipo']}\n"
            f"📝 Descrição: {d['descricao']}\n"
            f"📍 Endereço: {d['endereco']}\n"
            f"🏙️ Cidade: {d['cidade']}\n\n"
            "Em breve entraremos em contato!\n\n"
            "_Digite *0* para voltar ao menu principal._"
        )

    if sessao["etapa"] == "pos_abertura_ss":
        if texto == "0":
            sessao["etapa"] = "menu_principal"
            save_sessao(numero, sessao)
            return (
                "*Selecione uma das opções:*\n"
                "1 - Solicitação de Serviços\n"
                "2 - Consulta de S.S\n"
                "3 - Alteração, Cancelamento ou Atendimento"
            )
        return "Digite *0* para voltar ao menu principal."

    # Fallback
    reset_sessao(numero)
    return (
        "Não entendi. Vamos começar novamente.\n\n"
        "*1* - Solicitação de Serviços\n"
        "*2* - Consulta de S.S\n"
        "*3* - Atendimento"
    )
