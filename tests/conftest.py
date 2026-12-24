import pytest
from PyQt6.QtWidgets import QMessageBox


@pytest.fixture(autouse=True)
def mock_message_boxes(monkeypatch):
    monkeypatch.setattr(QMessageBox, "information", lambda *args, **kwargs: QMessageBox.StandardButton.Ok)
    monkeypatch.setattr(QMessageBox, "warning", lambda *args, **kwargs: QMessageBox.StandardButton.Ok)
    monkeypatch.setattr(QMessageBox, "critical", lambda *args, **kwargs: QMessageBox.StandardButton.Ok)
    monkeypatch.setattr(QMessageBox, "question", lambda *args, **kwargs: QMessageBox.StandardButton.Yes)


@pytest.fixture(autouse=True)
def temporary_settings(monkeypatch, tmp_path_factory):
    folder = tmp_path_factory.mktemp("settings")
    monkeypatch.setattr(
        "expense_tracker.models.settings.SETTINGS_FILE",
        str(folder / "settings.json"),
    )