from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, StrictBool

app = FastAPI(title="API de tarefas")


class TarefaEntrada(BaseModel):
    titulo: str


class TarefaAtualizacao(TarefaEntrada):
    concluida: StrictBool


class Tarefa(TarefaAtualizacao):
    id: int


_tarefas: dict[int, Tarefa] = {}


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tarefas", status_code=status.HTTP_201_CREATED)
async def criar_tarefa(entrada: TarefaEntrada) -> Tarefa:
    tarefa = Tarefa(id=len(_tarefas) + 1, titulo=entrada.titulo, concluida=False)
    _tarefas[tarefa.id] = tarefa
    return tarefa


@app.get("/tarefas")
async def listar_tarefas() -> list[Tarefa]:
    return list(_tarefas.values())


@app.get("/tarefas/{id}")
async def buscar_tarefa(id: int) -> Tarefa:
    tarefa = _tarefas.get(id)
    if tarefa is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    return tarefa


@app.put("/tarefas/{id}")
async def atualizar_tarefa(id: int, entrada: TarefaAtualizacao) -> Tarefa:
    if id not in _tarefas:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    tarefa = Tarefa(id=id, titulo=entrada.titulo, concluida=entrada.concluida)
    _tarefas[id] = tarefa
    return tarefa
