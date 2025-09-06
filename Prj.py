import argparse
import socket
import threading
import json
import matplotlib.pyplot as plt
import time

# Each car is stored in a dictionary
cars = {}
lock = threading.Lock()

def udp_listener(bind_ip, bind_port, car_id):
    """Listen for peer car updates over UDP."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((bind_ip, bind_port))

    while True:
        data, _ = sock.recvfrom(1024)
        msg = json.loads(data.decode())
        with lock:
            cars[msg['id']] = msg

def udp_sender(peers, car_id):
    """Send this car’s position to peers."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    while True:
        with lock:
            msg = json.dumps(cars[car_id]).encode()
        for peer in peers:
            try:
                sock.sendto(msg, peer)
            except Exception:
                pass
        time.sleep(0.1)  # send every 100ms

def update_car(car):
    """Update car position based on speed and heading."""
    car['x'] += car['speed'] * 0.1
    return car

def run_simulation(car_id):
    plt.ion()
    fig, ax = plt.subplots()

    def on_key(event):
        if event.key == 'b':
            with lock:
                cars[car_id]['speed'] = max(0, cars[car_id]['speed'] - 1)
                print(f"Car {car_id} braking! Speed={cars[car_id]['speed']}")

    fig.canvas.mpl_connect('key_press_event', on_key)

    while True:
        ax.clear()
        ax.set_xlim(-50, 50)
        ax.set_ylim(-50, 50)
        ax.set_title("Peer-to-Peer Car Simulation")

        with lock:
            # Update my car
            cars[car_id] = update_car(cars[car_id])
            for cid, car in cars.items():
                ax.plot(car['x'], car['y'], 'ro' if cid == car_id else 'bo')
                ax.text(car['x'], car['y'], f"Car {cid}")

        plt.draw()
        plt.pause(0.1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", type=int, required=True, help="Car ID")
    parser.add_argument("--bind-ip", type=str, default="0.0.0.0", help="Bind IP")
    parser.add_argument("--bind-port", type=int, required=True, help="Bind Port")
    parser.add_argument("--peers", type=str, default="", help="Comma-separated peers (ip:port)")
    parser.add_argument("--x", type=float, default=0, help="Initial X position")
    parser.add_argument("--y", type=float, default=0, help="Initial Y position")
    parser.add_argument("--heading", type=float, default=0, help="Heading angle (unused now)")
    parser.add_argument("--speed", type=float, default=6, help="Initial Speed")

    args = parser.parse_args()

    # Initialize my car
    with lock:
        cars[args.id] = {
            "id": args.id,
            "x": args.x,
            "y": args.y,
            "heading": args.heading,
            "speed": args.speed
        }

    peers = []
    if args.peers:
        for p in args.peers.split(","):
            ip, port = p.split(":")
            peers.append((ip, int(port)))

    # Start networking threads
    threading.Thread(target=udp_listener, args=(args.bind_ip, args.bind_port, args.id), daemon=True).start()
    threading.Thread(target=udp_sender, args=(peers, args.id), daemon=True).start()

    # Start simulation
    run_simulation(args.id)

if __name__ == "__main__":
    main()
