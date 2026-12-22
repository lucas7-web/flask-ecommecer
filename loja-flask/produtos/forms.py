from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import Length, EqualTo, Email, DataRequired, ValidationError
from produtos.models import Usuario

class CadastroForm(FlaskForm):
    #APOS CRIAR A CLASS CRIAMOS ESSE VALIDADOR PARA CHECAR SE JA EXISTE OU NAO O USUARIO
    def validate_usuario(self,check_usuario):
          usuario = Usuario.query.filter_by(usuario=check_usuario.data).first()
          if usuario:
                raise ValidationError("USUARIO JA EXISTE")
          
    def validate_email(self, check_email):
          email = Usuario.query.filter_by(email=check_email.data).first()
          if email:
                raise ValidationError("O EMAIL JA EXISTE")
          
    usuario = StringField(label = 'Usuario: ', validators=[Length(min=7, max=30), DataRequired()])
    email = StringField(label='E-mail: ', validators=[Email(), DataRequired()])
    senha1 = PasswordField(label='Senha: ', validators=[Length(min=7), DataRequired()])
    senha2 = PasswordField(label="Confirmação da senha: ", validators=[EqualTo("senha1"), DataRequired()])
    submit = SubmitField(label='Cadastrar: ')

class LoginForm(FlaskForm):
        usuario = StringField(label = 'Usuario: ', validators=[Length(min=7, max=30), DataRequired()])
        senha = PasswordField(label='Senha', validators=[DataRequired()])
        submit = SubmitField(label='LOG IN')
    

class Compraprodutosform(FlaskForm):
      submit = SubmitField(label="Comprar Produto!")

class Venderprodutoform(FlaskForm):
      submit = SubmitField (label="Vender Produto!")