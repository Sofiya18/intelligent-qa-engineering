from rag import retrieve

def test_returns_document():
    assert retrieve("returns")[0][0] == "returns"

def test_shipping_document():
    assert retrieve("shipping")[0][0] == "shipping"

def test_unknown_topic():
    assert retrieve("astronomy") == []

def test_empty_query():
    assert retrieve("") == []
