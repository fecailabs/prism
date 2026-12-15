import plistlib
import struct
import zipfile
from pathlib import Path

import pytest

BINARY_NAME = "Example"


def build_macho() -> bytes:
    header = struct.pack(
        "<IiiIIIII",
        0xFEEDFACF,
        0x0100000C,
        0,
        2,
        0,
        0,
        0x200000,
        0,
    )
    markers = b"__stack_chk_fail\x00_objc_release\x00https://api.example.com/v1/secret-token\x00"
    return header + markers


def build_info_plist() -> bytes:
    plist = {
        "CFBundleIdentifier": "com.example.app",
        "CFBundleDisplayName": "Example",
        "CFBundleName": "Example",
        "CFBundleShortVersionString": "1.2.3",
        "CFBundleExecutable": BINARY_NAME,
        "DTPlatformName": "iphoneos",
        "CFBundleURLTypes": [{"CFBundleURLSchemes": ["exampleapp"]}],
        "NSAppTransportSecurity": {"NSAllowsArbitraryLoads": True},
        "NSCameraUsageDescription": "Needs the camera",
    }
    return plistlib.dumps(plist)


@pytest.fixture
def tiny_ipa(tmp_path) -> Path:
    ipa_path = tmp_path / "example.ipa"
    with zipfile.ZipFile(ipa_path, "w") as zf:
        base = f"Payload/{BINARY_NAME}.app"
        zf.writestr(f"{base}/Info.plist", build_info_plist())
        zf.writestr(f"{base}/{BINARY_NAME}", build_macho())
    return ipa_path
