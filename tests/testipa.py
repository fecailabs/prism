from prism.ipa import IpaBundle, analyze_macho, extract_strings
from tests.conftest import build_macho


def test_load_bundle_metadata(tiny_ipa):
    bundle = IpaBundle.load(tiny_ipa)
    try:
        assert bundle.bundle_id == "com.example.app"
        assert bundle.display_name == "Example"
        assert bundle.version == "1.2.3"
        assert bundle.binary is not None
        assert bundle.binary.architectures == ["arm64"]
        assert bundle.binary.pie is True
        assert bundle.binary.encrypted is False
    finally:
        bundle.cleanup()


def test_analyze_macho_flags(tmp_path):
    binary = tmp_path / "bin"
    binary.write_bytes(build_macho())
    info = analyze_macho(binary)
    assert info.architectures == ["arm64"]
    assert info.pie is True
    assert info.has_canary is True
    assert info.has_arc is True


def test_extract_strings_finds_url(tmp_path):
    binary = tmp_path / "bin"
    binary.write_bytes(build_macho())
    strings = extract_strings(binary, min_length=6)
    assert any("api.example.com" in s for s in strings)
