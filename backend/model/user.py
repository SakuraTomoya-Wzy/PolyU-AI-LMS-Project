from database import Base
from sqlalchemy import Column,Text

class User(Base):
    __tablename__ = "user"

    # 主键
    user_id = Column(Text, primary_key=True)

    # 用户信息
    user_name = Column(Text, unique=True, nullable=False)

    user_email = Column(Text, nullable=False)

    user_pwd = Column(Text, nullable=False)

    role = Column(Text, nullable=False)

    student_id = Column(Text, nullable=True)

    phone = Column(Text, nullable=True)

    bio = Column(Text, nullable=True)

    major = Column(Text, nullable=True)

    grade = Column(Text, nullable=True)

    def __repr__(self):
        return f"<User(user_id={self.user_id}, user_name={self.user_name}, user_email={self.user_email}, role={self.role})>"