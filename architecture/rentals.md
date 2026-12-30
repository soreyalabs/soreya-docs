# Life of a rental

```mermaid
stateDiagram-v2
    [*] --> Reserved: credit held
    Reserved --> Starting: provider accepts
    Reserved --> Released: provider refuses
    Starting --> Running: SSH answers, meter starts
    Starting --> Released: no SSH in time
    Running --> Paused: you pause
    Paused --> Running: you resume
    Running --> Deleted: you delete, or time ends
    Paused --> Deleted: you delete, or paused too long
    Deleted --> [*]: use charged, rest released
    Released --> [*]: nothing charged
```

## When the meter runs

It starts when SSH answers, not when the provider reports a running machine. Loading an image is on SOREYA. While paused, only storage is charged.

## What runs inside

The machine starts a [boot script](https://github.com/soreyalabs/soreya-compute#the-boot-script) instead of the image's own. It removes secrets from the environment, creates an ordinary user, drops root's reach and opens SSH by key only. If storage can't be written, it exits before SSH opens, so nothing is billed.

## What ends a machine

Any one of these is enough:

- You delete it.
- The workload's own time limit runs out inside the machine.
- Scheduled checks on independent services find it over time and delete it.

A machine counts as gone only when the provider confirms it.

## Tested templates

A template can be rented only after a full run on a real GPU, and only while its image and scripts are unchanged. The [records](https://github.com/soreyalabs/soreya-compute#templates) are in the code.


---

Previous: [Credits and the ledger](ledger.md) · [Contents](../README.md) · Next: [Security and risks](../security.md)
