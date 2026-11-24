from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "App is running"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080) 


# ==============================================================================
# 📌 LINE-BY-LINE BREAKDOWN: dev_ops_project_1 (app.py)
# ==============================================================================
# • Line 1  : Imports Flask to build the app and jsonify to format JSON responses.
# • Line 3  : Creates the core Flask application instance (`app`).
# • Line 5  : Maps the root URL (`/`) to trigger the function below it.
# • Line 6  : Defines the `home()` view function to handle incoming requests.
# • Line 7  : Returns a JSON confirmation message with an HTTP 200 (OK) status.
# • Line 9  : Ensures the server only runs when this script is executed directly.
# • Line 10 : Starts the app on port 8080, listening on all network interfaces.
# ==============================================================================
