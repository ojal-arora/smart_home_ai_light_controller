Smart Home AI Light Controller (Flask + Zeroconf + AI Scheduler)

A smart home simulation system where a Smart Light device automatically announces itself on the network using Zeroconf (Bonjour/mDNS), and a beautiful web dashboard controls and monitors the light.

This improved version includes a rule-based AI Scheduler, allowing natural-language commands like:

“turn on in 10 seconds”

“turn off at 18:30”

“toggle in 2 min”

No ML needed — smart parsing only.

🌟 Key Features
✅ Smart Device Discovery

Uses Zeroconf/mDNS

Automatically detects devices on local network

Controller script finds your smart light in seconds

✅ AI Command Processor (Scheduling Without ML)

Supports natural-language commands:

Immediate actions

“turn on light”

“toggle”

Timed actions

“turn on in 10 seconds”

“turn off in 2 minutes”

Scheduled clock-time

“turn on at 18:00”

✅ Background Scheduler

Runs scheduled actions in the background

Executes tasks even while UI is idle

✅ Beautiful Animated Web UI

Light bulb animation

Real-time auto-refresh

Voice-command input coming soon (placeholder added)

Fully responsive modern UI

📁 Project Structure
Smart_home_device-main/
|
├── smart_home_network/
│   ├── light_server.py       # Smart device (Flask + Zeroconf + AI Scheduler)
│   ├── controller.py         # Discovers device + sends commands
│   ├── templates/
│   │   └── index.html        # Web UI for light control
│   └── requirements.txt      # Python dependencies
|
└── README.md                 # You will paste this file here

🔧 Setup Instructions
1️⃣ Install Dependencies

Run inside the project folder:

pip install -r requirements.txt

2️⃣ Start the Smart Light Server

Navigate into the folder:

cd smart_home_network
python3 light_server.py


You will see:

🚀 SMART LIGHT WITH AI SCHEDULER RUNNING…
Open: http://127.0.0.1:5050

3️⃣ Open the Web UI

Visit in browser:

http://127.0.0.1:5050


You can:

Toggle light

Turn on/off

Use AI Command Box

See real-time updates

4️⃣ Run the Controller (optional)

This script auto-discovers the Smart Light:

python3 controller.py


You will see:

[i] Searching for SmartLight devices...
[+] Found device SmartLight at <IP>:5050

🧠 AI Command Examples
Command	Meaning
turn on	immediate ON
turn off	immediate OFF
toggle	switch ON/OFF
turn on in 10 seconds	delayed action
turn off in 2 minutes	delayed
turn on at 18:00	scheduled for specific time
🛠️ Tech Stack

Python + Flask

Zeroconf (Bonjour/mDNS)

HTML + CSS + JavaScript

Threaded background scheduler

Rule-based AI command parser

🏆 Why This Project Is GREAT for Your Resume

Shows network programming

Shows AI-style natural language parsing

Shows real-time web dashboard

Shows background threading

Shows device discovery

Clean architecture + modern UI

Recruiters LOVE IoT + AI projects.