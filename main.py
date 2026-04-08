from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from fluxo import processar_mensagem

app = Flask(__name__)


@app.route("/webhook", methods=["POST"])
def webhook():
    print(">>> webhook recebido")
    numero = request.form.get("From", "")   # ex: "whatsapp:+5511999999999"
    texto = request.form.get("Body", "").strip()
    print(f">>> numero={numero} texto={texto}")

    try:
        resposta = processar_mensagem(numero, texto)
    except Exception as e:
        print(f"ERRO: {e}")
        resposta = "Erro interno. Tente novamente."

    resp = MessagingResponse()
    if resposta:
        resp.message(resposta)
    return str(resp), 200, {"Content-Type": "text/xml"}


if __name__ == "__main__":
    print("Bot rodando em http://localhost:5001/webhook")
    app.run(debug=True, host="0.0.0.0", port=5001)
