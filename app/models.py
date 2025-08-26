from sqlalchemy import TIMESTAMP, Column, Integer, String, Boolean, text, ForeignKey
from .database import Base
from sqlalchemy.orm import relationship

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key = True, nullable = False)
    title = Column(String, nullable = False)
    content = Column(String, nullable = False)
    published = Column(Boolean, server_default = 'True', nullable = False)
    created_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text('now()'))
    owner_id = Column(Integer, ForeignKey("users.id", ondelete = "Cascade"), nullable = False)
    ## burda users reference olunan table id ise orda olan mutual columndur
    ## ondelete ise yeni parent silse hemin idli usersi post da silinicek
    ## ama birden bire pre existed tabel-a foreign key elave etsek update elemicek
    ## ona gore evvelikini silib yeniden yaratmaq lazimdir bu tablei
    owner = relationship("User") ## so this means when we return all posts with data
    ## we need to see the details about the other owners as well, this post belongs to this
    ## onwer id but who is this owner based on this owner id, and it just 
    ## configure this all and return us, by just looking this relation and fetch data
    ## and we use the class name here not the table name

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True, nullable = False)
    email = Column(String, nullable = False, unique = True)
    password = Column(String, nullable = False)
    created_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text('now()'))


class Vote(Base):
    __tablename__ = "votes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete = "CASCADE"), primary_key = True)
    post_id = Column(Integer, ForeignKey("posts.id", ondelete = "CASCADE"), primary_key = True)
