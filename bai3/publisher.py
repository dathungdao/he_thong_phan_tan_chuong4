import paho.mqtt.client as mqtt
import time
import json
import random
from datetime import datetime

BROKER = "broker.hivemq.com"
PORT = 1883

# đổi topic thành tên riêng để tránh trùng
TOPIC = "yourname/sensor/temperature"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

sensor_id = random.randint(1, 100)

while True:
    data = {
        "sensor_id": sensor_id,
        "temperature": round(random.uniform(25, 35), 2),
        "timestamp": datetime.now().isoformat()
    }

    message = json.dumps(data)

    client.publish(TOPIC, message)

    print("📤 Sent:", message)

    time.sleep(1)