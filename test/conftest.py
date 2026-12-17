import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from app import crear_app


@pytest.fixture
def app(tmp_path):
    fitxer_record = tmp_path / "record.json"
    app = crear_app(fitxer_record=fitxer_record)
    app.config.update({"TESTING": True})
    return app
