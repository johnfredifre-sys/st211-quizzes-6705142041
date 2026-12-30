def test_config_is_applied(pytestconfig):
    assert pytestconfig.getoption("strict_markers")
