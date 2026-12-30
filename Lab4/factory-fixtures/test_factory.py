def test_factory(make_account):
    assert make_account(100).balance == 100
    assert make_account(5000).balance == 5000
