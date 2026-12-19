from bao_gia import PricingService, QuoteCache


def test_same_distance_different_vehicles():
    service = PricingService()
    cache = QuoteCache(service)
    assert cache.quote(5.2, "Bike") == 35400
    assert cache.quote(5.2, "Car") == 90700
    assert service.calls == 2
    assert cache.size() == 2


def test_rounding_same_key():
    service = PricingService()
    cache = QuoteCache(service)
    assert cache.quote(5.24, "Bike") == 35400
    assert cache.quote(5.2, "Bike") == 35400
    assert cache.quote(5.8, "Bike") == 37900
    assert service.calls == 2
    assert cache.size() == 2


def test_reset_and_surge():
    service = PricingService()
    cache = QuoteCache(service)
    assert cache.quote(5.2, "Car") == 90700
    service.surge = 1.5
    assert cache.quote(5.2, "Car") == 90700
    cache.reset()
    assert cache.size() == 0
    assert cache.quote(5.2, "Car") == 136100
    assert cache.size() == 1
    assert service.calls == 2


def test_1000_calls_same_key():
    service = PricingService()
    cache = QuoteCache(service)
    for _ in range(1000):
        assert cache.quote(5.2, "Car") == 90700
    assert service.calls == 1
    assert cache.size() == 1
