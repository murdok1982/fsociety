"""Basic tests for fsociety."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_imports():
    """Test that required packages are importable."""
    try:
        import transformers
        import torch
        import peft
        print(f"transformers: {transformers.__version__}")
        print(f"torch: {torch.__version__}")
        print(f"peft: {peft.__version__}")
    except ImportError as e:
        print(f"Missing dependency: {e}")
        assert False, f"Import failed: {e}"


def test_config_exists():
    """Test that Modelfile exists."""
    modelfile_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Modelfile")
    assert os.path.exists(modelfile_path), "Modelfile not found"
    print(f"Modelfile found at: {modelfile_path}")


if __name__ == "__main__":
    test_imports()
    test_config_exists()
    print("All basic tests passed!")
