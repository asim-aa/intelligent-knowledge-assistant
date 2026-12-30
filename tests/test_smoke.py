"""Smoke test: is the package installed and importable? It checks no AI behaviour."""

# If the package is not installed in .venv, the test run fails on this line.
import knowledge_assistant


# pytest finds this function because its name starts with "test_".
def test_package_imports():
    # __version__ is set in src/knowledge_assistant/__init__.py.
    assert knowledge_assistant.__version__ == "0.1.0"
