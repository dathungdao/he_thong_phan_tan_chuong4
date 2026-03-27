import paho.mqtt.client as mqtt
import json

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "yourname/sensor/temperature"

THRESHOLD = 30

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    sensor_id = data["sensor_id"]
    temp = data["temperature"]

    print(f"Sensor {sensor_id} | Temp: {temp}°C")

    if temp > THRESHOLD:
        print("ALERT! Nhiệt độ cao!")

client = mqtt.Client()
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.subscribe(TOPIC)

print("Listening...")

client.loop_forever()