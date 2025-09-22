from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Dummy Owl AI response function
def owl_ai_response(user_input):
    return f"Owl AI says: You typed '{user_input}'"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    response = owl_ai_response(user_message)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
