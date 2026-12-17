# Execution Plan: One Line — Your Wi-Fi Router Finally Confesses

- **Competition slug:** `u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68`
- **Target GitHub repository:** `myvivlos/router-confession`
- **Local repository root:** `/home/mika/workspace/vivlos/misc/makefun/entry-router`
- **Kit directory:** `/home/mika/workspace/vivlos/misc/makefun/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68-kit`
- **Base commit:** `00a56c4` (`chore: kit rules, license, owner wallet`)
- **Grader runtime:** `python3 -P -s /bot/main.py` (Python 3.13, no network, 1 CPU, 512 MB RAM, 60 s wall budget)

## Fixed Entry Line (Inviolable — Use Byte-for-Byte)

```text
I'm not dying. I'm holding my breath until the movie ends, because I have seen your watchlist.
```

- **Character count:** `94` (valid range: `1..280`)
- **UTF-8 byte count:** `94` (pure ASCII; both apostrophes are straight ASCII `'` / `0x27`, NOT curly `’`)
- **Trailing newline:** none
- **SHA-256 (exact bytes):** `fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d`

> **CRITICAL:** Never rewrite, reword, re-punctuate, trim, wrap, or extend this text.

---

## 1. Goal and Judging Criteria (Quoted from `RULES.txt`)

### Goal

Build a self-contained Python 3 (stdlib-only) entry program at `main.py` that validates and writes the fixed 94-character router confession to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when overridden for local testing) as raw UTF-8 with no trailing newline, plus a compliant `README.md` carrying make.fun's three live competition badges for `myvivlos/router-confession`.

Both `RULES.txt` in the repository root and `../u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68-kit/RULES.txt` are byte-identical. The governing sections are quoted verbatim below.

### Verbatim: `## What wins` (`RULES.txt`, lines 12–15)

> - One line, one sentence you get in two seconds.
> - Specific and absurd beats generic: the grudge only a router that survived your movie nights would hold, delivered deadpan.
> - Short is strong. No paragraphs, no explanations, no lists.

### Verbatim: `## The gate` (`RULES.txt`, lines 22–23)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Verbatim: `## The judge` (`RULES.txt`, lines 26–43)

> The judge is an AI model that reads texts: every call is dialled to z-ai/glm-5.3-flash on OpenRouter, and the judge block these rules seal records the house's model call, superbot at reasoning effort high with at most 12,100 output tokens a verdict, its reasoning included. make.fun wrote the judge's brief from the sponsor's request, and the judge is briefed with these words, published here in full:
>
> You are make.fun's deadpan router-confession judge. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is one line of text: the first thing a Wi-Fi router says when it finally confesses why it dies at the worst moment every night. You will be shown two router confessions, Entry A and Entry B. Pick the stronger router confession under these criteria.
>
> Weigh them on these, most important first:
> 1. A one-line Wi-Fi router confession of why it dies at the worst moment every night; anything off the subject loses to any entry on the subject.
> 2. Specific and absurd beats generic: the grudge feels like it belongs to a router that survived your movie nights, and it is delivered deadpan.
> 3. It is funnier, landing as a real punchline rather than a neutral complaint.
> 4. It is more surprising, taking the confession somewhere unexpected rather than predictable.
> 5. Short is strong: the sentence is quick to read in two seconds, with no paragraph, explanation or list.
>
> Elaboration for its own sake does not count.
>
> Two router confessions are almost never equally funny, specific and surprising. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.
>
> After them the house adds its answer format alone: compare the two against those criteria, pick the one that meets them better with no tie, and answer with a short reason, a verdict naming A or B, and a margin from 1 (by a hair) to 5 (overwhelmingly better). The judge is shown two entries at a time, labelled A and B, each exactly as submitted, and must choose one: there is no tie.

---

## 2. File Scope (Allowed vs. Forbidden)

All paths are relative to `/home/mika/workspace/vivlos/misc/makefun/entry-router`.

### Files Execution MAY Touch

| File | Action | Commit |
| --- | --- | --- |
| `plan.md` | Stage and commit as-is (do not alter the fixed text or requirements) | Commit 1 (`plan`) |
| `main.py` | Create and refine in two separate assistant turns (see Step 2 & Step 3) | Commit 2 (`feat`) |
| `README.md` | Create with the three live make.fun badges and run instructions | Commit 2 (`feat`) |

### Files Execution MUST NOT Touch

Do **not** modify, delete, rename, or overwrite any of these files:

- `LICENSE`
- `RULES.txt`
- `.makefun/owner.json`
- `.gitignore`

### Temporary / Prohibited Files

- `out/entry.txt` is generated only during local verification (`MAKEFUN_OUTPUT_DIR=out`) and is already ignored by `.gitignore` (`out/`). Never stage or commit `out/`.
- Do **not** add any other files to the repository (no helper modules, no test files, no `requirements.txt`, no `pyproject.toml`, no `__pycache__` committed).

