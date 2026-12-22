from flask_login import UserMixin
from produtos import db, login_manager
from produtos.extensao import bcrypt


@login_manager.user_loader
def load_user(usuario_id):
    return Usuario.query.get(int(usuario_id))


class Usuario(db.Model, UserMixin):
    __tablename__ = 'usuario'

    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(30), nullable=False)
    senha = db.Column(db.String(30), nullable=False)
    valor = db.Column(db.Integer, nullable=False, default=5000)
    itens = db.relationship('Item', backref='dono', lazy=True)

    @property
    def formatarvalor(self):
        if len(str(self.valor)) >= 4:
            return f'R$ {str(self.valor)[:-3]},{str(self.valor)[-3:]}'
        else:
            return f'R$ {self.valor}'

    @property
    def senhacriptografada(self):
        return self.senha

    @senhacriptografada.setter
    def senhacriptografada(self, senha_texto):
        self.senha = bcrypt.generate_password_hash(senha_texto).decode('utf-8')

    def converte_senha(self, senha_texto_claro):
        return bcrypt.check_password_hash(self.senha, senha_texto_claro)

    def compra_disponivel(self, produto_objt):
        return self.valor >= produto_objt.preco

    def venda_disponivel(self, venda_objt):
        return venda_objt in self.itens


class Item(db.Model):
    __tablename__ = 'Items'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(30), nullable=False)
    preco = db.Column(db.Integer, nullable=False)
    codigodebarra = db.Column(db.String(50), nullable=False)
    descricao = db.Column(db.String(50), nullable=False)
    dono_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=True)

    def venda(self, comprador):
        self.dono_id = None
        comprador.valor += self.preco
        db.session.commit()

