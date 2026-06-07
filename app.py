from flask import Flask, render_template, request, jsonify
from chatbot import get_response
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    response = get_response(user_message)

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chats(user_message, bot_response) VALUES (?, ?)",
        (user_message, response)
    )

    conn.commit()
    conn.close()

    return jsonify({"response": response})


@app.route("/history")
def history():

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chats")
    chats = cursor.fetchall()

    conn.close()

    return render_template("history.html", chats=chats)


if __name__ == "__main__":
    app.run(debug=True)