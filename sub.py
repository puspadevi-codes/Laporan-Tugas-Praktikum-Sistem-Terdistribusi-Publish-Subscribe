import paho.mqtt.client as mqtt

# Fungsi ini akan jalan kalau ada pesan masuk
def on_message(client, userdata, message):
    print(f"Pesan Baru: {message.payload.decode()} di topik {message.topic}")

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message

print("Menghubungkan ke Broker...")
client.connect("broker.emqx.io", 1883)
client.subscribe("ub/prak/tugas1") # Ini topiknya

print("Subscriber stand by... Menunggu pesan masuk...")
client.loop_forever()