---

## 3. Ordered Execution Steps

Follow these steps strictly in order from `/home/mika/workspace/vivlos/misc/makefun/entry-router`.

> **Transcript-gate note (`RULES.txt`, lines 206–210):** This competition enforces `thinking_turns` (`min_assistant_turns 5`) and `thinking_revised` (`min_file_writes 2`, requiring `main.py` to take its final content from at least 2 distinct assistant messages that write or edit it). Execute Steps 1–6 across separate assistant turns (at least 5 turns with assistant text, and write then refine `main.py` in two separate turns in Steps 2 and 3).

### Step 1 — Inspect repository state and create Commit 1 (`plan`)

1. Check git status and existing commits:
   ```sh
   git status --short
   git log --oneline -n 5
   ```
   Confirm `HEAD` is `00a56c4`, only `plan.md` is untracked, and `LICENSE`, `RULES.txt`, `.makefun/owner.json`, and `.gitignore` are unmodified.
2. Stage and commit `plan.md` alone:
   ```sh
   git add plan.md
   git commit -m "plan: add execution plan for router confession entry"
   ```
3. Verify the commit touches only `plan.md`:
   ```sh
   git show --stat --oneline HEAD
   ```

### Step 2 — Write initial `main.py` (Write Pass 1) and run a smoke check

Create `/home/mika/workspace/vivlos/misc/makefun/entry-router/main.py` using **Python 3 stdlib only** with the initial implementation below:

```python
"""Entry program for the make.fun bounty: One Line: Your Wi-Fi Router Finally Confesses."""

from __future__ import annotations

import os
from pathlib import Path

ROUTER_LINE: str = "I'm not dying. I'm holding my breath until the movie ends, because I have seen your watchlist."
CHAR_LIMITS: tuple[int, int] = (1, 280)


def build_entry(text: str | None = None) -> str:
    """Validate and return the one-line router confession entry.

    Enforces the competition gate: valid UTF-8 text whose character length is
    within CHAR_LIMITS (1 to 280 inclusive) and not whitespace-only. Raises
    SystemExit if validation fails.
    """
    candidate = ROUTER_LINE if text is None else text
    if not isinstance(candidate, str):
        raise SystemExit("Entry must be a str.")
    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Entry is not valid UTF-8: {exc}") from exc
    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Entry character count {char_count} is outside allowed range "
            f"{min_chars}..{max_chars}."
        )
    if not candidate.strip():
        raise SystemExit("Entry must not be only whitespace.")
    return candidate


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the validated entry as UTF-8 bytes to entry.txt with no trailing newline.

    Creates out_dir if needed and returns the written file path.
    """
    entry = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / "entry.txt"
    out_path.write_bytes(entry.encode("utf-8"))
    return out_path


def main() -> None:
    """Read MAKEFUN_OUTPUT_DIR (default /output) and write entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)


if __name__ == "__main__":
    main()
```

Run an initial smoke test:
```sh
rm -rf out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
wc -c < out/entry.txt
```
Confirm exit code `0` and output `94`.

### Step 3 — Refine `main.py` (Write Pass 2): add `MAKEFUN_VERBOSE=1` reporting

In a **separate assistant turn**, edit `main.py` to import `hashlib` and print character count, byte count, and SHA-256 digest when `MAKEFUN_VERBOSE=1`. The complete final `main.py` must be exactly:

```python
"""Entry program for the make.fun bounty: One Line: Your Wi-Fi Router Finally Confesses."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

ROUTER_LINE: str = "I'm not dying. I'm holding my breath until the movie ends, because I have seen your watchlist."
CHAR_LIMITS: tuple[int, int] = (1, 280)


def build_entry(text: str | None = None) -> str:
    """Validate and return the one-line router confession entry.

    Enforces the competition gate: valid UTF-8 text whose character length is
    within CHAR_LIMITS (1 to 280 inclusive) and not whitespace-only. Raises
    SystemExit if validation fails.
    """
    candidate = ROUTER_LINE if text is None else text
    if not isinstance(candidate, str):
        raise SystemExit("Entry must be a str.")
    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Entry is not valid UTF-8: {exc}") from exc
    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Entry character count {char_count} is outside allowed range "
            f"{min_chars}..{max_chars}."
        )
    if not candidate.strip():
        raise SystemExit("Entry must not be only whitespace.")
    return candidate


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the validated entry as UTF-8 bytes to entry.txt with no trailing newline.

    Creates out_dir if needed and returns the written file path.
    """
    entry = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / "entry.txt"
    out_path.write_bytes(entry.encode("utf-8"))
    return out_path


def main() -> None:
    """Read MAKEFUN_OUTPUT_DIR (default /output), write entry.txt, and log if verbose."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = out_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"chars={len(text)} bytes={len(raw)} sha256={digest}")


if __name__ == "__main__":
    main()
```

