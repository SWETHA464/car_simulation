🚗 Peer-to-Peer Car Communication & ECU Simulation

📌 Overview

This project simulates peer-to-peer (V2V) communication between cars using only laptops, without requiring real sensors or automotive hardware.

Each laptop represents a car with its own ECU (Electronic Control Unit).

Cars broadcast their position, speed, and intentions over a local network using UDP sockets.

ECUs process incoming messages and trigger ADAS-like alerts such as:

🚦 Sudden braking ahead

⚠ Collision warning

🟡 Blind-spot detection



The simulation demonstrates how vehicles can "talk to each other" in real time and react like humans on the road.


---

🛠 Features

✅ Peer-to-peer UDP communication (no central server)

✅ ECU modules simulated in Python (Brake ECU, Awareness ECU, ADAS ECU)

✅ Real-time visualization (each laptop shows its own car + nearby cars)

✅ Fake sensor generator (simulated GPS/speed inputs without hardware sensors)

✅ Multi-laptop setup (each laptop acts as a car)

---

⚙ Installation & Setup

1. Clone Repo

git clone https://github.com/your-username/peer-to-peer-car-sim.git
cd peer-to-peer-car-sim

2. Install Requirements

pip install matplotlib

(Other libraries are standard Python modules: socket, threading, json)

3. Get IPs of Laptops

Ensure all laptops are on the same Wi-Fi / LAN.

Find IPs:

Windows → ipconfig

Linux/Mac → ifconfig



Example:

Car A = 192.168.1.10:10001

Car B = 192.168.1.11:10002

Car C = 192.168.1.12:10003



---

▶ Running the Simulation

Laptop A (Car 1):

python sim_car.py --id 1 --bind-ip 0.0.0.0 --bind-port 10001 --peers 192.168.1.11:10002,192.168.1.12:10003

Laptop B (Car 2):

python sim_car.py --id 2 --bind-ip 0.0.0.0 --bind-port 10002 --peers 192.168.1.10:10001,192.168.1.12:10003

Laptop C (Car 3):

python sim_car.py --id 3 --bind-ip 0.0.0.0 --bind-port 10003 --peers 192.168.1.10:10001,192.168.1.11:10002
