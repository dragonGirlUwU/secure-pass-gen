"""Export generated passwords to common text formats."""

import csv
import io
import json

from entropy import entropy_report


def records_from_passwords(passwords, include_entropy=False):
    """Convert password values into serializable export records."""
    records = []
    for index, password in enumerate(passwords, start=1):
        record = {"index": index, "password": password}
        if include_entropy:
            record["entropy"] = entropy_report(password)
        records.append(record)
    return records


def export_json(passwords, include_entropy=False, indent=2):
    """Serialize passwords as readable JSON text."""
    records = records_from_passwords(passwords, include_entropy)
    return json.dumps(records, ensure_ascii=False, indent=indent)


def export_csv(passwords, include_entropy=False):
    """Serialize passwords as CSV with a predictable header."""
    records = records_from_passwords(passwords, include_entropy)
    output = io.StringIO(newline="")
    fields = ["index", "password"]
    if include_entropy:
        fields.append("entropy_bits")
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for record in records:
        row = {"index": record["index"], "password": record["password"]}
        if include_entropy:
            row["entropy_bits"] = record["entropy"]["bits"]
        writer.writerow(row)
    return output.getvalue()


def export_lines(passwords, numbered=False):
    """Serialize passwords as plain text, one value per line."""
    if numbered:
        return "\n".join(f"{index}. {value}" for index, value in enumerate(passwords, 1))
    return "\n".join(passwords)


def export_passwords(passwords, fmt="text", include_entropy=False):
    """Dispatch an export request to the selected output format."""
    normalized = fmt.lower().strip()
    if normalized == "json":
        return export_json(passwords, include_entropy)
    if normalized == "csv":
        return export_csv(passwords, include_entropy)
    if normalized in {"text", "txt", "plain"}:
        return export_lines(passwords)
    raise ValueError(f"Unsupported export format: {fmt}")
