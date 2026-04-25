from flask import Flask 
from config import config 
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate 
 
 
app = Flask(__name__) 
app.config.from_object(config) 
db= SQLAlchemy(app) 
migrate=Migrate(app, db) 

from app.model import user
from app.model import paket
from app.model import pemesanan
from app.model import galery
from app.model import bank
from app import routes