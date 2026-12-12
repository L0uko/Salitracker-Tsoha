from app import app
from flask_sqlalchemy import SQLAlchemy
from os import getenv

#app.secret_key = getenv("SECRET_KEY")
#A6 security misconfiguration
app.secret_key = "0e98a6187cd6c874e8d870c6863c5e7b"
app.config["SQLALCHEMY_DATABASE_URI"] = getenv("DATABASE_URL")
db = SQLAlchemy(app)

