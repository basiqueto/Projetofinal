from random import random, choice
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, session, flash
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from sqlalchemy.testing.pickleable import User

from models import *

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'

login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    db_session = local_session()
    user=select(Usuario).where(Usuario.id == int(user_id))
    return db_session.execute(user).scalar_one_or_none()


@app.route('/')
@login_required
def base():
    return redirect(url_for('catalogo'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('senha')
        print('dsd',email, password)
        try:
            db_session = local_session()
            user = select(Usuario).where(Usuario.email == email)
            user = db_session.execute(user).scalar_one_or_none()
            print('gvg',user)
            if user and user.check_password(password):
                login_user(user, remember=True)
                flash('Login realizado com sucesso!')
                return redirect(url_for('catalogo'))
        except Exception as e:
            print(f'Erro de login:{str(e)}')
            flash('Erro de login')
            return redirect(url_for('login'))
    return render_template('login.html')
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logout realizado com sucesso!')
    return redirect(url_for('login'))


@app.route('/catalogo')
@login_required
def catalogo():
    db_session = local_session()
    try:
        sql_filme = select(Filme)
        result = db_session.execute(sql_filme).scalars()
        print()
        return render_template('catalogo.html', filmes=result)

    except SQLAlchemyError as e:
        return render_template('error.html', error=e)
    except Exception as e:
        print(e)
    finally:
        db_session.close()


@app.route('/usuarios', methods=['GET', 'POST'])
def criar_usuarios():
    db_session = local_session()
    if request.method == 'POST':
        nome_ = request.form.get('nome')
        email_ = request.form.get('email')
        senha_ = request.form.get('senha')
        try:
            if not nome_ or not email_ or not senha_:
                flash('Preencha todos os campos!')
                return render_template('criar_usuarios.html')
            novo_usuario = Usuario(nome=nome_, email=email_)
            novo_usuario.set_password(senha_)
            db_session.add(novo_usuario)
            db_session.commit()
            flash('Usuario criado com sucesso!')
            return render_template('login.html')
        except SQLAlchemyError as e:
            return render_template('error.html', error=e)
        except Exception as e:
            print(e)
            flash('Erro de login')
            return render_template('criar_usuarios.html')
    return render_template('criar_usuarios.html')


@app.route('/atores', methods=['GET', 'POST'])
@login_required
def atores():
    db_session = local_session()
    if request.method == 'POST':
        try:
            if not request.form['nome']:
                flash('Digite o nome do ator', "error")
            if not request.form['historico']:
                flash('Digite o histórico do ator', "error")

            dados_ator = Ator(nome=request.form['nome'], historico=request.form['historico'])

            db_session.add(dados_ator)
            db_session.commit()
            flash('Adicionado com sucesso!', "success")
            return redirect(url_for('atores'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    db_session = local_session()
    atores_sql = select(Ator)
    atores = db_session.execute(atores_sql).scalars().all()
    print(atores)
    return render_template('atores.html', atores=atores)


@app.route('/dubladores', methods=['GET', 'POST'])
@login_required
def dubladores():
    db_session = local_session()
    if request.method == 'POST':
        try:
            if not request.form['nome']:
                flash('Digite o nome do dublador', "error")
            if not request.form['historico']:
                flash('Digite o histórico do dublador', "error")

            dados_dublador = Dublador(nome=request.form['nome'], historico=request.form['historico'])

            db_session.add(dados_dublador)
            db_session.commit()
            flash('Adicionado com sucesso!', "success")
            return redirect(url_for('dubladores'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    db_session = local_session()
    dubladores_sql = select(Dublador)
    dubladores = db_session.execute(dubladores_sql).scalars().all()
    return render_template('dubladores.html', dubladores=dubladores)


@app.route('/diretores', methods=['GET', 'POST'])
@login_required
def diretores():
    db_session = local_session()
    if request.method == 'POST':
        try:
            if not request.form['nome']:
                flash('Digite o nome do diretor', "error")
            if not request.form['biografia']:
                flash('Digite a biografia do diretor', "error")
            if not request.form['historico']:
                flash('Digite o historico do diretor', "error")

            dados_diretor = Diretor(nome=request.form['nome'], biografia=request.form['biografia'],
                                    historico=request.form['historico'])

            db_session.add(dados_diretor)
            db_session.commit()
            flash('Adicionado com sucesso!', "success")
            return redirect(url_for('diretores'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    db_session = local_session()
    diretores_sql = select(Diretor)
    diretores = db_session.execute(diretores_sql).scalars().all()
    return render_template('diretores.html', diretores=diretores)


@app.route('/curtidas')
@app.route('/generos', methods=['GET', 'POST'])
@login_required
def generos():
    db_session = local_session()
    if request.method == 'POST':
        try:
            if not request.form['genero']:
                flash('Digite o nome do genero', "error")

            dados_genero = Genero(nome=request.form['genero'])

            db_session.add(dados_genero)
            db_session.commit()
            flash('Adicionado com sucesso!', "success")
            return redirect(url_for('generos'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    generos_sql = select(Genero)
    generos = db_session.execute(generos_sql).scalars().all()
    return render_template('generos.html', generos=generos)


@app.route('/exibir_generos')
@login_required
def exibir_generos():
    db_session = local_session()
    generos_lista = select(Genero)
    exibir_generos = db_session.execute(generos_lista).scalars().all()
    return render_template('exibir_generos.html', generos=exibir_generos)


@app.route('/filmes', methods=['GET', 'POST'])
@login_required
def filmes():
    db_session = local_session()
    if request.method == 'POST':
        if not request.form['titulo']:
            flash('Digite o titulo do filme', "error")
        if not request.form['sinopse']:
            flash('Digite o sinopse do filme', "error")
        if not request.form['ano_lancamento']:
            flash('Digite o ano do lançamento', "error")
        if not request.form['duracao']:
            flash('Digite o duracao do filme', "error")
        if not request.form['trailer']:
            flash('Digite o link do trailer do filme', "error")
        if not request.form['poster']:
            flash('Digite o link do poster do filme', "error")
        if not request.form['idioma']:
            flash('Digite o idioma do filme', "error")
        if not request.form['diretor']:
            flash('Digite o nome do diretor', "error")

        dados_filme = Filme(
            titulo=request.form['titulo'],
            sinopse=request.form['sinopse'],
            ano_lancamento=datetime.strptime(request.form['ano_lancamento'], '%Y-%m-%d'),
            trailer=request.form['trailer'],
            poster=request.form['poster'],
            idioma=request.form['idioma'],
            duracao=int(request.form['duracao']),
            id_fk_diretor=int(request.form['diretor'])
        )
        try:
            db_session.add(dados_filme)
            db_session.commit()
            flash('Adicionado com sucesso!', "success")
            return redirect(url_for('filmes'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    filmes_sql = select(Filme)
    filmes = db_session.execute(filmes_sql).scalars().all()

    diretores_sql = select(Diretor)
    diretores = db_session.execute(diretores_sql).scalars().all()

    generos_sql = select(Genero)
    generos = db_session.execute(generos_sql).scalars().all()

    return render_template('filmes.html', filmes=filmes, diretores=diretores, generos=generos)


@app.route('/filme_ator', methods=['GET'])
def filme_ator():
    db_session = local_session()
    try:
        sql_modelo = select(Filme)
        resultado = db_session.execute(sql_modelo).scalars().all()

        sql_modelo2 = (select(Ator_filme, Filme, Ator)
                       .join(Filme, Ator_filme.id_fk_filme == Filme.id)
                       .join(Ator, Ator_filme.id_fk_ator == Ator.id)
                       .where(Ator_filme.id_fk_filme == 1))
        resultado_a_f = db_session.execute(sql_modelo2).all()
        print('hjj', resultado_a_f)

        return render_template('modelo.html', var_resultado=resultado, var_resultado_a=resultado_a_f)
    except SQLAlchemyError as e:
        print(f'Erro ao adicionar: {e}')
        flash('Erro no banco ao listar', "error")
        return redirect(url_for('catalogo'))
    except Exception as e:
        print(f'Erro ao adicionar: {e}')
        flash('Erro no banco ao listar', "error")
        return redirect(url_for('catalogo'))
    finally:
        db_session.close()


@app.route('/top_10', methods=['GET'])
def top_10():
    db_session = local_session()
    try:
        sql_modelo = (select(Filme.id, Filme.titulo, Filme.poster, func.count(Curtida.id).label('curtidas'))
        .select_from(Curtida)
        .join(Filme, Curtida.id_fk_filme == Filme.id)
        .group_by(Curtida.id_fk_filme, Filme.titulo)
                      .order_by(func.count(Curtida.id).desc()).limit(10))
        filmes10 = db_session.execute(sql_modelo).all()
        print(filmes10)

        return render_template('top_10.html', filmes=filmes10)
    except SQLAlchemyError as e:
        print(f'Erro ao exibir: {e}')
        flash('Erro no banco ao listar', "error")
        return redirect(url_for('top_10'))
    finally:
        db_session.close()


@app.route('/detalhes_filmes/<id>', methods=['GET'])
def detalhes_filmes(id):
    db_session = local_session()
    id = int(id)
    dados_filmes = select(Filme).where(Filme.id == id)
    resultado = db_session.execute(dados_filmes).scalar_one_or_none()
    return render_template('detalhes_filmes.html', filme=resultado)


@app.route('/curtir/<id>', methods=['GET'])
def curtir(id):
    db_session = local_session()

    db_session = local_session()
    usuarios_sql = select(Usuario.id)
    usuarios = db_session.execute(usuarios_sql).scalars().all()
    usuarios_sorteio = choice(usuarios)



    curtida_dados = Curtida(id_fk_usuario=1, id_fk_filme=id)
    try:
        db_session.add(curtida_dados)
        db_session.commit()
        return redirect(url_for('detalhes_filmes', id = id))
    except SQLAlchemyError as e:
        print(f'Erro ao adicionar: {e}')
        db_session.rollback()
        return redirect(url_for('detalhes_filmes', id=id))
    except Exception as e:
        print(f'Erro ao adicionar: {e}')
        db_session.rollback()
        return redirect(url_for('detalhes_filmes', id=id))
    finally:
        db_session.close()



if __name__ == '__main__':
    app.run(debug=True, port=5003)
