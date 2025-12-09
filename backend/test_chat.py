import requests

data = {
    "owner_tg_id": 0,
    "prompt": "Привет",
    "desired_style": None
}

res = requests.post("http://localhost:8001/api/chat", json=data)
print(res.json())
