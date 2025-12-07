# -----------------------------
# SMART LIGHT SERVER (DEVICE)
# -----------------------------
from flask import Flask, jsonify, request, render_template
from zeroconf import ServiceInfo, Zeroconf
import socket

app = Flask(__name__)
light_state = {"power": "off"}   # Start OFF

# -----------------------------
# AI COMMAND PARSER
# -----------------------------
def ai_command(cmd):
    cmd = cmd.lower().strip()

    if "turn on" in cmd:
        return {"action": "on"}

    if "turn off" in cmd:
        return {"action": "off"}

    if "toggle" in cmd:
        return {"action": "toggle"}

    return {"error": "I didn’t understand. Try: turn on / turn off / toggle"}


@app.route("/ai", methods=["POST"])
def ai():
    data = request.get_json()
    cmd = data.get("command", "")

    result = ai_command(cmd)

    if "error" in result:
        return jsonify({"message": result["error"]})

    action = result["action"]

    if action == "on":
        light_state["power"] = "on"
        return jsonify({"message": "Light turned ON"})

    elif action == "off":
        light_state["power"] = "off"
        return jsonify({"message": "Light turned OFF"})

    elif action == "toggle":
        light_state["power"] = "on" if light_state["power"] == "off" else "off"
        return jsonify({"message": "Light toggled"})

# -----------------------------
# Zeroconf Registration
# -----------------------------
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except:
        ip = "127.0.0.1"
    s.close()
    return ip


zeroconf = Zeroconf()
local_ip = get_local_ip()

try:
    info = ServiceInfo(
        "_http._tcp.local.",
        "SmartLight._http._tcp.local.",
        addresses=[socket.inet_aton(local_ip)],
        port=5050,
        properties={b"model": b"FlaskLight"},
    )
    zeroconf.register_service(info)
    print(f"[Zeroconf] Registered SmartLight at {local_ip}:5050")
except Exception as e:
    print(f"[Warning] Zeroconf error: {e}")

# -----------------------------
# ROUTES
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/toggle", methods=["POST"])
def toggle():
    light_state["power"] = "on" if light_state["power"] == "off" else "off"
    return jsonify(light_state)

@app.route("/set", methods=["POST"])
def set_light():
    data = request.get_json()
    power = data.get("power")
    if power:
        light_state["power"] = power
    return jsonify(light_state)

@app.route("/status")
def status():
    return jsonify(light_state)

# -----------------------------
# START SERVER
# -----------------------------
if __name__ == "__main__":
    print("🚀 Smart Light Device Running...")
    print(f"Local:   http://127.0.0.1:5050")
    print(f"Network: http://{local_ip}:5050")

    try:
        app.run(host="0.0.0.0", port=5050, debug=True)
    finally:
        try:
            zeroconf.unregister_service(info)
        except:
            pass
        zeroconf.close()
