from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url="postgresql://postgres:%40Bharath19@localhost/Database"  #----6)Database URL
engine = create_engine(db_url)          #----Engine Creation(Connection to Database)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)#----Session Creation


