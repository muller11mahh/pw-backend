from flask import Flask, request

app = Flask(_name_)


@app.route("/")
def inicio():
    return"""
    <h1>Pagina inicial</h1>
    <p> Teste acessar uma rota inexplicavel, como <a href="/nao-existe">/nao-existe</a></p>
"""

@app.route("/erro-teste")
def erro_teste():
    resultado = 10 / 0
    return str(resultado)

@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    caminho_tentado = request.path
    return f"""
    <div style="font-family: Arial, sans-serif; text-aling: center; margin-top: 60px;">
    <h1 style="font-size: 72px; color: #d9534f; margin-bottom: 10px;">404</h1>
    <h2>Ops! Pagina não encontrada</h2>
    <p>O endereço <strong><code>{caminho_tentado}</code></strong>não existe nesse servidor.</p>
    <p style="color: #666; font-size: 14px">Detalhe técnico:{erro}</p>
    <br>
    <a href"/" style="padding: 10px 20px; background-color:#0275d8; color: white; text-decoration: none; border-radius: 5px;">
        Voltar do inicio 
    </a>
    </div>
""", 404

@app.errorhandler(500)
def erro_interno(erro):
    return f"""
        <div style="font-family: Arial, sans-serif; text-aling: center; margin-top: 60px;">
        <h1 style="font-size: 72px; color: #f0ad4e; margin-bottom: 10px;">500</h1>
        <h2>Erro interno no servidor</h2>
        <p>
            Ocorreu uma falha ao processar a solicitação.
            Tente novamente mais tarde.
        </p>
        <br>
        <a href="/" style="padding: 10px 20px; background-color: #5bc0de; color; white; text-decoration: none; border-radius: 5px;">
            Voltar para o inicio
            </a>
"""
if _name_ == "_main_":
    app.run(debug=True)