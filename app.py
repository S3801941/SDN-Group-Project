from flask import Flask, render_template, request
from backup import backup_configuration

app = Flask(__name__)



# Main website route
@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    status = None

    if request.method == "POST":
        try:
            message = backup_configuration()
            status = "success"

        except Exception:
            message = "Backup failed. Check the connection."
            status = "error"

    return render_template(
        "index.html",
        message=message,
        status=status
    )


# Start the Flask application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

