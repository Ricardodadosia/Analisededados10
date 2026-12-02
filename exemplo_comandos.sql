CREATE DATABASE db_aula11_out2026;

use db_aula11_out2026;

system cls 

show tables;

create table tb_produtos(
    id int auto_increment primary key,
    produto varchar(255),
    preco decimal(10,2),
    vendidos int
);


#C:\Users\ricardo.osouza\Documents\ALGORITIMOS\AULA_11\aula11

# ------------------------------------------------------------------------------------
LOAD DATA INFILE 'C:\\Users\\ricardo.osouza\\Documents\\ALGORITIMOS\\AULA_11\\base1.csv'
INTO TABLE tb_produtos       -- nome da tabela que será inserido os dados
FIELDS TERMINATED BY ';'     -- define o caractere, que separa as colunas no CSV
OPTIONALLY ENCLOSED BY '"'   -- define que os textos estão entre aspas, se aparecer um nome com vígula, ele não confunde
LINES TERMINATED BY '\n'     -- define a quebra de linha utilizada no arquivo
IGNORE 1 ROWS                -- ignora a primeira linha do arquivo
(produto, preco, vendidos)  -- colunas da tabela que receberão os dados do CSV
;

select * from tb_produtos;