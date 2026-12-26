# Python Log Analyzer

A beginner Python automation project that reads application logs,
counts severity levels, and generates a JSON report.

## Features

- Counts INFO, WARNING, and ERROR entries.
- Displays the results in the terminal.
- Exports the counts to a JSON file.
- Handles missing log files.

## Requirements

- Python 3
- No third-party packages required.

## How to Run

1. Open the project folder in a terminal.
2. Ensure `server.log` is present.
3. Run:

```powershell
python analyzer.py
```

## Example Output

```text
Log Analysis Report
----------
INFO: 3
ERROR: 2
WARNING: 1
```

## Files

- `analyzer.py`: Main Python script.
- `server.log`: Sample application logs.
- `report.json`: Generated JSON report.

## Limitations

- Expects log entries to begin with uppercase severity labels.
- Processes one log file at a time.