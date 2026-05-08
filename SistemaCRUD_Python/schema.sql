-- Script SQL para criar o banco de dados e a tabela usados pelo sistema
-- Execute este script no MySQL antes de rodar o projeto Python

CREATE DATABASE IF NOT EXISTS agenda;

USE agenda;

CREATE TABLE IF NOT EXISTS contatos (
    id           INT          NOT NULL AUTO_INCREMENT,
    nome         VARCHAR(100) NOT NULL,
    idade        INT          NOT NULL,
    datacadastro DATE         NOT NULL,
    PRIMARY KEY (id)
);
