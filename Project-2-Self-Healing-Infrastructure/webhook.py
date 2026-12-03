
from flask import Flask, request, jsonify
import logging
import subprocess

app = Flask(__name__)

logging.basicConfig(
    filename="logs/webhook.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ALLOWED_ALERTS = {
    "NginxDown": "restart_nginx.yml",
    "HighCPU": None
}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/alerts", methods=["POST"])
def receive_alert():
    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid JSON payload"}), 400

    alerts = payload.get("alerts", [])

    if not isinstance(alerts, list):
        return jsonify({"error": "Invalid alerts field"}), 400

    for alert in alerts:
        if not isinstance(alert, dict):
            continue

        alert_name = alert.get("labels", {}).get("alertname")
        status = alert.get("status")

        if alert_name not in ALLOWED_ALERTS:
            logging.warning("Rejected unknown alert: %s", alert_name)
            continue

        if status != "firing":
            logging.info("Alert resolved: %s", alert_name)
            continue

        playbook = ALLOWED_ALERTS[alert_name]

        if playbook is None:
            logging.warning(
                "High CPU detected. No automatic restart action configured."
            )
            continue

        logging.warning("Recovery started for %s", alert_name)

        try:
            subprocess.run(
                [
                    "ansible-playbook",
                    f"ansible/playbooks/{playbook}"
                ],
                check=True,
                timeout=120
            )

            logging.info("Recovery completed for %s", alert_name)

        except subprocess.CalledProcessError as error:
            logging.error("Ansible failed: %s", error)

        except subprocess.TimeoutExpired:
            logging.error("Ansible recovery timed out")

    return jsonify({"message": "Alerts processed"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
