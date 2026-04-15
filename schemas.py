from pydantic import BaseModel

class Personagem(BaseModel):
    nome: str
    classe: str
    nivel: int
    habilidade_especial: str