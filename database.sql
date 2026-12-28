CREATE TABLE administradora(
	id SERIAL PRIMARY KEY,
	razao_social VARCHAR(255) NOT NULL,
	cnpj VARCHAR(14) NOT NULL UNIQUE, 
	email VARCHAR(255), 
	telefone VARCHAR(11),
	data_cadastro DATE NOT NULL DEFAULT NOW()
);


CREATE TABLE condominio(
	id SERIAL PRIMARY KEY,
	nome VARCHAR(255) NOT NULL, 
	cnpj VARCHAR(14) NOT NULL UNIQUE, 
	endereco VARCHAR(255), 
	cidade VARCHAR(150), 
	UF CHAR(2),
	administradora_id INT NOT NULL
);

CREATE TABLE colaborador(
	id SERIAL PRIMARY KEY,
	nome VARCHAR(255) NOT NULL, 
	cpf VARCHAR(11) NOT NULL UNIQUE,
	email VARCHAR(255),
	cargo VARCHAR(255),
	data_admissao DATE NOT NULL,
	administradora_id INT NOT NULL
);


-- Adiciona a FK em condominio
ALTER TABLE condominio
ADD CONSTRAINT fk_condominio_administradora
FOREIGN KEY (administradora_id)
REFERENCES administradora(id)
ON DELETE RESTRICT;

-- Adiciona a FK em colaborador
ALTER TABLE colaborador
ADD CONSTRAINT fk_colaborador_administradora
FOREIGN KEY (administradora_id)
REFERENCES administradora(id)
ON DELETE RESTRICT;
