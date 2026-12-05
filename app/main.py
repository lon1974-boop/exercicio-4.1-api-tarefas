from fastapi import FastAPI, status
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
