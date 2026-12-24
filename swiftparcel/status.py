ALLOWED_TRANSITIONS = {"created":("picked_up",), "picked_up":("in_transit",), "in_transit":("delivered", "returned"), "delivered":(), "returned":()}

def can_transition(current, new):
    return new in ALLOWED_TRANSITIONS.get(current, ())
