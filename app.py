from flask import Flask, redirect, render_template, request, url_for
from models.database import init_db
from models.objetivo import Objetivo

app = Flask(__name__)

init_db()

@app.route('/')
def home():
    return render_template('home.html', titulo='Home')

@app.route('/desejo', methods=['GET', 'POST'])
def desejo():
   
    if request.method == 'POST':
        titulo_objetivo = request.form['titulo-objetivo']
        tipo_objetivo = request.form['tipo-objetivo']
        objetivo = Objetivo(titulo_objetivo, tipo_objetivo=tipo_objetivo)
        objetivo.salvar_objetivo()
   
    objetivos = Objetivo.obter_objetivos()
    return render_template('desejo.html', titulo='Lista de desejo', objetivos=objetivos)

@app.route('/delete/<int:idObjetivo>')
def delete(idObjetivo):
    objetivo = Objetivo.id(idObjetivo)
    objetivo.excluir_objetivo()
    return redirect(url_for('desejo'))

@app.route('/update/<int:idObjetivo>', methods=['GET', 'POST'])
def update(idObjetivo):
   
    if request.method == 'POST':
        titulo = request.form['titulo-objetivo']
        tipo = request.form['tipo-objetivo']
        objetivo = Objetivo(titulo, idObjetivo, tipo_objetivo=tipo)
        objetivo.atualizar_objetivo()
        return redirect(url_for('desejo'))
   
    objetivos = Objetivo.obter_objetivos()
    objetivo_selecionado = Objetivo.id(idObjetivo)

    return render_template('desejo.html', titulo=f'Editando o objetivo ID: {idObjetivo}', objetivos=objetivos, objetivo_selecionado=objetivo_selecionado)

@app.route('/concluir/<int:idObjetivo>')
def concluir(idObjetivo):
    objetivo = Objetivo.id(idObjetivo)
    objetivo.concluir_objetivo()
    return redirect(url_for('desejo'))
