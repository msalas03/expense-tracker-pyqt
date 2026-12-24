from expense_tracker_gui import MainWindow
from expense_tracker.services.csv_service import read_rows, write_rows


def test_quick_add_after_restart_keeps_old_expenses(qtbot, tmp_path):
    csv_path = tmp_path / "expenses.csv"
    write_rows(str(csv_path), "en", [
        ["10", "food", "groceries", "Milk", "2026-01-10", "Matthew"],
    ])

    first = MainWindow()
    qtbot.addWidget(first)
    first._open_path(str(csv_path))

    second = MainWindow()
    qtbot.addWidget(second)
    second.qa_amount.setText("5")
    second._quick_add()

    assert len(read_rows(str(csv_path))) == 2