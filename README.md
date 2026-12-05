# Exercício 4.1 · API REST de tarefas

**Aluno** Lucimar Oliveira do Nascimento  
**Disciplina** IDP-TD 2026  
**Framework** FastAPI com Uvicorn

A API oferece uma lista de tarefas em memória. O processo começa com a lista vazia e limpa os dados ao reiniciar. [Tutorial oficial do exercício 4.1](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md)

## Executar

Na raiz do repositório, com Python 3.10 ou mais recente e um ambiente virtual ativo, execute:

```bash
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
```

A API responde em `http://localhost:8000`. A documentação interativa fica em `/docs`.

## Validar

Reinicie a API antes de validar para que a primeira tarefa receba o ID 1. Com o servidor rodando, abra outro terminal na raiz do repositório e execute:

```bash
autograde validar 4.1
```
