from flask import Flask, render_template, request, redirect
from database import criar_tabelas, listar_transacoes, calcular_saldo, adicionar_transacao, deletar_transacao, quantidade_transacao
from datetime import date

app = Flask(__name__)

criar_tabelas()

@app.route("/")
def pagina_inicial():
    transacoes = listar_transacoes()
    saldo = calcular_saldo()
    total = quantidade_transacao()
    return render_template("index.html", transacoes=transacoes, saldo=f"{saldo:.2f}", total=total)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form["descricao"]
    valor = float(request.form["valor"])
    tipo = request.form["tipo"]
    data_hoje = str(date.today())
    adicionar_transacao(descricao, valor, tipo, None, data_hoje)
    return redirect("/")
 
@app.route("/deletar/<int:id_transacao>", methods=["POST"])
def deletar(id_transacao):
    deletar_transacao(id_transacao)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)