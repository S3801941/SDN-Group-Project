# In this group project we are creating a simple flask web application for backup management. 
# The application allows users to trigger backup operations and provides feedback on the success or failure of the backup process.
# The application uses Flask as the web framework and a separate backup module to handle the backup logic.
#


from flask import Flask, render_template, request
from src.backup import backup_configuration
import logging

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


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

