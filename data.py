import json

FILE_NAME = "data.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        # default data agar file na mile
        return {"pin": "1234", "balance": 5000}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)