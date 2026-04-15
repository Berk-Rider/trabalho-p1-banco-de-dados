from pymongo import MongoClient
import os

URL_BANCO = os.getenv("URL_BANCO", "mongodb://mongo:27017")

cliente = MongoClient(URL_BANCO)

banco = cliente["jogos_db"]
colecao_personagens = banco["personagens"]