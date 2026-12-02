---
name: delay-minute-facts
description: "Checks a delay note against the app screenshot details. Use when recording a flight delay for a claim or an expense report."
license: MIT
---

# Delay facts

The flight and the minutes are copied from the app. No compensation statute.

This is for Travelers writing down a delay from the airline app. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Flight 220. Flight delay 95 minutes on 2026-02-14.",
  "anchor": "flight delay",
  "fact": "flight 220",
  "draft": "Flight 220 had a flight delay of 95 minutes on 2026-02-14."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?
