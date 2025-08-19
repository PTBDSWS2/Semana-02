from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def index():
    return """
	<h1>Avaliação Continua: Aula 030</h1>
	<ul>
		<li><a href="/">Home</a></li>
		<li><a href="/user/Victor Botelho Silva/PT3037584/IFSP - Pirituba">Identificação</a></li>
		<li><a href="/contextorequisicao">Contexto da requisição</a></li>
	</ul>
    """

@app.route("/user/<name>/<promptuary>/<institution>")
def userRoute(name, promptuary, institution):
    return f"""
	<h1>Avaliação Continua: Aula 030</h1>
    <h2>Aluno: {name}</h2>
    <h2>Prontuário: {promptuary}</h2>
    <h2>Intituição: {institution}</h2>
    <p><a href="/">Voltar</a></p>
    """

@app.route("/contextorequisicao")
def contexto():
    user_agent = request.headers.get('User-Agent')
    remote_addr = request.remote_addr
    host = request.host
    return f"""
	<h1>Avaliação Continua: Aula 030</h1>
    <h2>Seu navegador é: {user_agent}</h2>
    <h2>O IP do seu computador remoto é: {remote_addr}</h2>
    <h2>O host da aplicação é: {host}</h2>
    <p><a href="/">Voltar</a></p>
    """
