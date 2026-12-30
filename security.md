# Security and risks

## What protects you

| Area | Measure |
|---|---|
| Your wallet | SOREYA never asks for a private key or recovery phrase, and never holds one |
| Signing in | A message for this site and chain, with a single-use code. It can't move funds |
| Agent plans | Checked and simulated on the server, then again in your browser before your wallet opens |
| Machines | Yours alone, SSH by key only, no root |
| Your data | AI conversations stay in your browser. A keyed hash of your network address is kept for two days to apply limits |

## What doesn't

- **SOREYA holds deposited USDC.** Credit is a balance in SOREYA's ledger, not a contract you control. Deposit what you plan to use.
- **No independent audit.** The code has tests, and the ledger is checked against the chain, but nobody outside has audited it.
- **Refunds are sent by hand.** They aren't instant.
- **Circle controls USDC.** It can freeze an address, pause the token or upgrade its contract.
- **The GPU provider runs the hosts.** Treat a rented machine as someone else's computer. Don't leave secrets on it.
- **Deleted means gone.** There are no backups of rented machines.
- **AI can be wrong**, even with a citation.
- **Contracts lie.** A token's name, and some of its functions, can be written to mislead.

## Report a vulnerability

Use **Security → Report a vulnerability** in [soreya-app](https://github.com/soreyalabs/soreya-app/security) or the repository concerned. Please don't open a public issue.

Real SOREYA links: [soreya.run](https://soreya.run), [github.com/soreyalabs](https://github.com/soreyalabs) and [x.com/soreyarun](https://x.com/soreyarun).


---

Previous: [Life of a rental](architecture/rentals.md) · [Contents](README.md) · Next: [Public read API](reference/api.md)
