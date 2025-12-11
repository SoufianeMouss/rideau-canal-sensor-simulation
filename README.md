# Rideau Canal Sensor Simulation  
Real-Time IoT Device Telemetry for Rideau Canal Skateway Monitoring System

This repository contains the **Python-based IoT sensor simulator** used for the CST8916 final project.  
It generates synthetic telemetry for three Rideau Canal locations and sends it to **Azure IoT Hub** every 10 seconds.

Locations simulated:

- **Dow’s Lake**
- **Fifth Avenue**
- **NAC (National Arts Centre)**

The data flows into IoT Hub, then Stream Analytics, Cosmos DB, Blob Storage, and finally the dashboard.

---

# 1. Overview

This simulator represents three IoT devices placed along the Rideau Canal Skateway.

Every **10 seconds**, each simulated device sends:

- Ice thickness (cm)  
- Surface temperature (°C)  
- External temperature (°C)  
- Snow accumulation (cm)  
- Timestamp  
- Location name  

This telemetry supports the end-to-end real-time monitoring pipeline.

---

# 2. Prerequisites

Before running the simulator, you must have:

### Installed Locally
- **Python 3.10+**
- **pip** package manager
- Ability to activate Python virtual environments

### Azure Requirements
- An **Azure IoT Hub** created
- **Three registered devices**:
  - `DowsLake`
  - `FifthAvenue`
  - `NAC`
- The **device connection strings** for each device

These connection strings must be placed in your `.env` file.

---

# 3. Installation

Clone the repository:

```bash
git clone https://github.com/SoufianeMouss/rideau-canal-sensor-simulation.git
cd rideau-canal-sensor-simulation
````

Create and activate a virtual environment:

### Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 4. Configuration

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Open `.env` and fill in your IoT Hub device connection strings:

```env
DOWS_LAKE_CONNECTION_STRING=HostName=...;DeviceId=DowsLake;SharedAccessKey=...
FIFTH_AVENUE_CONNECTION_STRING=HostName=...;DeviceId=FifthAvenue;SharedAccessKey=...
NAC_CONNECTION_STRING=HostName=...;DeviceId=NAC;SharedAccessKey=...

SEND_INTERVAL_SECONDS=10
```

> **Important:**
> Do NOT commit `.env`. It is already excluded by `.gitignore`.

---

# 5. Usage

Activate the virtual environment (if not activated yet):

### Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### macOS/Linux:

```bash
source venv/bin/activate
```

Run the simulator:

```bash
python sensor_simulator.py
```

You should see logs showing each device sending data to Azure IoT Hub.

To stop the simulator:

```
Ctrl + C
```

---

# 6. Code Structure

```
rideau-canal-sensor-simulation/
├── sensor_simulator.py        # Main script
├── requirements.txt           # Python dependencies
├── .env.example               # Example environment variables
├── .gitignore
└── config/
    └── sensor_config.json     # Optional ranges used for telemetry simulation
```

### `sensor_simulator.py`

Handles:

* Creating a client for each IoT device
* Generating random telemetry values
* Sending messages every `SEND_INTERVAL_SECONDS`
* Ensuring messages follow the JSON schema for Stream Analytics

### `sensor_config.json` (optional)

Allows tuning value ranges:

* Ice thickness min/max
* Temperature ranges
* Snow accumulation ranges

---

# 7. Sensor Data Format

Each message sent to Azure IoT Hub looks like this:

```json
{
  "location": "DowsLake",
  "timestamp": "2025-12-10T20:20:05Z",
  "iceThicknessCm": 27.3,
  "surfaceTempC": -3.7,
  "externalTempC": -6.2,
  "snowAccumulationCm": 9.4
}
```

This schema is required by Stream Analytics.

---

# 8. Troubleshooting

### **1. Virtual environment does not activate**

PowerShell may block script execution.

Run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Then re-run activation.

---

### **2. No messages appear in IoT Hub**

Check:

* Device connection strings are correct
* The devices exist in IoT Hub
* Your internet connection is stable
* The simulator console shows no exceptions

---

### **3. Stream Analytics shows “0 messages”**

Possible causes:

* Wrong timestamp format
* Wrong JSON property names
* IoT Hub not set as Stream Analytics input
* Job not running

---

### **4. Random errors about disconnected clients**

This is normal if the internet momentarily drops; clients reconnect automatically.

---

# 9. AI Tools Disclosure

AI tools (ChatGPT) were used to:

* Help write this README
* Assist with debugging connection issues
* Suggest structure for cleaner code organization

All code was reviewed, understood, and modified by me.

---

# 10. References

* Azure IoT Hub Python SDK
* Python `asyncio` documentation
* Azure documentation