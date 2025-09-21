from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# DATABASE_URL = "mysql+pymysql://root:todos@127.0.0.1:3306/todos"
DATABASE_URL = "postgresql+psycopg://postgres:3636@localhost:5432/todos"


engine = create_engine(DATABASE_URL, echo=True)    # 쿼리가 처리 될때 사용되는 sql를 프린트 해주는 옵션
SessionFactory = sessionmaker(autocommit=False, autoflush=False, bind=engine)    # session 인스턴스를 통해 db와 통신함

# Session.함수

# 파이썬 제너레이터(DB에 접근)
def get_db():
    session = SessionFactory()
    try:
        yield session
    finally:
        session.close()    # close해서 삭제