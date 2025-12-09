from models import *


def criar_usuario():
    db_session = local_session()
    nome = input('Nome: ')
    email = input('Email: ')
    senha = input('Senha: ')
    novo_usuario = Usuario(nome=nome, email=email, senha=senha)
    db_session.add(novo_usuario)
    db_session.commit()

def adicionar_ator():
    db_session = local_session()
    nome = input('Nome: ')
    historico = input('Historico: ')
    foto = input('Foto: ')
    adicionar_ator = Ator(nome=nome, historico=historico, foto=foto)
    db_session.add(adicionar_ator)
    db_session.commit()

def adicionar_dublador():
    db_session = local_session()
    nome = input('Nome: ')
    historico = input('Historico: ')
    foto = input('Foto: ')
    adicionar_dublador = Dublador(nome=nome, historico=historico, foto=foto)
    db_session.add(adicionar_dublador)
    db_session.commit()

def adicionar_diretor():
    db_session = local_session()
    nome = input('Nome: ')
    biografia = input('Biografia: ')
    historico = input('Historico: ')
    foto = input('Foto: ')
    adicionar_diretor = Diretor( nome=nome, historico=historico, foto=foto)
    db_session.add(adicionar_diretor)
    db_session.commit()

def adicionar_curtida():
    db_session = local_session()
    filme_id = int(input('Filme id: '))
    usuario_id = int(input('Usuário id: '))

def adicionar_filme():
    db_session = local_session()
    titulo = input('Título: ')
    sinopse = input('Sinopse: ')
    ano_lancamento = input('Ano Lançamento: ')
    trailer = input('Trailer: ')
    poster = input('Poster: ')
    idioma = input('Idioma: ')
    duracao = input('Duração: ')
    comentario = input('Comentário: ')
    avaliacao= input('Avaliação: ')
    diretor_id = int(input('Diretor id: '))

def adicionar_genero():
    db_session = local_session()
    nome = input('Nome: ')

def adicionar_Ator_filme_dub():
    db_session = local_session()
    filme_id = int(input('Filme id: '))
    ator_id = int(input('Ator id: '))
    dublador_id = int(input('Dublador id: '))

def adicionar_Filme_genero():
    db_session = local_session()
    filme_id = int(input('Filme id: '))
    genero_id = int(input('Genero: '))

if __name__ == '__main__':
    #criar_usuario()
    adicionar_filme()
