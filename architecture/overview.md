# Architecture

One web application, with outside systems it reads from or asks. Everything that can cost money goes through one ledger.

```mermaid
flowchart TB
    U[Browser and your wallet]
    subgraph S[soreya.run]
        P[Pages]
        R[Readers and index]
        I[AI engines]
        L[Credit ledger]
        C[Rentals]
        J[Scheduled checks]
    end
    X[(X Layer RPC)]
    A[Anthropic API]
    G[Runpod]
    U --> P
    P --> R --> X
    P --> I --> A
    I --> R
    P --> L -- proves deposits --> X
    I -- paid answers --> L
    P --> C --> G
    C -- reserve, then charge --> L
    J -- end overdue machines --> C
    U -- signs its own transactions --> X
```

| Part | May | May never |
|---|---|---|
| Readers | Read public chain data | Sign, send, or guess a missing value |
| AI engines | Call the readers, and draft two kinds of transaction | Choose an address or amount on their own, sign or send |
| Ledger | Add lines | Change or delete a line |
| Rentals | Ask the provider for a machine after credit is reserved | Start one without a reservation |
| Scheduled checks | Charge for and delete machines that are over time | Extend a session |

## Decisions that shape the rest

- **No key on the server can move funds.** Deposits come from your wallet, and refunds are sent by a person.
- **Facts are read twice.** A deposit is proven from the chain, not from what a browser says. A holder's balance is read again after the index ranks it.
- **Unknown is a state.** If the provider doesn't answer a delete, the machine counts as running until proven gone, and the check is repeated.
- **Closed by default.** Deposits, paid answers and rentals each open only when every requirement is met, and the page names the one that isn't.

## In code

The reusable parts are separate packages: [soreya-indexer](https://github.com/soreyalabs/soreya-indexer), [soreya-intelligence](https://github.com/soreyalabs/soreya-intelligence) and [soreya-compute](https://github.com/soreyalabs/soreya-compute). They were extracted from the application, which keeps its own copy in [soreya-app](https://github.com/soreyalabs/soreya-app).


---

Previous: [Rent a GPU](../guides/rent-a-gpu.md) · [Contents](../README.md) · Next: [Where a value comes from](provenance.md)
