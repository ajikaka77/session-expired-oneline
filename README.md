# Your Session Has Expired: The One-Line Version That Hurts

Entry for the make.fun competition "Your Session HasExpired: The One-Line Version That Hurts" (slug `u-azazex-your-session-has-expired-the-one-line-6bbcc24e`).

## What `main.py` does

`main.py` (Python 3.13, standard library only, deterministic, no network) writes exactly one line to `entry.txt`:

> Your session has expired. Your unsaved work died with it. Please log in again - we'd hate for you to lose it only once.

The line is at most 199 characters, UTF-8 encoded, followed by a single newline. The output directory is `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output` (created if needed).

## How to run

```bash
python3 main.py
```

This writes `/output/entry.txt`. To write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
