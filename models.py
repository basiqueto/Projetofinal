from flask_login import UserMixin
from sqlalchemy import create_engine, Column, DateTime, func, ForeignKey, Integer, String, Text
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
from werkzeug.security import generate_password_hash, check_password_hash

engine = create_engine('mysql+pymysql://root:senaisp@10.135.232.23:3306/cinestar')

local_session = sessionmaker(bind=engine)
Base = declarative_base()


class Usuario(Base, UserMixin):
    __tablename__ = 'usuario'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    senha = Column(String(255), nullable=False)

    def set_password(self, password):
        self.senha = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.senha, password)


class Ator(Base):
    __tablename__ = 'ator'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    historico = Column(Text(), nullable=False)

class Dublador(Base):
    __tablename__ = 'dublador'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    historico = Column(Text(), nullable=False)

class Diretor(Base):
    __tablename__ = 'diretor'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    biografia = Column(Text(), nullable=False)
    historico = Column(Text(), nullable=False)

class Curtida(Base):
    __tablename__ = 'curtida'
    id = Column(Integer, primary_key=True)
    id_fk_filme = Column(Integer, ForeignKey('filme.id'))
    id_fk_usuario = Column(Integer, ForeignKey('usuario.id'))
    quando_curtiu = Column(DateTime, nullable=False, server_default=func.now())

class Filme(Base):
    __tablename__ = 'filme'
    id = Column(Integer, primary_key=True)
    titulo = Column(String(100), nullable=False)
    sinopse = Column(Text(), nullable=False)
    ano_lancamento = Column(DateTime, nullable=False, server_default=func.now())
    trailer = Column(String(200), nullable=False)
    poster = Column(String(200), nullable=False)
    idioma = Column(String(10), nullable=False)
    duracao: int = Column(Integer, nullable=False)
    comentario = Column(String(200), nullable=False)
    avaliacao = Column(String(5), nullable=False)
    id_fk_diretor = Column(Integer, ForeignKey('diretor.id'))

class Genero(Base):
    __tablename__ = 'genero'
    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)

class Ator_filme(Base):
    __tablename__ = 'ator_filme'
    id = Column(Integer, primary_key=True)
    id_fk_filme = Column(Integer, ForeignKey('filme.id'))
    id_fk_ator = Column(Integer, ForeignKey('ator.id'))

class Ator_dub(Base):
    __tablename__ = 'ator_dub'
    id = Column(Integer, primary_key=True)
    ator_id = Column(Integer, ForeignKey('ator.id'))
    dublador_id = Column(Integer, ForeignKey('dublador.id'))

class Diretor_filme(Base):
    __tablename__ = 'diretor_filme'
    id = Column(Integer, primary_key=True)
    diretor_id = Column(Integer, ForeignKey('diretor.id'))
    filme_id = Column(Integer, ForeignKey('filme.id'))

class Filme_genero(Base):
    __tablename__ = 'filme_genero'
    id = Column(Integer, primary_key=True)
    filme_id = Column(Integer, ForeignKey('filme.id'))
    genero_id = Column(Integer, ForeignKey('genero.id'))






