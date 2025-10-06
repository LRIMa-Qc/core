import requests
import serial

url = "http://bring.local:8080/api/v1/PA2VWaOw3DgFSHz6Skpf/telemetry"
headers = {"Content-Type": "application/json"}

raw_output = " "
ser = serial.Serial("/dev/ttyUSB0", 9600, 8, "N", 1, timeout=1)
while True:
    print("----")
    while raw_output != "":
        raw_output = ser.readline()
        if raw_output == b"":
            continue
        (dht_humidity, dht_temp, k_temp) = raw_output.decode().strip().split(",")
        data = {
            "temperature": float(k_temp),
            "dht_humidity": float(dht_humidity),
            "dht_temp": float(dht_temp),
        }
        print(data)
        response = requests.post(url, headers=headers, json=data)
    output = " "
