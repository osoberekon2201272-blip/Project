import os
import re
from flask import Flask, render_template, request, jsonify
from algorithms.needleman_wunsch import needleman_wunsch
from algorithms.smith_waterman import smith_waterman

app = Flask(__name__)

SEQ_PATTERN = re.compile(r"^[A-Z]+$")

def clean_sequence(text):
    return re.sub(r"[^A-Za-z]", "", text).upper()


def validate_sequence(seq):
    return bool(seq) and bool(SEQ_PATTERN.match(seq))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/align", methods=["POST"])
def align():
    seq1 = clean_sequence(request.form.get("seq1", ""))
    seq2 = clean_sequence(request.form.get("seq2", ""))
    method = request.form.get("method", "global")

    if not validate_sequence(seq1) or not validate_sequence(seq2):
        return jsonify({"error": "Enter two non-empty sequences containing only letters."}), 400

    if method == "local":
        result = smith_waterman(seq1, seq2)
    else:
        result = needleman_wunsch(seq1, seq2)

    result["seq1"] = seq1
    result["seq2"] = seq2
    result["method"] = method
    return jsonify(result)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG", "false").lower() == "true",
    )
