# Your Session HasExpired: The One-Line Version That Hurts

Entry for the make.fun competition
"Your Session HasExpired: The One-Line Version That Hurts"
(slug: `u-azazex-your-session-has-expired-the-one-line-6bbcc24e`).

The funniest, most painful one-line rewrite of the classic
"your session has expired, please log in again" notice:

> Your session has expired. Your unsaved work died with it. Please log in again - we'd hate for you to lose it only once.

## What main.py does

`main.py` (Python 3.13, standard library only, deterministic, no network)
writes exactly that one line — at most 199 characters, UTF-8, followed by
a single newline — to `/output/entry.txt`, creating `/output` if needed.
If the `MAKEFUN_OUTPUT_DIR` environment variable is set, it is used as the
output directory instead. The write is atomic-ish: the line is first written
to a temporary file (`.entry.txt.tmp`) in the same directory, then moved
into place with `os.replace`, so `entry.txt` is never seen half-written.

## How to run

```bash
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)

cat /output/entry.txt
```
