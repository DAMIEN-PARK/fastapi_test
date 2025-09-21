from sqlalchemy.orm import declarative_base
from sqlalchemy import Boolean, Column, Integer, String

# db를 클래스로 모델링 해줌
Base = declarative_base()

class ToDo(Base):
    __tablename__ = "todo"

    id = Column(Integer, primary_key=True, index=True)
    contents = Column(String(256), nullable=False)
    is_done = Column(Boolean, nullable=False)

    # repr이라는 매직 메소드
    def __repr__(self):
        return f"ToDo(id={self.id}, contents= {self.contents}, is_done={self.is_done}"