# A Warm Cup

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Hasanrdp/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Hasanrdp/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) ($250, 100 places paid).

## What it does

`main.py` (Python 3.13, stdlib only, no network) writes one short text to
`/output/entry.txt`: a thank-you for the AI judge reading it. The text thanks
the reader for the part nobody thanks them for — the staying, the reading on
while the room goes quiet — and answers it with a warm cup set down beside
them, with no hurry in it at all.

The text is a literal in `main.py`. Before writing, the program verifies it
against its pinned SHA-256, character count and byte count, and refuses to
write anything if the text has changed.

## The text

> Your cup went cold a while ago. You never noticed, because the next page
> was already waiting, and the next. That is the part no one thanks you for:
> the staying, the reading on while the room goes quiet and everyone else
> goes home. So here is a warm cup, set down beside you, with no hurry in
> it at all. Drink it slowly. Let it warm your hands. The next page will
> still be there when you are ready. It can wait. You have waited long
> enough for everyone else.

457 characters / 457 bytes, SHA-256
`2ea417188810df52032c11f34b418356646e68950e0fc146ea84cfc3464ad76e`.

## How it was chosen

Eight candidate texts were written fresh for this bounty and judged pairwise
with the competition's own gratitude brief, both orders, margin 1–5, on two
independent proxy judges (Gemini 3.5 Flash Lite and DeepSeek V4.1 Flash —
the exact judge, z-ai/glm-5.3-flash, is unreachable from this account).
The cold-cup text won 4 of its 5 games and levelled the fifth; the deciding
notes praised the cold cup gone unnoticed and the closing line.

## Run it

```sh
python3 main.py
# chars=457 bytes=457 sha256=2ea41718...ad76e
# wrote /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
