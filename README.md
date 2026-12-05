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

## Rotas

| Método | Rota | Corpo de entrada | Resposta |
| --- | --- | --- | --- |
| GET | `/health` | — | 200 e `{"status":"ok"}` |
| POST | `/tarefas` | `{"titulo":"estudar APIs"}` | 201 e a nova tarefa com `concluida: false` |
| GET | `/tarefas` | — | 200 e a lista de tarefas |
| GET | `/tarefas/{id}` | — | 200 e a tarefa, ou 404 |
| PUT | `/tarefas/{id}` | `{"titulo":"estudar APIs REST","concluida":true}` | 200 e a tarefa atualizada, ou 404 |

O FastAPI valida o corpo JSON e gera a documentação das rotas. Um dicionário indexado por ID permite buscar e atualizar diretamente cada tarefa. O POST gera IDs sequenciais a partir de 1. O PUT preserva o ID e substitui o título e o estado de conclusão. As operações devem ser executadas com um único processo do Uvicorn para compartilhar a mesma lista em memória.
