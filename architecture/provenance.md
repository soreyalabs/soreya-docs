# Where a value comes from

Every value in a report carries one of four tags.

| Tag | Source | Example |
|---|---|---|
| Verified | The chain, at the block shown | `totalSupply()`, a balance, an owner |
| Indexed | SOREYA's index of Transfer logs | Who the holders are |
| Derived | Computed from the two above | The share held by the top 10 |
| Unavailable | Not measured. The reason is shown | USD price |

```mermaid
flowchart LR
    RPC[Public RPC] -->|calls at one block| V[Verified]
    RPC -->|Transfer logs| DB[(Index)] --> I[Indexed]
    V --> D[Derived]
    I --> D
    RPC -.->|failed or not measurable| N[Unavailable]
```

Two rules follow:

1. **No estimate fills a gap.** A failed read is shown as unavailable, not as zero.
2. **Partial isn't complete.** Until a token's whole history is indexed, holder lists and all-time counts stay unavailable, and the page names the blocks covered.

The index stays about 15 seconds behind the chain and checks for reorganised blocks on every update. A token created in the last week is indexed from its creation. For older tokens and wallets it covers about a day.

AI answers inherit this. The model receives each value with its tag, so it can say that something is unknown.

Code: [soreya-indexer](https://github.com/soreyalabs/soreya-indexer).


---

Previous: [Architecture](overview.md) · [Contents](../README.md) · Next: [Credits and the ledger](ledger.md)
