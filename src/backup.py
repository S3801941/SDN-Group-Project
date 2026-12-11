# This script will preform the backup operation on the network device when called on by the app.py.
# In this script we will have a class that containes the definition and logic for performing network device backups.
# The first de
#
#
#
#
#
#
#
#
#
#
#
#
#

import os
import logging
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from netmiko import ConnectHandler

logging.basicConfig(
    filename="logs/backup.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
# Load environment variables
load_dotenv()

# This section defines the base directory, backup directory, and log directory for storing backup files and logs.
# If these directories do not exist, they will be created.
# However, if they already exist, then instead we will have it output a line statingthat the directories already exist.
BASE_DIR = Path(__file__).resolve().parent
BACKUP_DIR = BASE_DIR / "backups"
LOG_DIR = BASE_DIR / "logs"

if not BACKUP_DIR.exists():
    print(f"Backup directory does not exist, creating it...")
    BACKUP_DIR.mkdir()
    print(f"Created backup directory: {BACKUP_DIR}")
else:
    print(f"Backup directory already exists: {BACKUP_DIR}")

if not LOG_DIR.exists():
    print(f"Log directory does not exist, creating it...")
    LOG_DIR.mkdir()
    print(f"Created log directory: {LOG_DIR}")
else:
    print(f"Log directory already exists: {LOG_DIR}")

# In this section we are configuring logging to record backup operations and errors.
# The log file will be saved to the logs directory as "backup.log".



class NetworkBackup:
    """Connect to a network device and save its configuration."""

    def __init__(self):
        self.device = {
            "device_type": os.getenv("DEVICE_TYPE", "cisco_ios"),
            "host": os.getenv("DEVICE_HOST"),
            "username": os.getenv("DEVICE_USERNAME"),
            "password": os.getenv("DEVICE_PASSWORD"),
            "port": int(os.getenv("DEVICE_PORT", "22")),
            "conn_timeout": 15,
            "auth_timeout": 15
        }

    def run_backup(self):
        """Retrieve and save the running configuration."""


        try:
            # Validate required credentials
            for key in ["host", "username", "password"]:
                value = self.device.get(key)
                if not value or value.startswith("your_"):
                    raise ValueError("Device credentials are not configured.")

            logging.info("BACKUP_STARTED")

            # Connect to the network device
            with ConnectHandler(**self.device) as connection:
                logging.info("SSH_CONNECTION_SUCCESSFUL")

                configuration = connection.send_command(
                    "show running-config",
                    read_timeout=30
                )

            # Validate the configuration
            if not configuration.strip():
                raise ValueError("Empty configuration received.")

            if "% Invalid input" in configuration or "% Authorization failed" in configuration:
                raise ValueError("Configuration command failed.")

            # Generate a timestamped filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            filename = f"running_config_{timestamp}.txt"
            filepath = BACKUP_DIR / filename

            # Save the configuration
            filepath.write_text(configuration, encoding="utf-8")

            logging.info("BACKUP_SUCCESS: %s", filename)

            return f"Backup completed successfully: {filename}"

        except Exception as error:
            logging.error("BACKUP_FAILED: %s", type(error).__name__)
            raise

def backup_configuration():
    """Allow Flask to call the network backup."""


    backup = NetworkBackup()
    return backup.run_backup()

# allow independent testing
if __name__ == "__main__":
    try:
        print(backup_configuration())
    except Exception as error:
        print(f"Backup failed: {type(error).__name__}")
        raise SystemExit(1)

    