from flask import Flask

app = Flask(__name__)

# routes.pyを読み込む（必ず最後に記述）
from app import routes