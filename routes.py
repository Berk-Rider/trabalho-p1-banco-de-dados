from fastapi import APIRouter
from schemas import Personagem
from database import colecao_personagens
from bson import ObjectId

router = APIRouter()

# CREATE
@router.post("/personagens")
def criar_personagem(personagem: Personagem):
    resultado = colecao_personagens.insert_one(personagem.dict())
    return {"mensagem": "Personagem criado", "id": str(resultado.inserted_id)}

# READ
@router.get("/personagens")
def listar_personagens():
    personagens = []
    for p in colecao_personagens.find():
        p["_id"] = str(p["_id"])
        personagens.append(p)
    return personagens

# READ por ID
@router.get("/personagens/{id}")
def buscar_personagem(id: str):
    personagem = colecao_personagens.find_one({"_id": ObjectId(id)})
    if personagem:
        personagem["_id"] = str(personagem["_id"])
        return personagem
    return {"erro": "Personagem não encontrado"}

# UPDATE
@router.put("/personagens/{id}")
def atualizar_personagem(id: str, personagem: Personagem):
    colecao_personagens.update_one(
        {"_id": ObjectId(id)},
        {"$set": personagem.dict()}
    )
    return {"mensagem": "Atualizado com sucesso"}

# DELETE
@router.delete("/personagens/{id}")
def deletar_personagem(id: str):
    colecao_personagens.delete_one({"_id": ObjectId(id)})
    return {"mensagem": "Removido com sucesso"}