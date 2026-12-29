import json

import pytest

from openlab.manifest import ManifestError, load_manifest


def write_manifest(tmp_path, data):
    path = tmp_path / "experiment.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def base_manifest():
    return {
        "name": "demo",
        "target": "example/project",
        "objective": "reproduce a small issue",
        "steps": ["record the baseline", "run the regression"],
        "roles": ["scout", "tester"],
        "commands": ["python -m pytest"],
        "memory_floor_gb": 1.0,
        "output_dir": "artifacts/demo",
    }


def test_load_valid_manifest(tmp_path):
    experiment = load_manifest(write_manifest(tmp_path, base_manifest()))
    assert experiment.name == "demo"
    assert experiment.roles == ("scout", "tester")
    assert experiment.output_dir == "artifacts/demo"


def test_reject_absolute_output(tmp_path):
    data = base_manifest()
    data["output_dir"] = "C:/outside"
    with pytest.raises(ManifestError, match="inside"):
        load_manifest(write_manifest(tmp_path, data))


def test_reject_parent_output(tmp_path):
    data = base_manifest()
    data["output_dir"] = "../outside"
    with pytest.raises(ManifestError, match="inside"):
        load_manifest(write_manifest(tmp_path, data))

