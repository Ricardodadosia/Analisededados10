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