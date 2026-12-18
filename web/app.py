"""Flask web app for the password generator (deployable on Vercel)."""

from flask import Flask, jsonify, render_template, request

from core import MAX_LENGTH, MIN_LENGTH, Options, generate, strength_label

app = Flask(__name__)


def _flag(data: dict, key: str, default: bool) -> bool:
    value = data.get(key, default)
    return value if isinstance(value, bool) else default


@app.get("/")
def index():
    return render_template("index.html", min_length=MIN_LENGTH, max_length=MAX_LENGTH)


@app.post("/api/generate")
def api_generate():
    data = request.get_json(silent=True) or {}
    try:
        opts = Options(
            length=int(data.get("length", 16)),
            upper=_flag(data, "upper", True),
            lower=_flag(data, "lower", True),
            digits=_flag(data, "digits", True),
            symbols=_flag(data, "symbols", True),
            exclude_ambiguous=_flag(data, "exclude_ambiguous", False),
        )
        result = generate(opts)
    except (ValueError, TypeError) as e:
        return jsonify(error=str(e)), 400

    label, score = strength_label(result.entropy_bits)
    resp = jsonify(
        password=result.password,
        strength=label,
        score=score,
        entropy=round(result.entropy_bits),
    )
    resp.headers["Cache-Control"] = "no-store"  # never cache generated passwords
    return resp


if __name__ == "__main__":
    app.run(debug=True)
