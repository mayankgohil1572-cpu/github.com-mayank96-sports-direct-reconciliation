import logging
import os
from datetime import datetime, timezone

from flask import Flask, jsonify, request

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger(__name__)

VALID_SIGNALS = {"CALL", "PUT"}


def classify_moneyness(signal: str, nifty: float, strike: float) -> str:
    diff = nifty - strike
    if abs(diff) <= 50:
        return "ATM"
    if signal == "CALL":
        return "ITM" if diff > 0 else "OTM"
    # PUT
    return "ITM" if diff < 0 else "OTM"


def analyse_and_alert(signal: str, nifty: float, strike: float) -> dict:
    moneyness = classify_moneyness(signal, nifty, strike)
    intrinsic = max(0.0, (nifty - strike) if signal == "CALL" else (strike - nifty))
    distance_pct = abs(nifty - strike) / nifty * 100

    analysis = {
        "signal": signal,
        "nifty": nifty,
        "strike": strike,
        "moneyness": moneyness,
        "intrinsic_value": round(intrinsic, 2),
        "distance_pct": round(distance_pct, 2),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    alert_lines = [
        f"SIGNAL  : {signal}",
        f"NIFTY   : {nifty:.2f}",
        f"STRIKE  : {strike:.2f}",
        f"STATUS  : {moneyness}  |  distance {distance_pct:.1f}%",
        f"INTRINSIC: {intrinsic:.2f}",
    ]
    log.info("\n" + "\n".join(alert_lines))

    _send_external_alert(analysis)
    return analysis


def _send_external_alert(analysis: dict) -> None:
    """Forward alert to an external endpoint when ALERT_WEBHOOK_URL is set."""
    url = os.getenv("ALERT_WEBHOOK_URL")
    if not url:
        return
    try:
        import urllib.request, json as _json

        payload = _json.dumps(analysis).encode()
        req = urllib.request.Request(
            url, data=payload, headers={"Content-Type": "application/json"}
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception as exc:
        log.warning("External alert failed: %s", exc)


@app.route("/webhook", methods=["POST"])
def receive_signal():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "invalid JSON"}), 400

    missing = [k for k in ("signal", "nifty", "strike") if k not in data]
    if missing:
        return jsonify({"error": f"missing fields: {missing}"}), 400

    signal = str(data["signal"]).upper()
    if signal not in VALID_SIGNALS:
        return jsonify({"error": f"signal must be one of {VALID_SIGNALS}"}), 400

    try:
        nifty = float(data["nifty"])
        strike = float(data["strike"])
    except (TypeError, ValueError):
        return jsonify({"error": "nifty and strike must be numeric"}), 400

    if nifty <= 0 or strike <= 0:
        return jsonify({"error": "nifty and strike must be positive"}), 400

    result = analyse_and_alert(signal, nifty, strike)
    return jsonify(result), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
