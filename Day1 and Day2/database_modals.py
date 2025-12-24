from sqlalchemy.orm import declarative_base    #-----------Base Class for Models-----------
from sqlalchemy import Column, Integer,String

Base=declarative_base()#-----------Base Class for Models(

class User(Base):       #-----------2.2)User Model(Database Model)-----------
    __tablename__= "Users"
    id=Column(Integer,primary_key=True,index=True) 
    name= Column(String)
    mail= Column(String)