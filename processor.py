

import json

from jsonschema import validate


def load_json(path = "user-schema.json"):
    f = open(path, "r")
    data = json.load(f)
    return data

def process_msg(msg):
    schema = load_json()
    validate(msg, schema)
    return {"status": "success", "data": msg}


# load_json()
result = process_msg({"username":"nipun",
        "email":"nipun@gmail.com",
        "number":12345})

print(result)

