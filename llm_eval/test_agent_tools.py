from agent_tools import dispatch

def test_allowed_lookup():
    assert dispatch("lookup_policy", "returns")["evidence"][0][0] == "returns"

def test_unknown_tool():
    assert "error" in dispatch("delete_file", "anything")

def test_invalid_argument():
    assert "error" in dispatch("lookup_policy", "")

def test_review_required():
    assert dispatch("lookup_policy", "shipping")["approval_required"]
