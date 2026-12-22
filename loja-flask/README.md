# 🛒 Flask E-commerce

![Projeto de Estudo](https://img.shields.io/badge/projeto-de%20estudo-blue)

Uma lojinha virtual de mentirinha feita com Flask: você cria uma conta, ganha um saldo fictício, compra produtos e pode revendê-los.

> ⚠️ **Projeto de Estudo.** Este repositório é um laboratório para testar conceitos e aprender. Não é um produto, não vende nada de verdade e não foi feito para produção.

## 🎯 Objetivo e Aprendizado

A ideia é praticar desenvolvimento web com Python em um projeto pequeno, mas com começo, meio e fim:

- **Rotas e templates:** páginas com Flask e Jinja2, incluindo herança e `include`
- **Banco de dados:** modelos e relacionamentos com SQLAlchemy e SQLite
- **Autenticação:** cadastro, login, logout e rotas protegidas
- **Senhas:** armazenamento com hash usando bcrypt
- **Formulários:** validação com Flask-WTF
- **Regras de negócio:** saldo, compra e venda de itens
- **Interface:** layout com Bootstrap, modais e mensagens de feedback

## 🧰 Tecnologias Utilizadas

| Camada | Ferramentas |
|---|---|
| Back-end | Python, Flask |
| Banco de dados | SQLite, Flask-SQLAlchemy |
| Login e segurança | Flask-Login, Flask-Bcrypt |
| Formulários | Flask-WTF, WTForms |
| Front-end | HTML (Jinja2), CSS, Bootstrap 5, Font Awesome |

## 🤖 Transparência: Uso de IA

Usei ferramentas de Inteligência Artificial como **copiloto** durante o desenvolvimento. Elas ajudaram a:

- melhorar e refatorar trechos do código;
- criar e aprimorar a interface (UI/UX).

A IA entrou como apoio ao aprendizado. Ela também erra, então o código pode ter falhas e escolhas que ainda vou revisar.

## 🚀 Como executar

Você precisa de **Python 3** e **Git**.

**1. Clone o repositório**

```bash
git clone https://github.com/lucas7-web/FLASK-ECOMMERCER.git
cd FLASK-ECOMMERCER
```

**2. Crie e ative um ambiente virtual**

```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Rode a aplicação**

```bash
python run.py
```

Depois, acesse <http://localhost:5000> e crie sua conta. O usuário e a senha precisam ter pelo menos 7 caracteres.

> 💡 Os produtos ficam em `instance/produtos.db`. Se esse arquivo for apagado, o app cria um banco novo, mas **vazio**, sem produtos.

## 📁 Estrutura do projeto

```
.
├── run.py                # ponto de entrada
├── requirements.txt
├── instance/
│   └── produtos.db       # banco SQLite
└── produtos/
    ├── __init__.py       # criação e configuração do app
    ├── extensao.py       # bcrypt e login manager
    ├── models.py         # Usuario e Item
    ├── forms.py          # formulários e validações
    ├── routes.py         # rotas
    ├── static/css/       # estilos
    └── templates/        # páginas e modais
```

## 🌱 Próximos passos

**Problema conhecido**

- [ ] O botão **Vender** envia o campo `compra_produto` em vez de `venda_produto`. Com isso, em vez de vender o item, o app cobra por ele de novo.

**Ideias para praticar**

- [ ] Mover a `SECRET_KEY` para uma variável de ambiente
- [ ] Escrever testes para cadastro, compra e venda (com `pytest`)
- [ ] Criar um script para popular o banco com produtos de exemplo

## 📌 Aviso final

Este código existe **apenas para fins educacionais**. Ele tem limitações conhecidas, como chave secreta escrita no código e modo de depuração ligado com o servidor aberto para a rede local. Rode somente em uma rede de confiança, não publique na internet e não cadastre senhas ou dados reais.
