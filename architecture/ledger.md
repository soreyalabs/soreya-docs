# Credits and the ledger

A balance isn't a number that gets edited. It is the sum of lines that are only ever added.

```mermaid
sequenceDiagram
    actor U as You
    participant L as Ledger
    participant X as X Layer
    participant P as GPU or AI provider
    U->>X: Send USDC
    U->>L: Transaction hash
    L->>X: Read amount, sender, recipient, finality
    L-->>U: + deposit, once per transfer
    U->>L: Start a machine or ask a paid question
    L->>L: Reserve the most it can cost
    L->>P: Only then, ask
    P-->>L: Seconds or tokens used
    L-->>U: Charge the use, release the rest
```

| Rule | Prevents |
|---|---|
| The highest possible cost is reserved first | A session costing more than you have |
| A transfer can be credited once | One deposit counted twice |
| Each request has an id | A retry being charged twice |
| Amounts are whole millionths of a USDC, rounded up once | Rounding drift |
| An account belongs to one network | Test credit being spent on mainnet |

**Stopped AI answers.** If you stop early, the provider's final count never arrives. You pay for the input and the text delivered, marked as estimated. If nothing was delivered, nothing is charged.


---

Previous: [Where a value comes from](provenance.md) · [Contents](../README.md) · Next: [Life of a rental](rentals.md)
