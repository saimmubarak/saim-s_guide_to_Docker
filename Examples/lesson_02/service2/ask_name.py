import requests
import time

# Wait for the server to be ready
time.sleep(2)

try:
    name = input("Enter your name: ")
    response = requests.post("http://send_greetings:5001/greet", json={"name": name})
    print("Server Response:", response.json()["message"])
except Exception as e:
    print("Error communicating with server:", e)
