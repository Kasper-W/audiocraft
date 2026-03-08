from audiocraft.bazzite_link.protocol import Message, parse_message, ProtocolError


def test_message_roundtrip_dict():
    msg = Message(msg_type="ping", payload={"x": 1})
    data = msg.to_dict()
    parsed = parse_message(data)
    assert parsed.msg_type == "ping"
    assert parsed.payload["x"] == 1


def test_parse_message_rejects_invalid_version():
    try:
        parse_message({"type": "ping", "version": 999, "payload": {}})
    except ProtocolError:
        assert True
    else:
        assert False
