# Entry point for running the Flask group project.
# This script serves as the entry point for the Flask application and starts the server when executed.
# It imports the Flask app from the src.app module and runs it on host 0.0.0.0 and port 5000.
# The debug mode is set to False for production use.
# To make sure it is working properly we will import the necessary modules and the Flask app before running the server.

# Import and configuring logging for the Flask application.
# This section sets up logging for the application, capturing INFO level and above messages.
import logging
import datetime

# Configure basic logging settings for all python scripts in the application.
# This ensures that all log messages from all python scripts with level INFO and above are captured and sent to logs/main.log
logging.basicConfig(level=logging.INFO, filename="logs/application_logs.log", format="%(asctime)s - %(levelname)s - %(message)s")

# Import the Flask app from the src.app module.
from src.app import app

# Define the main function to start the Flask application.
def main():

    # Logging start of flask
    logging.info("Starting Flask application at %s", datetime.datetime.now())
    app.run(host="0.0.0.0", port=5000, debug=False)


# Entry point check to ensure the main function is called when the script is executed directly.
if __name__ == "__main__":
    main()