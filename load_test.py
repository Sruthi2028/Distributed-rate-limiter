import requests
import threading

URL = "http://127.0.0.1:5000/api?user=test"

def send_request():
    r = requests.get(URL)
    print(r.status_code, r.text)

threads = []

for i in range(50):
    t = threading.Thread(target=send_request)
    threads.append(t)
    t.start()

for t in threads:
    t.join()