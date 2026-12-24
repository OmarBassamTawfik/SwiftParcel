import pytest
from swiftparcel.status import can_transition

@pytest.mark.parametrize("current,new", [
    ("created", "picked_up"),
    ("picked_up", "in_transit"),
    ("in_transit", "delivered"),
    ("in_transit", "returned"),
])
def test_allowed_transitions(current, new):
    assert can_transition(current, new) is True
    
@pytest.mark.parametrize("current,new", [
    ("created", "created"),
    ("created", "delivered"),
    ("in_transit", "picked_up"),
    ("returned", "in_trasnit"),
    ("delivered", "created"),
    ("created", "banana"),
    ("banana", "created")
])  
    
def test_rejected_transaction(current, new):
    assert can_transition(current, new) is False
    