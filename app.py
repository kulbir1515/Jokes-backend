from flask import Flask, jsonify
import random

app = Flask(__name__)

# Fashion-related jokes
jokes = [
    "Today fashion moves faster than my phone updates",
    "I dressed for the weather, but fashion said no",
    "Modern fashion tip if it is uncomfortable expensive and confusing it is trending",
    "I do not follow fashion trends they move too fast",
    "Today fashion is just old clothes with confidence"
]

@app.route("/joke")
def joke():
    return jsonify({
        "joke": random.choice(jokes)
    })

if __name__ == "__main__":
    # Enable debug mode so changes auto-reload
    app.run(debug=True)
