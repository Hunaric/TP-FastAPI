import json
from fastapi import FastAPI
app = FastAPI()

def charger_chats():
    # Charger les chats depuis la base de données ou un fichier
    with open("src/chats.json", "r") as f:
        chats = json.load(f)
    return chats    

@app.get("/")
async def root():
    return {"Nombre de chats": len(charger_chats(   ))}  