from db import get_db_connection
from flask import Flask

app = Flask(__name__)

def landing_page_greeting():
    return "Hello, welcome to my app"

@app.route("/")
def home():
    return landing_page_greeting()

@app.route("/coins")
def coins():
     return "hello"

@app.route("/db-health")
def db_health():
    try:
        conn = get_db_connection()
        conn.close()
        return {"status": "ok"}, 200
    except Exception:
        return {"status": "error"}, 500
    
if __name__ == "__main__":
        app.run(debug=True)