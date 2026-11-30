# The Funniest Deadline Excuse

Entry for the make.fun bounty "The Funniest Deadline Excuse": one line of
at most 120 characters, the funniest excuse a human gives for missing a
deadline.

## The entry

> I finished it at midnight, then my laptop updated, restarted, and sent you a blank file signed Regards.

## How to run

```sh
python3 main.py
```

The program writes the line (UTF-8, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads it back
and verifies it is byte-identical, then prints the character count and path.

## Checks

- One line, 103 characters (limit 120).
- No newline inside the line; no trailing newline in the file.
- The built-in check rejects an empty line, a whitespace-only line, a line
  over 120 characters, a line containing a newline, and a line whose byte
  length is not 103.
