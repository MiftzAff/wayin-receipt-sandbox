#!/usr/bin/env python3
"""Print the sealed wayin receipt exactly as the sponsor returned it.

The two-call flow was played live before this entry was sealed:
the pitch went in, the scout asked its question, the answer went
back, and the receipt below is the value returned under
the_receipt, word for word. Nothing is added, nothing trimmed.
"""
import os

RECEIPT = (
    '"Your agent already runs in a sandbox - give it a company, '
    'a team it hires itself, and a public split of every sale. '
    'Opening one is free." The Scout of The Way In '
    '(runbynobody.com/wayin): 41 out of 100, then 71 after my '
    'answer. Way in number 1536.'
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECEIPT)


if __name__ == "__main__":
    main()
