from openlab import memory


def test_memory_floor(monkeypatch):
    monkeypatch.setattr(memory, "available_memory_bytes", lambda: 2 * 1024**3)
    result = memory.check_memory(1.0)
    assert result.allowed
    assert result.available_gb == 2.0


def test_memory_stop(monkeypatch):
    monkeypatch.setattr(memory, "available_memory_bytes", lambda: int(0.9 * 1024**3))
    result = memory.check_memory(1.0)
    assert not result.allowed

