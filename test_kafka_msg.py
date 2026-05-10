from processor import process_msg

def test_validate_kafka_msg():
    msg = ({"username":"nipun",
        "email":"nipun@gmail.com",
        "number":12345})
    result = process_msg(msg)
    # assert result["status"] == "success"