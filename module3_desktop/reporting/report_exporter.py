
import csv
import json
from pathlib import Path


def export_scan_report(report_data, output_path, file_format="json"):
    """
    Export forensic scan results to JSON or CSV.

    Expected report structure:
    {
        "metadata": {"model_name": "example-model"},
        "findings": [
            {"category": "activation", "severity": "high"}
        ]
    }
    """
    if not isinstance(report_data, dict):
        raise ValueError("Report data must be a dictionary.")

    output_path = Path(output_path).expanduser()
    file_format = file_format.strip().lower()

    if file_format not in ("json", "csv"):
        raise ValueError("Supported formats are JSON and CSV.")

    if file_format == "json":
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4, ensure_ascii=False)

        return str(output_path.resolve())

    findings = report_data.get("findings")

    if not isinstance(findings, list):
        raise ValueError("CSV export requires a findings list.")

    if not all(isinstance(item, dict) for item in findings):
        raise ValueError("Every finding must be a dictionary.")

    metadata = report_data.get("metadata", {})

    if not isinstance(metadata, dict):
        raise ValueError("Report metadata must be a dictionary.")

    rows = []

    for finding in findings:
        row = {
            f"metadata_{key}": value
            for key, value in metadata.items()
        }
        row.update(finding)
        rows.append(row)

    fieldnames = sorted({
        key
        for row in rows
        for key in row
    })

    if not fieldnames:
        fieldnames = ["finding"]

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore",
        )
        writer.writeheader()

        for row in rows:
            safe_row = {
                key: (
                    json.dumps(value, ensure_ascii=False)
                    if isinstance(value, (dict, list))
                    else value
                )
                for key, value in row.items()
            }
            writer.writerow(safe_row)

    return str(output_path.resolve())
