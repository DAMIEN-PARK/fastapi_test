# 레포지토리 패턴
# 함수를 통해 조회
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List
from database.orm import ToDo

# 전체 투두
def get_todos(session: Session) -> List[ToDo]:     # 타이핑 toto를 리스트에 담아서 리턴한다
    return list(session.scalars(select(ToDo)))

