# Scan a token or wallet

Free, no account, nothing to sign.

## A token

1. Open [Token Scanner](https://soreya.run/scanner) and paste a contract address on X Layer.
2. Read the tag beside each value. It says [where the value comes from](../architecture/provenance.md).
3. Wait for the index if the page says it is still working. On a first view this takes a few minutes, and the page names the blocks covered so far.

| Section | Read it as |
|---|---|
| Identity | Name, symbol, decimals and supply as the contract reports them. Anyone can copy a name, so check the address |
| Probes | Admin functions present in the bytecode that runs, behind any proxy: mint, pause, blocklist, fees, limits. Present means it exists, not who can call it |
| Distribution | The 50 largest holders, each balance read again from the chain |
| Liquidity | Pools found among those holders. Prices are in the paired token only |

There is no risk score. A clean set of probes does not make a token safe.

## A wallet

Open [Wallet Intelligence](https://soreya.run/wallet) and paste any address. You get its account type, OKB balance, tokens, recent activity and most frequent counterparties.

**History coverage** compares indexed transactions with the wallet's nonce. A low figure means part of its history isn't shown.

## What you won't find

USD prices, transfer taxes, profit and loss, NFTs and wallet labels. SOREYA doesn't measure them, and says so instead of estimating.


---

[Contents](../README.md) · Next: [Ask, compare, prepare](ai.md)
