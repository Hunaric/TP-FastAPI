from sqlmodel import Field, SQLModel, create_engine, Session, select

class Chat(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    race: str
    age: int | None = None

class Arme(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    type: str  # épée, arc, magie, etc.
    power: int  # puissance de l'arme

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, echo=True)
#echo = true : It will make the engine print all the SQL statements it executes, which can help you understand what’s happening.
def create_db_and_tables():
    SQLModel.metadata.create_all(engine) #create database and tables

def create_cats():
    chat1 = Chat(name="Kovou", race="x", age=9)
    chat2 = Chat(name="Cacato", race="europeen", age=10)
    with Session(engine) as session:
        session.add(chat1)
        session.add(chat2)
        session.commit()

def create_dangerous_cats():
    chat1 = Chat(name="Scar", race="mechant", age=8)
    chat2 = Chat(name="Simba", race="egyptian", age=12)
    with Session(engine) as session:
        session.add(chat1)
        session.add(chat2)
        session.commit()


if __name__ == "__main__":
    # create_db_and_tables()
    # create_cats() #ajoute systematiquement les donnÃ©es (pas de check de doublons dans le code)
    create_dangerous_cats()