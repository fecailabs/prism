from prism import pipeline


def test_run_local_end_to_end(tiny_ipa, tmp_path):
    md_path, json_path = pipeline.run(str(tiny_ipa), output_dir=tmp_path)
    assert md_path.exists()
    assert json_path.exists()
    assert "com.example.app".replace(".", "_") in md_path.name
