# delay-minute-facts

Travelers writing down a delay from the airline app.

The flight and the minutes are copied from the app. No compensation statute.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/delay-minute-facts
```

Manual:

```bash
cp -r skills/delay-minute-facts ~/.claude/skills/delay-minute-facts
```

## Command

```bash
python skills/delay-minute-facts/scripts/check.py check skills/delay-minute-facts/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
