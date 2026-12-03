## Day 21 — Shell Scripting Cheat Sheet

A practical Bash reference built during **Day 21 of #90DaysOfDevOps**. Targets Bash 4+ on Linux/WSL; most examples also work in Git Bash. For POSIX-only environments use `#!/bin/sh` and skip bashisms (`[[ ]]`, arrays, `local`, `mapfile`, process substitution).

**Jump to:** [Quick reference](#quick-reference) · [Basics](#1-basics) · [Conditionals](#2-operators-and-conditionals) · [Loops](#3-loops) · [Functions](#4-functions) · [Text processing](#5-text-processing) · [Redirection](#6-redirection-pipes-and-substitution) · [One-liners](#7-one-liners) · [Error handling](#8-error-handling-and-debugging) · [Template](#9-starter-template) · [Gotchas](#10-common-gotchas)

### Quick Reference

| Topic | Syntax | Example |
|-------|--------|---------|
| Variable | `VAR="value"` | `NAME="DevOps"` |
| Expansion | `"${VAR}"`, `"${VAR:-default}"` | `echo "${NAME}s"` |
| Argument | `$1`, `$#`, `"$@"` | `./script.sh arg1 arg2` |
| Exit status | `$?`, `exit N` | `cmd; echo "$?"` |
| If | `if [[ cond ]]; then` | `if [[ -f file ]]; then` |
| String test | `[ "$a" = "$b" ]` | `[[ $f == *.log ]]` |
| Integer test | `[ "$n" -gt 5 ]` | `(( n > 5 ))` |
| File test | `[[ -f path ]]` | `[[ -d /tmp && -w /tmp ]]` |
| For loop | `for x in list; do` | `for i in {1..3}; do` |
| While loop | `while cond; do` | `while read -r line; do` |
| Function | `name() { ...; }` | `greet() { echo "Hi $1"; }` |
| Case | `case $x in ... esac` | `case $1 in start) ... ;; esac` |
| Array | `arr=(a b c)` | `echo "${arr[0]}"` |
| Grep | `grep pattern file` | `grep -in "error" app.log` |
| Awk | `awk '{print $1}' file` | `awk -F: '{print $1}' /etc/passwd` |
| Sed | `sed 's/old/new/g' file` | `sed -i.bak 's/foo/bar/g' file` |
| Cut | `cut -d: -f1 file` | `cut -d, -f2 data.csv` |
| Sort | `sort -rn file` | `sort -u names.txt` |
| Uniq | `uniq -c file` | `sort data.txt \| uniq -c` |
| Tr | `tr 'a-z' 'A-Z'` | `tr -d '\r' < win.txt` |
| Wc | `wc -l file` | `wc -l *.log` |
| Head/Tail | `tail -n 20 file` | `tail -F app.log` |
| Redirection | `cmd > out 2>&1` | `cmd &> out` |
| Pipe | `cmd1 \| cmd2` | `grep ERROR app.log \| wc -l` |
| Strict mode | `set -euo pipefail` | `set -Eeuo pipefail` |
| Cleanup | `trap cleanup EXIT` | `trap 'rm -rf "$tmp"' EXIT` |

---

### 1. Basics

#### 1.1 Shebang

`#!/usr/bin/env bash` tells the kernel to run the file with `bash` found on `PATH`. `#!/bin/bash` hardcodes the path; both work on most Linux systems.

#### 1.2 Running a script

`sh script.sh` may fail on bash-only syntax even if the shebang says bash, because you overrode the interpreter.

#### 1.3 Comments

There are no block comments; prefix each line with `#`.

#### 1.4 Variables and quoting

| Form | Meaning |
|------|---------|
| `VAR="x"` | Assign (no spaces around `=`) |
| `"$VAR"` | Expand safely; preserves spaces and prevents globbing |
| `'$VAR'` | Literal, no expansion |
| `"${VAR}s"` | Braces needed when text follows the variable |
| `VAR=x command` | Set for that one command only |

#### 1.5 Parameter expansion

| Syntax | Result |
|--------|--------|
| `${VAR:-default}` | `default` if `VAR` is unset or empty |
| `${VAR:=default}` | Assign and return `default` if unset/empty |
| `${VAR:?message}` | Exit with `message` if unset/empty |
| `${VAR:+alternate}` | `alternate` if `VAR` is set and non-empty |
| `${#VAR}` | Length in characters |
| `${VAR:0:5}` | Substring: 5 chars from offset 0 |
| `${VAR#prefix}` / `${VAR##prefix}` | Remove shortest / longest prefix |
| `${VAR%suffix}` / `${VAR%%suffix}` | Remove shortest / longest suffix |
| `${VAR/old/new}` / `${VAR//old/new}` | Replace first / all occurrences |
| `${VAR^^}` / `${VAR,,}` | Uppercase / lowercase (Bash 4+) |

#### 1.6 Arrays

Use `"${arr[@]}"`, never `$arr` (which is only element 0). Associative arrays (Bash 4+):

#### 1.7 Reading input

`read` flags: `-r` raw, `-p` prompt, `-s` silent, `-t 5` timeout, `-n 1` one char, `-a arr` into array.

#### 1.8 Command-line arguments

| Variable | Meaning |
|----------|---------|
| `$0` | Script name/path |
| `$1`, `$2`, ... | Positional arguments; use `${10}` after 9 |
| `$#` | Number of arguments |
| `"$@"` | All arguments as separate quoted words (preferred) |
| `"$*"` | All arguments joined into one string (rarely what you want) |
| `$?` | Exit status of the last command |
| `$$` | PID of the current shell |
| `$!` | PID of the last background command |

`getopts` for flags:

---

### 2. Operators and Conditionals

#### 2.1 `[ ]` vs `[[ ]]` vs `(( ))`

Inside `[ ]`, `<` and `>` compare strings lexicographically (and unquoted they act as shell redirections), never numbers. Use `-lt`/`-gt` or `(( ))` for numeric comparisons.

#### 2.2 String comparisons

| Operator | True when |
|----------|-----------|
| `=`, `==` | Strings equal (`==` is bash-only) |
| `!=` | Strings differ |
| `-z "$s"` | String is empty |
| `-n "$s"` | String is non-empty |

#### 2.3 Integer comparisons

#### 2.4 File tests

#### 2.5 if / elif / else

#### 2.6 Logical operators

`cmd1 && cmd2 || cmd3` is not a safe ternary: `cmd3` also runs when `cmd2` fails. Use `if/else` when it matters.

#### 2.7 case

Patterns are glob-style. `;;` ends a branch; Bash also supports `;&` (fall through) and `;;&` (keep matching).

---

### 3. Loops

#### 3.1 for: list, brace, and C-style

#### 3.2 while and until

#### 3.3 break and continue

`break 2` / `continue 2` act on an outer loop.

#### 3.4 Looping over files

Without `nullglob`, guard with `[ -e "$file" ] || continue` so a non-matching glob does not loop once with the literal `*.log`.

#### 3.5 Looping over command output

Avoid the pipe when the loop must update variables (the pipe runs the loop in a subshell):

Null-safe filenames from `find`:

`mapfile -t lines < file.txt` reads a whole file into an array in one go.

#### 3.6 Looping over script arguments

---

### 4. Functions

#### 4.1 Defining and calling

`function greet { ...; }` also works, but `name() { ...; }` is standard.

#### 4.2 Arguments inside functions

`$1`, `$2`, `$#`, and `"$@"` inside a function refer to the function's arguments, not the script's.

#### 4.3 return vs echo

`return` sets the function's exit status (0-255). To return data, `echo` it and capture with `$()`.

#### 4.4 local variables

Declare `local` separately from `local x=$(cmd)`: the assignment form masks the command's exit status under `set -e`.

#### 4.5 Reusable helpers

---

### 5. Text Processing

#### 5.1 grep

Also useful: `-w` whole word, `-E` extended regex, `-F` fixed string, `--exclude-dir=.git`.

#### 5.2 awk

`NR` = line number, `NF` = field count, `$NF` = last field, `FILENAME` = current file.

#### 5.3 sed

BSD/macOS `sed` requires an argument after `-i`: `sed -i '' 's/foo/bar/' file`. Always preview without `-i` first.

#### 5.4 cut

`cut` splits on a single delimiter; for arbitrary whitespace use `awk`.

#### 5.5 sort

Use `LC_ALL=C sort` in scripts for consistent byte ordering.

#### 5.6 uniq

`uniq` only compares adjacent lines, so `sort` first.

#### 5.7 tr

`-d` delete, `-s` squeeze, `-c` complement.

#### 5.8 wc

#### 5.9 head and tail

#### 5.10 find and xargs

`-print` first, then replace it with `-delete` when the list looks right. `-print0` + `xargs -0` handles spaces and newlines in filenames.

---

### 6. Redirection, Pipes, and Substitution

| Syntax | Meaning |
|--------|---------|
| `cmd > file` | stdout to file, truncate |
| `cmd >> file` | stdout to file, append |
| `cmd 2> file` | stderr to file |
| `cmd 2>&1` | stderr to where stdout goes |
| `cmd &> file` | stdout + stderr to file (Bash) |
| `cmd < file` | stdin from file |
| `cmd1 \| cmd2` | stdout of `cmd1` to stdin of `cmd2` |
| `cmd1 \|& cmd2` | stdout + stderr piped (Bash) |
| `cmd \| tee file` | write to file and stdout |
| `cmd \| tee -a file` | same, append |
| `$(cmd)` | command substitution |
| `<(cmd)` | process substitution (Bash) |
| `<<< "text"` | here-string (Bash) |

A pipeline's exit status is the status of its last command unless `set -o pipefail` is enabled.

---

### 7. One-Liners

---

### 8. Error Handling and Debugging

#### 8.1 Exit codes

`$?` is overwritten by every command; capture it immediately. In pipelines, use `${PIPESTATUS[@]}`:

#### 8.2 Strict mode

`set -e` does not trigger for commands in `if`/`while`/`until` conditions, `&&`/`||` lists, or after `!`. Use `${VAR:-}` for optional variables under `set -u`.

#### 8.3 Trace and syntax check

#### 8.4 trap and cleanup

`EXIT` runs on normal exit and on `exit N`. Trap `INT`/`TERM` to `exit 130`/`exit 143` so cleanup still runs exactly once. `trap -p` lists active traps; `trap - EXIT` removes one. `SIGKILL` cannot be trapped.

#### 8.5 Fail fast with a message

---

### 9. Starter Template

Why this shape: strict mode fails fast, `trap` guarantees cleanup, `main "$@"` preserves arguments, and `local` keeps function state contained.

---

### 10. Common Gotchas

| Symptom | Cause | Fix |
|---------|-------|-----|
| `command not found` on assignment | Spaces around `=` | `VAR="value"`, not `VAR = value` |
| `unary operator expected` / `too many arguments` | Unquoted empty variable in `[ ]` | Quote: `[ "$v" = x ]` or use `[[ ]]` |
| `integer expression expected` | String/empty value used with `-eq` | Validate it or use `[[ $n =~ ^[0-9]+$ ]]` |
| `Permission denied` on `./script.sh` | Missing execute bit | `chmod +x script.sh` or `bash script.sh` |
| Script hides failure in a pipe | Only last command's status is checked | `set -o pipefail`, then inspect `PIPESTATUS` |
| Variables lost after `cmd \| while read` | Pipe runs the loop in a subshell | `done < file` or `done < <(cmd)` |
| `for f in *.log` loops once with `*.log` | Glob matched nothing | `shopt -s nullglob` or `[ -e "$f" ] \|\| continue` |
| `set -e` ignores a failed assignment | `local x=$(cmd)` masks the status | `local x; x=$(cmd)` |
| `((i++))` kills the script | Post-increment returns 1 when old value is 0 | Use `((++i))` or `i=$((i + 1))` |
| `uniq -c` counts are wrong | `uniq` only sees adjacent duplicates | `sort file \| uniq -c` |
| `xargs` breaks on spaces | Whitespace-delimited input | `find ... -print0 \| xargs -0` |
| `read` removes backslashes | Missing `-r` | `read -r line` |
| `sed -i` fails on macOS | BSD `sed` needs a backup argument | `sed -i '' 's/a/b/' file` |
| `$?` is always 0 | Captured after another command (e.g. `echo`) | Capture immediately: `status=$?` |
| stderr is not in the file | Redirect order: `cmd 2>&1 > file` sends stderr to the terminal | `cmd > file 2>&1` |
| Cleanup ran twice or script kept running after Ctrl-C | `trap cleanup EXIT INT TERM` handles the signal without exiting | Keep cleanup on `EXIT`; trap signals with `exit 130`/`exit 143` |
| `find -delete` removed too much | Wrong path/age expression | Always run with `-print` first |

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-22-introduction-to-git-your-first-repository"></a>
