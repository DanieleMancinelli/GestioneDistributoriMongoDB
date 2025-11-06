from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient

app = Flask(__name__)

# Connessione a MongoDB
client = MongoClient("mongodb+srv://mancinellidaniele_db_user:96nmACfjHlcJ4HFy@cluster0.4ovwsmg.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["Gestione_Distributori"]
col = db["distributori"]


@app.route("/")
def home():
    distributori = list(col.find({}, {"_id": 0}).sort("id", 1))
    return render_template("index.html", distributori=distributori)


@app.route("/api/distributori")
def api_distributori():
    distributori = list(col.find({}, {"_id": 0}).sort("id", 1))
    return jsonify(distributori)


@app.route("/api/distributori/<int:id_distributore>")
def api_distributore(id_distributore):
    d = col.find_one({"id": id_distributore}, {"_id": 0})
    if d:
        return jsonify(d)
    return jsonify({"error": "Distributore non trovato"}), 404


@app.route("/api/distributori/provincia/<provincia>")
def api_provincia(provincia):
    distributori = list(col.find({"provincia": provincia}, {"_id": 0}))
    return jsonify(distributori)


@app.route("/api/distributori/prezzi/<provincia>", methods=["POST"])
def api_cambia_prezzi(provincia):
    dati = request.get_json()
    benzina = dati.get("benzina")
    diesel = dati.get("diesel")

    if benzina is None or diesel is None or benzina < 0 or diesel < 0:
        return jsonify({"error": "I prezzi non possono essere negativi"}), 400

    col.update_many({"provincia": provincia}, {"$set": {
        "prezzo_benzina": benzina,
        "prezzo_diesel": diesel
    }})

    return jsonify({"message": "Prezzi aggiornati"})


if __name__ == "__main__":
    app.run(debug=True)
