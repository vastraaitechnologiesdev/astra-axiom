from pathlib import Path
import yaml

def test_model_config_has_project_identity():
    data = yaml.safe_load(Path("configs/model.yaml").read_text(encoding="utf-8"))
    assert data["project"]["name"] == "Astra Axiom"
    assert "coding" in data["capabilities"]
    assert "reasoning" in data["capabilities"]

def test_training_config_has_safety_gates():
    data = yaml.safe_load(Path("configs/training.yaml").read_text(encoding="utf-8"))
    assert data["safety"]["execute_model_generated_code"] is False
    assert data["hardware"]["free_gpu_only"] is True
