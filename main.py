import mysql.connector as mc
import os
from flask import Flask




DB = mc.connect(
    host = 'localhost',
    user = 'karam',
    password = 'karam2005',
)


cursor = DB.cursor()

def setup_database():


    with open('./sql/setup.sql') as f:
        text = f.read(-1)
        # print(text)
        cursor.execute(text)

# setup_database()

app = Flask('__name__')

@app.route('/')
def index():
    return 'hello'

