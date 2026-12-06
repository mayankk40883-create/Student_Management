
from flask import Flask
from database import get_db_connection

app = Flask(__name__)

@app.route("/")
def home():
    connection = get_db_connection()

    if connection.is_connected():
        return "Database Connected Successfully!"

if __name__ == "__main__":
    app.run(debug=True)