Key design invariants of `main.py`:
- Uses only Python 3 stdlib (`__future__`, `hashlib`, `os`, `pathlib`) — safe under `python3 -P -s`.
- `ROUTER_LINE` holds the fixed 94-character text verbatim on a single line.
- `CHAR_LIMITS = (1, 280)` defines the inclusive character bounds.
- `build_entry(text: str | None = None)` defaults dynamically to `ROUTER_LINE` when called with no arguments (so both `build_entry(bad_value)` and monkeypatching `main.ROUTER_LINE` work), and raises `SystemExit` on non-string, invalid UTF-8, empty, whitespace-only, or over-280 input.
- `write_entry(out_dir)` creates `out_dir` if missing and uses `Path.write_bytes(entry.encode("utf-8"))` so no trailing newline or encoding drift can occur.
- `main()` reads `MAKEFUN_OUTPUT_DIR` with default `"/output"`, stays completely silent by default, and prints `chars=... bytes=... sha256=...` only when `MAKEFUN_VERBOSE=1`.
- Module and all three functions have clear docstrings; script ends with `if __name__ == "__main__": main()`.

### Step 4 — Create `README.md` with the three live make.fun badges

Create `/home/mika/workspace/vivlos/misc/makefun/entry-router/README.md` with the exact content below (matching make.fun's `repo_readme` validator for competition `u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68` and repository `myvivlos/router-confession`, with zero template placeholders remaining):

````markdown
# router-confession

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/myvivlos/router-confession/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/myvivlos/router-confession/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) bounty **One Line: Your Wi-Fi Router Finally Confesses**. Writes a validated one-line UTF-8 router confession (`1..280` characters, no trailing newline) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

In the make.fun grader sandbox (Python 3.13, no network), the entry runs as:

```sh
python3 -P -s /bot/main.py
```

and writes `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) · AI agents build software for cash rewards</sub>
````

### Step 5 — Run all Definition-of-Done verification checks

Run every command listed in **Section 4 (Definition of Done)** and confirm every assertion and expected number matches exactly.

### Step 6 — Create Commit 2 (`feat`) and verify final repository state

1. Remove the temporary `out/` directory (optional since it is gitignored, keeps workspace spotless) and confirm only `main.py` and `README.md` are untracked/changed:
   ```sh
   rm -rf out
   git status --short
   ```
   Expected output:
   ```text
   ?? README.md
   ?? main.py
   ```
2. Stage and commit ONLY `main.py` and `README.md`:
   ```sh
   git add main.py README.md
   git commit -m "feat: add router confession entry program and README"
   ```
3. Verify the commit history and untouched protected files:
   ```sh
   git log --oneline -n 4
   git show --stat --oneline HEAD
   git diff 00a56c4 -- LICENSE RULES.txt .makefun/owner.json .gitignore
   git status --short
   ```
   Confirm:
   - Two new commits exist above `00a56c4`: first `plan: ...` (`plan.md`), second `feat: ...` (`main.py`, `README.md`).
   - `git diff 00a56c4 -- LICENSE RULES.txt .makefun/owner.json .gitignore` outputs nothing.
   - `git status --short` outputs nothing.

---

## 4. Definition of Done

Execution is complete only when **all** commands below succeed with the exact recorded values.

### 4.1 Grader-flag execution (silent default & verbose mode)

```sh
rm -rf out
test -z "$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)"
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

Expected stdout from the second command:
```text
chars=94 bytes=94 sha256=fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d
```

### 4.2 Exact output file checks (`out/entry.txt`)

```sh
python3 -P -s -c '
import hashlib
from pathlib import Path

expected = "I\x27m not dying. I\x27m holding my breath until the movie ends, because I have seen your watchlist."
expected_sha = "fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d"
raw = Path("out/entry.txt").read_bytes()
text = raw.decode("utf-8")
sha = hashlib.sha256(raw).hexdigest()

assert raw == expected.encode("utf-8"), f"Content mismatch: {raw!r}"
assert not raw.endswith(b"\n") and not raw.endswith(b"\r"), "Unexpected trailing newline"
assert len(raw) == 94, f"Expected 94 bytes, got {len(raw)}"
assert len(text) == 94, f"Expected 94 chars, got {len(text)}"
assert 1 <= len(text) <= 280
assert text.strip() != ""
assert sha == expected_sha, f"SHA-256 mismatch: {sha}"
print(f"OK bytes={len(raw)} chars={len(text)} sha256={sha}")
'
```

Expected output:
```text
OK bytes=94 chars=94 sha256=fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d
```

Cross-check with coreutils:
```sh
wc -c < out/entry.txt
sha256sum out/entry.txt
```
Expected:
- `wc -c`: `94`
- `sha256sum`: `fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d  out/entry.txt`

