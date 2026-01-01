def estimate_budget(days, adults, children, experience):
    multiplier = {
        "Basic": 1,
        "Premium": 2,
        "Luxury": 4
    }[experience]

    hotel = days * 800 * multiplier
    food = days * (adults + children) * 300 * multiplier
    transport = days * 300 * multiplier

    total = hotel + food + transport
    return hotel, food, transport, total
