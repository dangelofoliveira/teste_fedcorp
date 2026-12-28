# Fedcorp API — Gestão Condominial

API REST desenvolvida em Python para gerenciamento de administradoras, condomínios e colaboradores.

O projeto foi desenvolvido como parte de um desafio técnico, contemplando modelagem relacional em PostgreSQL, operações CRUD, relacionamento entre entidades e documentação dos endpoints.

## Tecnologias utilizadas

- **Python** — linguagem de programação.
- **FastAPI** — framework para desenvolvimento da API REST.
- **SQLAlchemy** — ORM para mapeamento e interação com o banco de dados.
- **Pydantic** — validação e serialização dos dados.
- **PostgreSQL** — sistema gerenciador de banco de dados.
- **Postman** — testes e documentação das requisições HTTP.

## Funcionalidades

A API permite realizar operações de cadastro, consulta, atualização e exclusão das seguintes entidades:

### Administradoras
- Listar administradoras.
- Consultar administradora por ID.
- Consultar administradora com seus condomínios e colaboradores vinculados.
- Cadastrar administradora.
- Atualizar razão social, e-mail e telefone.
- Excluir administradora, desde que não possua condomínios ou colaboradores vinculados.

### Condomínios
- Listar condomínios.
- Consultar condomínio por ID.
- Cadastrar condomínio vinculado a uma administradora.
- Atualizar informações cadastrais.
- Excluir condomínio.

### Colaboradores
- Listar colaboradores.
- Consultar colaborador por ID.
- Cadastrar colaborador vinculado a uma administradora.
- Atualizar informações cadastrais.
- Excluir colaborador.

## Modelagem do banco de dados

O banco de dados utiliza três entidades principais:

- **Administradora:** armazena os dados cadastrais das administradoras.
- **Condomínio:** armazena os dados dos condomínios e mantém uma chave estrangeira para a administradora responsável.
- **Colaborador:** armazena os dados dos colaboradores e mantém uma chave estrangeira para a administradora à qual estão vinculados.

Os relacionamentos são do tipo 1:N:

- Uma administradora pode possuir vários condomínios.
- Uma administradora pode possuir vários colaboradores.

A exclusão de uma administradora que possua registros dependentes é restringida pela integridade referencial do banco de dados (`ON DELETE RESTRICT`).

O script de criação da estrutura do banco está disponível em `database.sql`.

## Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3.10 ou superior.
- PostgreSQL.
- Git.

## Configuração do banco de dados

1. Crie um banco de dados PostgreSQL com o nome `teste_fedcorp`.
2. Execute o script `database.sql` no banco criado para gerar as tabelas, relacionamentos e constraints.

O script pode ser executado pelo pgAdmin ou por outra ferramenta de administração PostgreSQL.

## Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/SEU_USUARIO/fedcorp.git
```

Acesse a pasta do projeto:

```bash
cd fedcorp
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

### Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure a variável `DATABASE_URL` com os dados da sua conexão PostgreSQL:

```env
DATABASE_URL=postgresql+psycopg://postgres:SUA_SENHA@localhost:5432/teste_fedcorp
```

Substitua `SUA_SENHA` pela senha configurada para o usuário do PostgreSQL.

## Executando a aplicação

Com o ambiente virtual ativado e as configurações concluídas, execute:

```bash
uvicorn app.main:app --reload
```

Por padrão, a aplicação estará disponível em:

```text
http://127.0.0.1:8000
```

## Documentação da API

O FastAPI disponibiliza documentação interativa dos endpoints por meio do Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Também é possível acessar a documentação alternativa:

```text
http://127.0.0.1:8000/redoc
```

## Testes com Postman

O projeto disponibiliza uma Collection exportada do Postman contendo as requisições utilizadas para testar os endpoints da API.

Arquivo:

```text
postman/fedcorp-api.postman_collection.json
```

Para utilizar:

1. Abra o Postman.
2. Selecione a opção **Import**.
3. Escolha o arquivo JSON da Collection.
4. Execute as requisições utilizando a API em execução local.

---

**Projeto desenvolvido para avaliação técnica — Fedcorp.**
