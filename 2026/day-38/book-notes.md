## Day 38 — YAML Basics

**Task**

- Task 1: Key-Value Pairs — `person.yaml` with `name`, `role`, `experience_years`, `learning` (boolean); `cat` check, no tabs
- Task 2: Lists — add `tools` (5-item block list) and `hobbies` (inline `[item1, item2]`); write the two list styles
- Task 3: Nested Objects — `server.yaml` with nested `server` (`name`, `ip`, `port`) and `database` (`host`, `name`, `credentials` → `user`, `password`); tab experiment
- Task 4: Multi-line Strings — `startup_script` with `|` (literal) and `>` (folded); write when to use each
- Task 5: Validate Your YAML — install yamllint or online validator; validate both; break indentation, record error, fix, re-validate
- Task 6: Spot the Difference — diagnose why Block 2 is broken vs Block 1
- Documentation: include both YAML files + 3 key learnings

![person.yaml](images/01-person-cat.png)

*Figure 38.1 — person.yaml*

### Solution

#### Task 1: Key-Value Pairs

Scalars are plain `key: value` lines — note the **space after the colon**. `true` is a boolean; `"true"` would be a string. Leading `---` is the document-start marker (yamllint's default config warns without it). Companion file `person.yaml` in this folder:

How it parses (verify yourself):

| Key | YAML type | Gotcha |
|---|---|---|
| `name`, `role` | string | quote if value contains `: `, ` #`, or starts with `*`, `&`, `!` |
| `experience_years: 1` | integer | `01` or large IDs may need quotes |
| `learning: true` | boolean | `True/true/yes/on` all parse as bool — quote `"on"` if you mean the word |

**WHY it matters for DevOps:** every CI workflow, Compose file, and K8s manifest is key-value YAML. Typing rules (`true` vs `"true"`, `1.10` → `1.1`) cause real pipeline bugs.

#### Task 2: Lists

Two ways to write a list in YAML:

1. **Block sequence** — each item on its own line starting with `- `, same indentation.
2. **Flow sequence** — inline with square brackets: `[item1, item2]`.

Companion `person.yaml` additions:

Both parse to the same structure:

Style rule: block style for long/important lists (readable diffs), flow style for short ones. Dictionaries have a flow form too (`{a: 1, b: 2}`) — common in GitHub Actions `with:` blocks.

![safe_load parse check](images/02-parse-check.png)

*Figure 38.2 — safe_load parse check*

**WHY it matters:** `steps:` in Actions and `services:` children are block sequences; matrix axes and port lists often use flow style. Recognizing both makes any workflow readable.

#### Task 3: Nested Objects

Each nesting level = 2 more spaces. A key whose value is indented beneath it becomes a nested map. Companion `server.yaml`:

Parsed shape: `database.credentials.user` is three levels deep. `port: 8080` is an integer; `ip: 10.0.1.25` stays a string (not a valid number). Access path check:

**Tab experiment:** replace the two spaces before `name:` under `server:` with a tab, then validate:

PyYAML agrees: `yaml.scanner.ScannerError: found character '\t' that cannot start any token`. YAML forbids tabs anywhere in indentation — spaces only. Set your editor to insert spaces, width 2. Detect tabs with `grep -Pn '\t' *.yaml`.

![literal vs folded repr](images/04-multiline-repr.png)

*Figure 38.3 — literal vs folded repr*

**WHY it matters:** K8s manifests nest 5+ levels (`spec.template.spec.containers[0].env`). One tab or one-space drift silently re-parents a key.

#### Task 4: Multi-line Strings

`|` (literal block) preserves every newline. `>` (folded block) joins lines into spaces. Same map can't hold two `startup_script` keys, so the folded variant lives under `startup_script_folded`. Companion `server.yaml` additions:

Proof after parsing:

When to use which:

| Style | Keeps newlines? | Use for |
|---|---|---|
| `\|` literal | yes | shell scripts, PEM keys, `known_hosts`, embedded configs, code |
| `>` folded | no (folds to spaces) | descriptions, long prose, commit-style messages |
| `\|-` / `>-` | strip final newline | exact-output comparisons, command substitution |
| `\|+` / `>+` | keep trailing blank lines | files where trailing newlines matter |

**WHY it matters:** Actions `run: |` blocks and K8s ConfigMap data use literal blocks daily; folded blocks keep long `description:` fields readable.

#### Task 5: Validate Your YAML

Install + run yamllint:

Intentionally break indentation (tab at start of line 2 in `person.yaml` copy) and validate:

![tab syntax error](images/03-tab-error.png)

*Figure 38.4 — tab syntax error*

Missing `---` is only a warning — fix it anyway for clean default config:

Fix the tab back to two spaces, re-run `yamllint person.yaml server.yaml` → exit 0, no output.

No-yamllint fallback (pure Python parse check, no style rules):

**WHY it matters:** validating before `git push` catches the tab/indent errors that otherwise fail CI with cryptic line-number messages.

![yamllint clean run](images/05-yamllint-clean.png)

*Figure 38.5 — yamllint clean run*

#### Task 6: Spot the Difference

What's wrong with Block 2: the two `-` items sit at **different indentation levels** — `- docker` flush with `tools:`, `- kubernetes` two spaces deeper. This does **not** always fail loudly. PyYAML parses it successfully but wrong:

`tools` becomes a **one-item list** with the merged string `docker - kubernetes` — the indented line is treated as a continuation of the plain scalar. yamllint does flag the structure:

Fix: every `-` of one sequence at the same column, two spaces under the parent key:

Lesson: "it parsed without an error" ≠ correct YAML. Check the resulting data structure, not just the exit code.

![broken block merged into one item](images/06-block2-merge.png)

*Figure 38.6 — broken block merged into one item*

**WHY it matters:** this silent-merge class of bug hits `steps:` and env lists in Actions — a mis-indented step joins the previous string instead of running.

### Verification

- `nano person.yaml` shows `name`, `role`, `experience_years`, `learning: true` with spaces-only indent — run `grep -Pn '\t' person.yaml` (expect nothing)
- `tools` is a 5-item block list, `hobbies` inline flow list; Python `type()` check shows both as `list`
- `server.yaml` has nested `server` + `database.credentials` keys; `d['database']['credentials']['user']` prints `appuser`
- `repr()` of `startup_script` contains `\n` newlines; folded version has none inside — run both prints
- Tab experiment reproduces `found character '\t' that cannot start any token`; removing the tab makes `yamllint` pass
- `yamllint person.yaml server.yaml` exits 0 with no output (clean default style)
- Block 2 explained as merged scalar `['docker - kubernetes']`, not just "it errors" — parser output captured
- 3 key learnings written (see Key Learnings)

### Key Learnings

- YAML structure is indentation: spaces only, 2 per level, every item of one list at the same column — a tab anywhere in indent is a syntax error
- Lists have two styles — block (`- item`) and flow (`[a, b]`) — parsing identically; same for maps (`{a: 1}`)
- `|` preserves newlines (scripts, keys, configs), `>` folds them (prose); `|-`/`>-` strip the trailing newline
- Plain scalars auto-type: `true` is bool, `"true"` is string, `8080` int, `1.10` → float `1.1` — quote version-like/ID-like values
- Mis-indentation can silently merge items into strings, so validate structure with a parser/yamllint, not just "no error"
- `#` needs a preceding space (or quotes) to be literal; values with `: `, ` #`, or leading specials must be quoted
- `---` silences document-start warnings and is the CI convention
- yamllint belongs in pre-commit/CI because every pipeline and K8s manifest is YAML

### Troubleshooting / Gotchas

- `found character '\t' that cannot start any token` — tab in indentation. Cause: editor tabs. Fix: `grep -Pn '\t' file.yaml`, replace with spaces, set editor to spaces-2
- List silently becomes one joined string (`docker - kubernetes`) — items at mixed indent. Cause: `-` columns differ. Fix: align every `-` under the parent key
- `version: 1.10` parses as `1.1` float — unquoted dotted numbers. Cause: YAML float typing. Fix: `version: "1.10"`
- `message: Error: failed` invalid — colon+space inside plain scalar. Cause: `": "` ends the key. Fix: quote — `message: "Error: failed"`
- `password: p #ss` becomes `p` + comment — ` #` starts comments. Cause: unquoted hash. Fix: `password: "p #ss"` (no-space `p#ss` is fine unquoted)
- yamllint `line-length` (max 80) failures on long lines — default rule. Cause: long URLs/commands. Fix: wrap with `>` blocks or tune `.yamllint` config
- Duplicate keys keep last value silently — `key-duplicates` rule exists for this. Cause: copy-paste. Fix: heed yamllint's reported column
- Empty `key:` parses as `None`, not `""` — implicit null. Cause: expecting empty string. Fix: `key: ""` when empty-string semantics needed

**Code for this day:** [`person.yaml`](code/person.yaml), [`server.yaml`](code/server.yaml)


---


<a id="day-39-what-is-ci-cd"></a>
