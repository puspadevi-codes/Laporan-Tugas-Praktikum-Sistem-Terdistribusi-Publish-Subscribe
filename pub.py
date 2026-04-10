import paho.mqtt.client as mqtt
import time

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
client.connect("broker.emqx.io", 1883)

print("Publisher siap mengirim data...")

while True:
    pesan = "Selamat siang Pak Sabrian, ini adalah demonstrasi tugas Publish-Subscribe saya."
    client.publish("ub/prak/tugas1", pesan)
    print(f"Berhasil kirim: {pesan}")
    time.sleep(3) # Kirim ulang tiap 3 detik