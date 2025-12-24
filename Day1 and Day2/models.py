from pydantic import BaseModel #-----------Data validation library-----------

class User(BaseModel):   #-----------2.1)User Model(Data validation)-----------
    id: int
    name: str
    mail: str