from flask import render_template, redirect, url_for, flash, request
from produtos import db
from produtos.models import Item, Usuario
from flask import current_app as app
from produtos.forms import CadastroForm, LoginForm, Compraprodutosform, Venderprodutoform
from flask_login import login_user, logout_user, login_required, current_user

@app.route('/')
def home():
    return render_template("home.html", usuario='usuario')

@app.route('/produtos', methods=['GET', 'POST'])
@login_required
def produtos():
    compraform = Compraprodutosform()
    Venderform = Venderprodutoform()

    if request.method == 'POST':
        # COMPRA
        compra_produto = request.form.get('compra_produto')
        produto_objt = Item.query.filter_by(nome=compra_produto).first()

        if produto_objt:
            if current_user.compra_disponivel(produto_objt):
                produto_objt.dono_id = current_user.id
                current_user.valor -= produto_objt.preco
                db.session.commit()
                flash(f"PARABÉNS! COMPRA APROVADA: {produto_objt.nome}", "success")
            else:
                flash(f"VOCÊ NÃO TEM SALDO PARA COMPRAR {produto_objt.nome}", "danger")
        else:
            flash("Produto não encontrado.", "warning")

        # VENDA
        venda_produto = request.form.get('venda_produto')  
        produto_objt_venda = Item.query.filter_by(nome=venda_produto).first()

        if produto_objt_venda:
            if current_user.venda_disponivel(produto_objt_venda):
                produto_objt_venda.dono_id = None
                current_user.valor += produto_objt_venda.preco
                db.session.commit()
                flash(f"PARABÉNS! VOCÊ VENDEU: {produto_objt_venda.nome}", "success")
            else:
                flash(f"VENDA DO PRODUTO {produto_objt_venda.nome} NEGADA.", "danger")

    # Carrega os produtos sempre, fora do POST
    itens = Item.query.filter_by(dono_id=None).all()
    adquiridos = Item.query.filter_by(dono_id=current_user.id).all()

    return render_template(
        "produtos.html",
        itens=itens,
        compraform=compraform,
        dono_itens=adquiridos,
        adquiridos=adquiridos,
        Venderform=Venderform
    )

#rota para fazer cadastro
@app.route('/cadastro', methods = ['GET','POST'])
def cadastro():
    form = CadastroForm()
    if form.validate_on_submit():
        novo_usuario = Usuario(
            usuario = form.usuario.data,
            email = form.email.data,
            senhacriptografada = form.senha1.data
        )

        db.session.add(novo_usuario)
        db.session.commit()

        return redirect (url_for('produtos'))
    if form.errors != {}:
        for err in form.errors.values():
            flash(f"ERRO AO CADASTRAR O {err}", category='danger')
    return render_template("cadastro.html", form=form)


#rota login
@app.route('/login', methods = ['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        usuario_logado = Usuario.query.filter_by(usuario=form.usuario.data).first()
        if usuario_logado and usuario_logado.converte_senha(senha_texto_claro=form.senha.data):
            login_user(usuario_logado)
            flash(f'SUCESSO! SEU LOGIN É {usuario_logado.usuario}', category='sucess')
            return redirect(url_for('produtos'))
        else:
            flash(f"USUARIO OU SENHA INCORRETOS. TENTE NOVAMENTE", category='danger')

    return render_template('login.html', form=form)


#rota para fazer logout
@app.route('/logout')
def logout():
    logout_user()
    flash(f"VOCÊ FEZ LOGOUT", category='sucess')

    return redirect(url_for("home"))


