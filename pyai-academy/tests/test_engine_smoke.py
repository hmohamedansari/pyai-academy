from pyai_academy import EngineConfig


def test_engine_config_defaults():
    cfg = EngineConfig()
    assert cfg.curriculum_root == "curriculum"
    assert cfg.max_execution_seconds == 20
