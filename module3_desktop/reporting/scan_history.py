
import json
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_HISTORY_FILE = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "results"
    / "scan_history.json"
)


def save_scan_history(scan_data, history_path=None):
    """Save a forensic scan result to local JSON history."""

    if not isinstance(scan_data, dict):
        raise ValueError("Scan data must be a dictionary.")

    file_path = Path(history_path or DEFAULT_HISTORY_FILE)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    history = load_scan_history(file_path)

    record = {
        "saved_at": datetime.now(timezone.utc).isoformat(),
        "scan_data": scan_data
    }

    history.append(record)

    temporary_path = file_path.with_suffix(
        file_path.suffix + ".tmp"
    )

    try:
        temporary_path.write_text(
            json.dumps(history, indent=4),
            encoding="utf-8"
        )
        temporary_path.replace(file_path)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()

    return record


def load_scan_history(history_path=None):
    """Load previously saved forensic scan results."""

    file_path = Path(history_path or DEFAULT_HISTORY_FILE)

    if not file_path.exists():
        return []

    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))

        if not isinstance(data, list):
            raise ValueError("History file must contain a JSON list.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid scan history JSON: {error}"
        ) from error


def clear_scan_history(history_path=None):
    """Clear saved scan history."""

    file_path = Path(history_path or DEFAULT_HISTORY_FILE)

    if file_path.exists():
        file_path.unlink()

    return True
