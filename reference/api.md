# Public read API

These endpoints power soreya.run's own pages. They need no key and answer JSON. They are not a service with guarantees: they can change, and heavy use may be limited. For anything regular, run [soreya-indexer](https://github.com/soreyalabs/soreya-indexer) yourself. It serves the same index paths.

Base address: `https://soreya.run`

| Method and path | Returns |
|---|---|
| `GET /api/compute/gpus` | GPU types, memory, list prices and stock, read from the provider about once a minute |
| `GET /api/compute/rentals` | Whether rentals are open where you are, and the current limits |
| `GET /api/credits` | Network, deposit token and whether deposits are open |
| `GET /api/indexer/v2/tokens/{address}/holders` | Largest 50 holders |
| `GET /api/indexer/v2/tokens/{address}/counters` | Holder and transfer counts |
| `GET /api/indexer/v2/tokens/{address}/transfers` | Latest 50 transfers |
| `GET /api/indexer/v2/addresses/{address}/token-balances` | Tokens the wallet moved |
| `GET /api/indexer/v2/addresses/{address}/token-transfers` | Its latest 50 token transfers |
| `GET /api/indexer/v2/addresses/{address}/transactions` | Its transactions with token transfers. `?before_block=` pages back |
| `GET /api/indexer/v2/addresses/{address}/tabs-counters` | Its transfer count |

## Example

```bash
curl https://soreya.run/api/indexer/v2/tokens/0xBE8BD43cF1258C0Eb0fFB162c68c2De209434d9f/counters
```

```json
{
  "transfers_count": "235",
  "token_holders_count": "36",
  "coverage": {
    "kind": "token",
    "from": "79852912",
    "to": "79855649",
    "origin": "79852912",
    "head": null,
    "complete": true,
    "capped": false,
    "percent": 100,
    "note": "SOREYA's index of X Layer Transfer logs, complete from the token's creation to block 79,855,649."
  }
}
```

Read `coverage` before using a count. If `complete` is false, only blocks `from` to `to` are included. A first request for an address starts its index, so ask again later.

## Reading the numbers

- Token amounts are whole units of the token's smallest part, as text. Divide by 10 to the power of its decimals.
- GPU prices are US dollars an hour from the provider, without disks or SOREYA's markup. `now` is `null` when none is free.
- `maxRate` is in millionths of a USDC an hour, and `markupBps` in hundredths of a percent.

| Status | Meaning |
|---|---|
| `404` | Not something SOREYA indexes |
| `502` | The GPU provider didn't answer |
| `503` | The index is busy or failed. Try again |


---

Previous: [Security and risks](../security.md) · [Contents](../README.md) · Next: [Limits and prices](limits.md)
