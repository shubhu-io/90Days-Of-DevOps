## Day 20 — Bash Scripting Challenge: Log Analyzer and Report Generator

Open a WSL terminal and move into the day folder. The path contains spaces, so
keep it quoted.

![Scripts folder](images/10-scripts-folder.png)

*Figure 20.1 — Scripts folder*

If you are in Windows PowerShell instead of WSL, the `/mnt/d/...` path will not
work. Open Ubuntu from the Start menu, or run the scripts through `bash`:

Check that the provided generator and challenge file are present:

If `nano` is missing, install it once:

In `nano`, save with `Ctrl+O`, press `Enter`, then exit with `Ctrl+X`.

![Generate the sample log](images/01-generate-sample-log.png)

*Figure 20.2 — Generate the sample log*

#### 1. Generate the sample log

Remove any old log, fix Windows line endings, then run the generator:

![Create input_valid.sh](images/02-create-input-valid.png)

*Figure 20.3 — Create input_valid.sh*

#### 2. Create and run the input validation script

Paste:

Execute:

#### 3. Create and run the error count script

Paste:

Execute:

#### 4. Create and run the critical events script

Paste:

Execute:

#### 5. Create and run the top errors script

Paste:

Execute:

#### 6. Create and run the full report script

Paste:

Execute from the day-20 root so the report is written beside the scripts:

#### 7. Read the generated report

#### 8. Optional: archive a processed log

Use a copy so the fixture stays in place.

### Task 1: Input and Validation

[`scripts/input_valid.sh`](code/scripts/input_valid.sh) accepts one log path and fails
fast when the argument is missing or the file does not exist.

![Create error_count.sh](images/03-create-error-count.png)

*Figure 20.4 — Create error_count.sh*

Failure paths:

### Task 2: Error Count

[`scripts/error_count.sh`](code/scripts/error_count.sh) counts lines matching either
`ERROR` or `Failed`.

`grep -Ec` handles the alternation in one pass, and `|| true` keeps the script
alive when a clean log has zero matches.

![Inspect input_valid.sh and error_count.sh](images/07-view-scripts.png)

*Figure 20.5 — Inspect input_valid.sh and error_count.sh*

### Task 3: Critical Events

[`scripts/critical.sh`](code/scripts/critical.sh) prints every `CRITICAL` line with its
line number in the required `Line N:` format.

![Create critical.sh](images/04-create-critical.png)

*Figure 20.6 — Create critical.sh*

The fixture contains 35 critical events in total.

### Task 4: Top Error Messages

[`scripts/top_error.sh`](code/scripts/top_error.sh) normalizes each `ERROR` line,
counts duplicates, and keeps the top five.

The timestamp, `[LEVEL]` tag, and trailing `- $RANDOM` suffix must be stripped
before `sort | uniq -c`; otherwise every line is unique and every count is `1`.
The pipeline is always `sort | uniq -c | sort -rn | head -5`.

![Run critical.sh](images/08-run-critical.png)

*Figure 20.7 — Run critical.sh*

### Task 5: Summary Report

[`scripts/log_analyzer_report.sh`](code/scripts/log_analyzer_report.sh) runs the full
analysis and writes a dated report.

Generated report: [`log_report_2026-10-23.txt`](output/log_report_2026-10-23.txt)

![Create top_error.sh](images/05-create-top-error.png)

*Figure 20.8 — Create top_error.sh*

The report includes all six required fields: date, file name, total lines, total
error count, top five errors, and critical events with line numbers.

### Task 6 (Optional): Archive Processed Logs

Pass `--archive` to move the analyzed log into `archive/` after the report is
written.

![Run top_error.sh](images/09-run-top-error.png)

*Figure 20.9 — Run top_error.sh*

The archive step runs after the report, and a repeated filename gets a timestamp
suffix instead of overwriting an earlier log.

![Create log_analyzer_report.sh](images/06-create-report.png)

*Figure 20.10 — Create log_analyzer_report.sh*

### What I Learned

- How to validate user input in Bash scripts before doing any work.
- How to make a script executable with `chmod +x` and run it with `./`.
- How to search and filter log files with `grep` and `grep -E`.
- How to count and rank repeated messages with `sort`, `uniq -c`, and `head`.
- How to extract structured fields from log lines with `awk` and `sed`.
- How to generate a dated report and archive processed logs for repeatable runs.
- How to build a workflow as small, testable scripts instead of one large script.

**Code for this day:** [`sample_logs_generator.sh`](code/sample_logs_generator.sh), [`scripts/critical.sh`](code/scripts/critical.sh), [`scripts/error_count.sh`](code/scripts/error_count.sh), [`scripts/input_valid.sh`](code/scripts/input_valid.sh), [`scripts/log_analyzer_report.sh`](code/scripts/log_analyzer_report.sh), [`scripts/top_error.sh`](code/scripts/top_error.sh)

**Output for this day:** [`log_report_2026-10-23.txt`](output/log_report_2026-10-23.txt), [`sample_log.log`](output/sample_log.log)


---


<a id="day-21-shell-scripting-cheat-sheet"></a>
