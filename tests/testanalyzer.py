from prism import analyzer
from prism.ipa import IpaBundle


def test_analyze_produces_expected_result(tiny_ipa):
    bundle = IpaBundle.load(tiny_ipa)
    try:
        result = analyzer.analyze(bundle)
    finally:
        bundle.cleanup()

    assert result.bundle_id == "com.example.app"
    assert result.url_schemes == ["exampleapp"]
    assert result.ats_disabled is True
    assert "NSCameraUsageDescription" in result.permissions
    assert result.interesting_strings

    titles = [f.title for f in result.findings]
    assert any("ATS" in t for t in titles)
    assert any("URL schemes" in t for t in titles)
