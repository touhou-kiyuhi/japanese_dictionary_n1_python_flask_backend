from flask import Flask
from database import init_db
from flask_cors import CORS
from controller.basicCRUDController import wordBasicCRUDBP
from controller.othersCRUDController import wordOthersCRUDBP

app = Flask(__name__, static_url_path="", static_folder="static")
app.url_map.strict_slashes = False
init_db(app)  # 初始化 db 連線，不建立表格

# 只允許特定來源
CORS(
    app, 
    resources = {
        r"/api/data/*": {
            "origins": "http://localhost:3000"
        }
    }, 
    supports_credentials = True, 
    methods = [
        "GET", "POST", "PUT", "DELETE", "OPTIONS"
    ]
)

# 註冊 Blueprint
app.register_blueprint(wordBasicCRUDBP)
app.register_blueprint(wordOthersCRUDBP)

if __name__ == "__main__":
    # debug=True 可即時看到程式變動
    app.run(debug=True, port=8080)
