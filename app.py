import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# 1. Cria a nossa aplicação Flask
app = Flask(__name__)

# --- Configuração do Banco de Dados ---
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 2. Inicializa as extensões
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# --- Modelos do Banco de Dados (Nossas Tabelas) ---

class Cliente(db.Model):
    __tablename__ = 'cliente' # Nome da tabela no banco de dados
    id = db.Column(db.Integer, primary_key=True)
    nome_tutor = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20), nullable=False, unique=True)
    
    # Este é o "link mágico" que nos deixará ver todos os pets de um cliente
    pets = db.relationship('Pet', backref='dono', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Cliente {self.nome_tutor}>'

class Pet(db.Model):
    __tablename__ = 'pet'
    id = db.Column(db.Integer, primary_key=True)
    nome_pet = db.Column(db.String(100), nullable=False)
    raca = db.Column(db.String(50))
    idade = db.Column(db.String(50))
    # etc... (a gente pode adicionar as outras colunas depois)

    # Esta é a coluna que conecta o Pet ao seu Dono (Cliente)
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)

    # Link mágico para ver os agendamentos de um pet
    agendamentos = db.relationship('Agendamento', backref='pet_agendado', lazy=True, cascade="all, delete-orphan")


    def __repr__(self):
        return f'<Pet {self.nome_pet}>'

class Agendamento(db.Model):
    __tablename__ = 'agendamento'
    id = db.Column(db.Integer, primary_key=True)
    data_hora_inicio = db.Column(db.DateTime, nullable=False)
    servicos_solicitados = db.Column(db.String(200))
    status = db.Column(db.String(50), default='AGENDADO')

    # Conecta o agendamento a um Pet específico
    pet_id = db.Column(db.Integer, db.ForeignKey('pet.id'), nullable=False)

    def __repr__(self):
        return f'<Agendamento para o Pet ID {self.pet_id} em {self.data_hora_inicio}>'


# --- Rota Principal (nosso "Olá, Mundo!" antigo) ---
@app.route("/")
def home():
    return "Nosso backend está no ar, agora com banco de dados configurado!"