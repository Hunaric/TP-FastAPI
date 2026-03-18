from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from sqlmodel import Session, select
from sql_model import create_db_and_tables, Chat, Arme, engine
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# Ajouter le middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== ENDPOINTS CHATS ====================

@app.post("/chats/")
def create_chat(chat: Chat):
    """Créer un nouveau chat"""
    with Session(engine) as session:
        session.add(chat)
        session.commit()
        session.refresh(chat)
        return chat
    
@app.get("/chats/")
def get_chats():
    """Lister tous les chats"""
    with Session(engine) as session:
        cats = session.exec(select(Chat)).all()
        return cats

@app.get("/chats/{chat_id}")
def get_chat(chat_id: int):
    """Récupérer un chat spécifique"""
    with Session(engine) as session:
        chat = session.get(Chat, chat_id)
        if not chat:
            raise HTTPException(status_code=404, detail="Chat non trouvé")
        return chat

@app.delete("/chats/{chat_id}")
def delete_chat(chat_id: int):
    """Supprimer un chat"""
    with Session(engine) as session:
        chat = session.get(Chat, chat_id)
        if not chat:
            raise HTTPException(status_code=404, detail="Chat non trouvé")
        session.delete(chat)
        session.commit()
        return {"message": "Chat supprimé avec succès"}

# ==================== ENDPOINTS ARMES ====================

@app.post("/armes/")
def create_arme(arme: Arme):
    """Créer une nouvelle arme"""
    with Session(engine) as session:
        session.add(arme)
        session.commit()
        session.refresh(arme)
        return arme

@app.get("/armes/")
def get_armes():
    """Lister toutes les armes"""
    with Session(engine) as session:
        armes = session.exec(select(Arme)).all()
        return armes

@app.get("/armes/{arme_id}")
def get_arme(arme_id: int):
    """Récupérer une arme spécifique"""
    with Session(engine) as session:
        arme = session.get(Arme, arme_id)
        if not arme:
            raise HTTPException(status_code=404, detail="Arme non trouvée")
        return arme

@app.put("/armes/{arme_id}")
def update_arme(arme_id: int, arme_update: Arme):
    """Modifier une arme"""
    with Session(engine) as session:
        arme = session.get(Arme, arme_id)
        if not arme:
            raise HTTPException(status_code=404, detail="Arme non trouvée")
        arme.name = arme_update.name
        arme.type = arme_update.type
        arme.power = arme_update.power
        session.add(arme)
        session.commit()
        session.refresh(arme)
        return arme

@app.delete("/armes/{arme_id}")
def delete_arme(arme_id: int):
    """Supprimer une arme"""
    with Session(engine) as session:
        arme = session.get(Arme, arme_id)
        if not arme:
            raise HTTPException(status_code=404, detail="Arme non trouvée")
        session.delete(arme)
        session.commit()
        return {"message": "Arme supprimée avec succès"}