import pytest

import prism.store as store
from prism.store import resolve_target, validate_bundle_id
from prism.errors import StoreError


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def json(self):
        return self.payload


def test_resolve_bare_bundle_id():
    assert resolve_target("com.example.app") == "com.example.app"


def test_validate_bundle_id_rejects_garbage():
    with pytest.raises(StoreError):
        validate_bundle_id("not a bundle")


def test_resolve_numeric_id_uses_lookup(monkeypatch):
    monkeypatch.setattr(store.requests, "get", lambda url, params, timeout: FakeResponse({"results": [{"bundleId": "com.example.app"}]}))
    assert resolve_target("123456789") == "com.example.app"


def test_resolve_app_store_url(monkeypatch):
    monkeypatch.setattr(store.requests, "get", lambda url, params, timeout: FakeResponse({"results": [{"bundleId": "com.example.app"}]}))
    assert resolve_target("https://apps.apple.com/us/app/example/id123456789") == "com.example.app"


def test_resolve_empty_raises():
    with pytest.raises(StoreError):
        resolve_target("   ")
