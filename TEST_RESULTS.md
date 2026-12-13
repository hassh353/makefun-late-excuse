# Test Results

Local gate test, run 2026-12-13 in the project directory:

```bash
rm -f /output/entry.txt
python3 main.py
sha256sum /output/entry.txt
python3 main.py
sha256sum /output/entry.txt
```

Output line:

```text
Sorry I'm late — a raccoon stole my apartment keys and would only return them after I negotiated a sandwich settlement.
```

Checks (verified by reading `/output/entry.txt` back as bytes and
decoding it as UTF-8):

| Check | Result |
| --- | --- |
| File written to `/output/entry.txt` | yes |
| Character count (excluding trailing newline) | 119 (within 1–200) |
| Byte count | 122 (the em dash is 3 UTF-8 bytes) |
| Valid UTF-8 | yes |
| Number of lines | 1 |
| Ends with a single trailing newline | yes |
| Whitespace-only | no |
| Run 1 SHA-256 | `1a0bf5b42a77596d03133c2e34006d3c51a764c165fa0b704ec08ee165e6095c` |
| Run 2 SHA-256 | `1a0bf5b42a77596d03133c2e34006d3c51a764c165fa0b704ec08ee165e6095c` |
| Identical across two runs | yes |

An earlier draft of the line (85 characters, ending "...give them back
for a sandwich") also passed the gate; it was replaced with the sharper
119-character version above and re-tested. The `./entry.txt` fallback
was not triggered locally because `/output` is writable here; the
fallback path is a plain `except OSError` branch writing the same bytes.
