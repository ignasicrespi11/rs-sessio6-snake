import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from app import crear_app


@pytest.fixture
def app():
    app = crear_app()
    app.config.update({"TESTING": True})
    return app
