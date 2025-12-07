# -----------------------------
# SMART LIGHT SERVER (DEVICE)
# With AI Scheduling (No ML)
# -----------------------------
from flask import Flask, jsonify, request, render_template
from zeroconf import ServiceInfo, Zeroconf
import socket, threading, time, datetime

app = Flask(__name__)
light_state = {"power": "off"}

scheduled_tasks = []   # store upcoming scheduled actions


# -----------------------------
# HELPER – RUN ACTION
# -----------------------------
def run_action(action):
    if action == "on":
        light_state["power"] = "on"
    elif action == "off":
        light_state["power"] = "off"
    elif action == "toggle":
        light_state["power"] = "on" if light_state["power"] == "off" else "off"


# -----------------------------
# AI COMMAND PARSER (NO ML)
# Understands: "turn on at 5pm" / "turn off in 10 seconds" / "toggle in 2 min"
# -----------------------------
def parse_ai_command(cmd):
    cmd = cmd.lower().strip()

    # Direct actions
    if "turn on" in cmd and "at" not in cmd and "in" not in cmd:
        return {"action": "on"}

    if "turn off" in cmd and "at" not in cmd and "in" not in cmd:
        return {"action": "off"}

    if "toggle" in cmd and "at" not in cmd and "in" not in cmd:
        return {"action": "toggle"}

    # Scheduled: "turn on in 10 seconds"
    if " in " in cmd:
        parts = cmd.split(" in ")
        action = "on" if "turn on" in parts[0] else "off" if "turn off" in parts[0] else "toggle"

        num, unit = parts[1].split()[0], parts[1].split()[1]

        seconds = 0
        if "sec" in unit:
            seconds = int(num)
        elif "min" in unit:
            seconds = int(num) * 60

        return {"action": action, "delay": seconds}

    # Scheduled: "turn on at 18:00"
    if " at " in cmd:
        parts = cmd.split(" at ")
        action = "on" if "turn on" in parts[0] else "off" if "turn off" in parts[0] else "toggle"
        time_str = parts[1].strip()

        try:
            schedule_time = datetime.datetime.strptime(time_str, "%H:%M").time()
            return {"action": action, "time": schedule_time}
        except:
            return {"error": "Time format must be HH:MM (example: 18:30)"}

    return {"error": "I did not understand your command."}


# -----------------------------
# BACKGROUND WORKER THREAD
# Executes scheduled actions
# -----------------------------
def scheduler_thread():
    while True:
        now = datetime.datetime.now()

        for task in list(scheduled_tasks):
            if "run_at" in task and now >= task["run_at"]:
                run_action(task["action"])
                scheduled_tasks.remove(task)

        time.sleep(1)


threading.Thread(target=scheduler_thread, daemon=True).start()


# -----------------------------
# AI endpoint
# -----------------------------
@app.route("/ai", methods=["POST"])
def ai():
    data = request.get_json()
    cmd = data.get("command", "")

    result = parse_ai_command(cmd)

    if "error" in result:
        return jsonify({"message": result["error"]})

    # immediate action
    if "delay" not in result and "time" not in result:
        run_action(result["action"])
        return jsonify({"message": f"Light {result['action'].upper()} (immediate)"})

    # schedule after delay
    if "delay" in result:
        run_at = datetime.datetime.now() + datetime.timedelta(seconds=result["delay"])
        scheduled_tasks.append({"action": result["action"], "run_at": run_at})
        return jsonify({"message": f"Scheduled to {result['action']} after {result['delay']} sec"})

    # schedule at specific time
    if "time" in result:
        now = datetime.datetime.now()
        run_at = datetime.datetime.combine(now.date(), result["time"])
        if run_at < now:
            run_at += datetime.timedelta(days=1)  # schedule for next day

        scheduled_tasks.append({"action": result["action"], "run_at": run_at})
        return jsonify({"message": f"Will {result['action']} at {result['time']}"})

    return jsonify({"message": "OK"})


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


local_ip = get_local_ip()
zeroconf = Zeroconf()

try:
    info = ServiceInfo(
        "_http._tcp.local.",
        "SmartLight._http._tcp.local.",
        addresses=[socket.inet_aton(local_ip)],
        port=5050,
        properties={b"model": b"SmartAI"},
    )
    zeroconf.register_service(info)
except:
    pass


# -----------------------------
# ROUTES
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/toggle", methods=["POST"])
def toggle():
    run_action("toggle")
    return jsonify(light_state)


@app.route("/set", methods=["POST"])
def set_light():
    power = request.json.get("power")
    if power in ["on", "off"]:
        run_action(power)
    return jsonify(light_state)


@app.route("/status")
def status():
    return jsonify(light_state)


# -----------------------------
# START SERVER
# -----------------------------
if __name__ == "__main__":
    print("\n🚀 SMART LIGHT WITH AI SCHEDULER RUNNING…")
    print(f"Open: http://127.0.0.1:5050\n")

    try:
        app.run(host="0.0.0.0", port=5050, debug=True)
    finally:
        try: zeroconf.unregister_service(info)
        except: pass
        zeroconf.close()
