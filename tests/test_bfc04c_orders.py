import pytest

STATE = {"ready": False}

def test_01_first_part():
    STATE["ready"] = True
    assert True

def test_02_second_part():
    # Passes in normal order (after test_01_first_part), fails when Fail First runs it before test_01.
    assert STATE["ready"], "order-dependent victim test: failed because test_01 did not run first"

def test_03_always_pass():
    assert True
