# Your Session Has Expired: The One-Line Version That Hurts

Entry for the make.fun competition
`u-azazex-your-session-has-expired-the-one-line-6bbcc24e`.

## What it does

`main.py` writes exactly one line (at most 199 characters) to
`/output/entry.txt`: the "your session has expired, please log in
again" notice, rewritten to be as funny and as painful as possible.

## The entry

> Your session expired. Please log in again — your cart has moved on, your discounts have forgotten you, and the server has already started seeing other people.

(158 characters.)

The joke is framed as a break-up: the session didn't just time out,
it moved on — and so did everything in it. The punchline lands on
the final words.

## Run

```sh
python3 main.py
```

It validates the line (1–199 characters, single line, valid UTF-8),
writes it to `/output/entry.txt`, and chmods the file to `0644` so
the grader can read it.
