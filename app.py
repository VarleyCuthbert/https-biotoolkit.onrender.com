from flask import Flask, render_template, request, jsonify
from translator import dna_to_protein

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/translate", methods=["POST"])
def translate():

    dna = request.json["dna"]

    protein = dna_to_protein(dna)

    return jsonify({

        "protein": protein

    })
if __name__ == "__main__":
    app.run(debug=True, port=5001)