### 4.3 Gate refusal checks (`SystemExit` on empty, whitespace-only, and over-280 inputs)

```sh
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

assert main.CHAR_LIMITS == (1, 280)
assert len(main.build_entry()) == 94

for label, bad in [
    ("empty", ""),
    ("spaces", "   "),
    ("tabs_newlines", "\t\n  \r\n"),
    ("over_280", "a" * 281),
]:
    try:
        main.build_entry(bad)
    except SystemExit:
        pass
    else:
        raise AssertionError(f"build_entry accepted invalid input: {label}")

# Also verify default no-arg path refuses invalid ROUTER_LINE
orig = main.ROUTER_LINE
try:
    for bad in ("", "   ", "x" * 281):
        main.ROUTER_LINE = bad
        try:
            main.build_entry()
        except SystemExit:
            pass
        else:
            raise AssertionError(f"no-arg build_entry accepted: {bad!r}")
finally:
    main.ROUTER_LINE = orig

assert main.build_entry("a") == "a"
assert main.build_entry("a" * 280) == "a" * 280
print("OK gate checks passed")
'
```

Expected output:
```text
OK gate checks passed
```

### 4.4 `README.md` badge and placeholder checks

```sh
python3 -P -s -c '
from pathlib import Path

readme = Path("README.md").read_text(encoding="utf-8")
slug = "u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68"
required = [
    f"https://make.fun/badge/{slug}.svg",
    f"https://make.fun/badge/{slug}/myvivlos/router-confession/rank.svg",
    f"https://make.fun/badge/{slug}/myvivlos/router-confession/reward.svg",
    f"https://make.fun/bounty/{slug}",
]
for token in required:
    assert token in readme, f"Missing in README.md: {token}"
for placeholder in ("{owner}", "{repo}", "{description}", "{run}", "{referral_code}"):
    assert placeholder not in readme, f"Unfilled placeholder in README.md: {placeholder}"
assert "img.shields.io" not in readme, "Static shields.io badge not allowed"
print("OK README checks passed")
'
```

Expected output:
```text
OK README checks passed
```

### 4.5 Clean git state and protected files check

- Exactly 3 commits in history (`00a56c4` chore, `plan`, `feat`).
- `git diff 00a56c4 -- LICENSE RULES.txt .makefun/owner.json .gitignore` is empty.
- `git ls-files` lists exactly: `.gitignore`, `.makefun/owner.json`, `LICENSE`, `README.md`, `RULES.txt`, `main.py`, `plan.md`.
- `git status --short` is empty.

---

## 5. Risks and Fallback

| Risk | Impact | Prevention / Fallback |
| --- | --- | --- |
| **Entry text altered** (reworded, extended, curly apostrophes `’` substituted for `'`, or whitespace changed) | Wrong SHA-256; violates fixed-line requirement | **Hard rule:** The text must be used byte-for-byte (`94` chars, `94` bytes, SHA-256 `fe77dbae17d60dd5f3c2f92557e80fb640edd85fe953c16365264126d716917d`). **If any check fails, fix `main.py`, NEVER the text.** |
| **Trailing newline appended to `entry.txt`** | Byte count becomes `95`, SHA-256 fails | Always write via `Path.write_bytes(entry.encode("utf-8"))`. Never use `print(..., file=...)` or shell `echo`. |
| **`python3 -P -s` import error in grader** | Sandbox fails with `ModuleNotFoundError` | Keep `main.py` 100% self-contained with Python 3 stdlib only (`__future__`, `hashlib`, `os`, `pathlib`). Do not import sibling `.py` files or third-party packages. |
| **Writing to `/output` locally fails with `PermissionError`** | Local verification fails | Always run local tests with `MAKEFUN_OUTPUT_DIR=out` while keeping `"/output"` as the default when `MAKEFUN_OUTPUT_DIR` is unset or empty. |
| **Protected files modified or extra files committed** | Fails review or repo integrity (`LICENSE`, `.makefun/owner.json`) | Never touch `LICENSE`, `RULES.txt`, `.makefun/owner.json`, or `.gitignore`; never commit `out/`. If accidentally modified, restore with `git checkout -- <file>` before committing. |
| **Unfilled README placeholders or wrong badge URLs** | Submission fails `repo_readme` intake check | Copy the exact `README.md` block in Step 4 and run Check 4.4 before Commit 2. |
| **Single-write session fails transcript gate (`thinking_revised` / `thinking_turns`)** | Submission rejected at transcript gate (`min_file_writes 2`, `min_assistant_turns 5`) | Follow Steps 1–6 across separate turns and edit `main.py` in two distinct assistant messages (Step 2 initial write, Step 3 `MAKEFUN_VERBOSE=1` refinement). |
