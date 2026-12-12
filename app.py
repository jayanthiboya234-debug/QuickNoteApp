from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def create_table():
    con = sqlite3.connect("notes.db")
    con.execute("""CREATE TABLE IF NOT EXISTS notes
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    con.commit()
    con.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET", "POST"])
def notes():
    con = sqlite3.connect("notes.db")

    if request.method == "POST":
        text = request.json.get("text", "").strip()
        if not text:
            con.close()
            return jsonify({"error": "Empty note"}), 400

        con.execute("INSERT INTO notes (text) VALUES (?)", (text,))
        con.commit()
        con.close()
        return jsonify({"message": "Saved"})

    data = con.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    con.close()
    return jsonify([{"id": n[0], "text": n[1],
                     "created_at": n[2]} for n in data])

if __name__ == "__main__":
    create_table()
    app.run(debug=True)