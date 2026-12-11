# LogSentry — Login Log Analyzer

A beginner-friendly Python command-line project that reads **generated sample authentication logs**, extracts login details, and summarizes successful, failed, and malformed records.

## Important legal and ethical note

**Scanning or attacking systems you do not own or have written permission to test is illegal. This project uses only generated sample logs.** Do not use this project to access, collect, or analyze someone else's private login data without clear authorization.

## Project files

- `sample_auth.log` — 60 generated, valid sample login records plus 3 intentionally malformed test lines.
- `logsentry.py` — reads the log file line by line, extracts fields using Python regular expressions with named groups, stores parsed records as dictionaries, and prints a summary.

## Requirements

- Python 3 (no third-party packages required)

## Run on a computer

Open a terminal in this folder and run:

```bash
python logsentry.py
```

If your system uses `python3`:

```bash
python3 logsentry.py
```

You can also pass another log filename:

```bash
python logsentry.py another_file.log
```

## Run on Android using Termux

1. Install Termux from a trusted source such as F-Droid or the official Termux GitHub releases.
2. Open Termux and run:

```bash
pkg update
pkg install python git
git clone https://github.com/YOUR-USERNAME/LogSentry.git
cd LogSentry
python logsentry.py
```

Replace `YOUR-USERNAME` with your GitHub username after publishing the repository.

## Expected summary

The included sample file contains:

- Total lines: 63
- Valid records: 60
- Successful logins: 35
- Failed logins: 25
- Malformed lines: 3

The program prints every input line, shows extracted fields for valid lines, skips malformed lines without crashing, and reports the counts.

## How it works

1. `with open(...) as f` opens the file safely and closes it automatically.
2. A `for` loop reads one line at a time.
3. `re.compile()` defines a regular expression with named groups: `timestamp`, `username`, `ip`, and `status`.
4. `match.groupdict()` converts the matched fields into a dictionary.
5. Parsed dictionaries are stored in a list.
6. The summary counts `SUCCESS`, `FAILED`, and malformed lines.

## Publish on GitHub

Create a **public repository** named `LogSentry` on GitHub. Do not initialize it with a README if you are uploading this folder as-is. Then, from this project folder, run:

```bash
git init
git add README.md logsentry.py sample_auth.log
git commit -m "Add LogSentry login log analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/LogSentry.git
git push -u origin main
```

This is a command-line tool, not a website, so GitHub Pages is not needed. GitHub is the simplest place to publish the source code and sample log. You can then clone the same project on your phone or any computer with Git and Python.
