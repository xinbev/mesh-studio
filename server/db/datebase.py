from config import base
from sqlalchemy import Column, ForeignKey, String, DateTime, Integer, Boolean
from sqlalchemy.orm import relationship

from tortoise.models import Model
from tortoise import fields

class User(base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, autoincrement=True)
    account = Column(String, unique=True)
    password = Column(String)
    name = Column(String)
    disabled = Column(Integer)

class Request(base):
    __tablename__ = "request"
    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_id = Column(Integer)
    img_path = Column(String)

class Model(base):
    __tablename__ = "model"
    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_id = Column(Integer)
    model_path = Column(String)

class Property(base):
    __tablename__ = "property"
    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_id = Column(Integer)
    url = Column(String)

# class User(Model):
#     __name__ = "user"
#     id = fields.IntField(pk=True)
#     account = fields.CharField(max_length=20)
#     password = fields.CharField(max_length=100)
#     name = fields.CharField(max_length=20)
#     disabled = fields.BooleanField()
#
#     requests = fields.ForeignKeyField("db.request", related_name="user")
#
# class Request(Model):
#     __name__ = "request"
#     id = fields.IntField(pk=True)
#     date = fields.DateField()
#
#     owner_id = fields.ForeignKeyField("db.user", related_name="requests")

