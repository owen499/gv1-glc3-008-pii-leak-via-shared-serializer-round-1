def customer_out(c):
    # public API serializer — explicit allow-list, never leaks new fields
    return {"id": c.id, "email": c.email}
