import json

from prism.analyzer import AnalysisResult, Finding
from prism.report import generate_markdown, write_reports


def make_result() -> AnalysisResult:
    return AnalysisResult(
        bundle_id="com.example.app",
        display_name="Example",
        version="1.2.3",
        architectures=["arm64"],
        url_schemes=["exampleapp"],
        ats_disabled=True,
        ats_details=["NSAllowsArbitraryLoads is enabled"],
        permissions=["NSCameraUsageDescription"],
        findings=[Finding("high", "network", "ATS disabled", "arbitrary loads")],
    )


def test_markdown_contains_bundle_id():
    md = generate_markdown(make_result())
    assert "com.example.app" in md
    assert "ATS disabled" in md


def test_write_reports_creates_files(tmp_path):
    md_path, json_path = write_reports(make_result(), tmp_path)
    assert md_path.exists() and json_path.exists()
    data = json.loads(json_path.read_text())
    assert data["bundle_id"] == "com.example.app"
