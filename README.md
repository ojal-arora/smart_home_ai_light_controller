# Smart Home Network Simulation — Flask + Zeroconf

A smart home network simulation with device discovery using Zeroconf and a web-based frontend for controlling smart lights.

## Features

- **Device Discovery**: Automatic discovery of smart devices on the network using Zeroconf
- **Web Frontend**: Beautiful, responsive web interface to control and monitor the smart light
- **Real-time Updates**: Automatic status polling to show current light state
- **Visual Feedback**: Animated light bulb that visually represents the light's on/off state

## Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

Or if using a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Run the Light Server
```bash
python light_server.py
```

The server will start on `http://localhost:5000` and register itself on the network using Zeroconf.

### Step 3: Access the Web Interface
Open your web browser and navigate to:
```
http://localhost:5000
```

You'll see a web interface with:
- A visual light bulb that shows the current state
- Control buttons to toggle, turn on, or turn off the light
- Real-time status updates

### Step 4: Control the Light (Optional - Command Line)
You can also control the light using the controller script:
```bash
python controller.py
```

This script will:
1. Discover smart devices on the network
2. Send commands to toggle or set the light state
3. Display the response and latency

## API Endpoints

- `GET /` - Web frontend interface
- `GET /status` - Get current light state
- `POST /toggle` - Toggle the light on/off
- `POST /set` - Set light state explicitly (requires JSON body: `{"power": "on"}` or `{"power": "off"}`)

## Project Structure

```
smart_home_network/
├── light_server.py    # Flask server with Zeroconf registration
├── controller.py      # Device discovery and control script
├── templates/
│   └── index.html    # Web frontend interface
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## Usage

1. Start the light server: `python light_server.py`
2. Open the web interface in your browser: `http://localhost:5000`
3. Use the buttons to control the light:
   - **Toggle Light**: Switch between on and off
   - **Turn On**: Explicitly turn the light on
   - **Turn Off**: Explicitly turn the light off
4. The light bulb visualization will update automatically to show the current state

## Technologies Used

- **Flask**: Web framework for the server
- **Zeroconf**: Service discovery protocol (mDNS/Bonjour)
- **HTML/CSS/JavaScript**: Frontend interface
- **Python**: Backend implementation
