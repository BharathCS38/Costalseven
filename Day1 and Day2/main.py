from fastapi import Depends, FastAPI, HTTPException
from models import User
from database import SessionLocal , engine
import database_modals
import auth

app = FastAPI() #------------ 1)FastAPI (localhost:8000) 

app.include_router(auth.router)

@app.get("/")
def hello():
    return "Hello, World!"


database_modals.Base.metadata.create_all(bind=engine)

Users = [                                        #----2)making list of products
    User(id=1, name="Bharath", mail="b@gmail.com"), 
    User(id=2, name="Bhaskar", mail="s@gmail.com"), 
    User(id=3, name="Anvesh", mail="a@gmail.com"),
    User(id=4, name="Phanidhar", mail="p@gmail.com"), 
    User(id=5, name="Gopi", mail="g@gmail.com")
]

#-----------------database connection--------------
def init_db():
    db=SessionLocal()
    count=db.query(database_modals.User).count()
    if count ==0:
        for user in Users:
            db.add(database_modals.User(**user.model_dump()))
    db.commit()
init_db()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/Users")   #----------3)localhost:8000/users (shows all users)
def get_users(db = Depends(get_db)):
    return db.query(database_modals.User).all()

@app.get("/Users/paginated")   #----------3.1)localhost:8000/users/paginated?page=1&limit=4 (shows paginated users)
def paginated_users(page: int = 1, limit: int = 4, db= Depends(get_db)):
    offset = (page - 1) * limit
    return db.query(database_modals.User).offset(offset).limit(limit).all()


@app.get("/Users/{id}")#----------4)localhost:8000/users/1 (shows based on id)
def get_user(id: int, db = Depends(get_db)):
    User = db.query(database_modals.User).filter(database_modals.User.id == id).first()
    if not User:
        raise HTTPException(status_code=404, detail="User not found")
    return User

@app.post("/Users")     #----------5)Add the user to the users list
def create_user(User: User, db = Depends(get_db)):
    db_user = database_modals.User(**User.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

#---------------Update Product Endpoint (Commented Out)---------------

@app.put("/Users/{id}")
def update_user(id: int, User: User, db = Depends(get_db)):
    db_user = db.query(database_modals.User).filter(database_modals.User.id == id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.name = User.name
    db_user.mail = User.mail
    db.commit()
    return db_user


# ----------------Delete Product Endpoint (Commented Out)---------------
@app.delete("/Users/{id}")
def delete_user(id: int, db= Depends(get_db)):
    db_user = db.query(database_modals.User).filter(database_modals.User.id == id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return "User deleted"