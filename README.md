<p align="center">
  <a href="https://soreya.run/docs"><img src=".github/assets/banner.png" alt="SOREYA Docs. How SOREYA works, step by step. Guides, architecture and API reference." width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/soreyalabs/soreya-docs/actions/workflows/check.yml"><img src="https://github.com/soreyalabs/soreya-docs/actions/workflows/check.yml/badge.svg" alt="Link check status"></a>
  <a href="https://soreya.run"><img src="https://img.shields.io/badge/App-soreya.run-55E6A5?style=flat-square&labelColor=171717" alt="App: soreya.run"></a>
  <a href="https://www.okx.com/xlayer"><img src="https://img.shields.io/badge/X_Layer-chain_196-55E6A5?style=flat-square&labelColor=171717" alt="X Layer: chain 196"></a>
</p>

**$SORE contract address on X Layer**

```
0xBE8BD43cF1258C0Eb0fFB162c68c2De209434d9f
```

SOREYA rents GPUs, runs AI models and reads X Layer, from one USDC balance. These pages say how to use it, how it is built, and what it can't do.

## Use SOREYA

| Guide | You will |
|---|---|
| [Scan a token or wallet](guides/scan.md) | Read a report and know how far to trust each value |
| [Ask, compare, prepare](guides/ai.md) | Use AI Studio, Model Arena and the Onchain Agent |
| [Add and refund credit](guides/credits.md) | Move USDC in, follow every charge, take the rest out |
| [Rent a GPU](guides/rent-a-gpu.md) | Start a machine, sign in over SSH, save your work, stop paying |

## Understand it

| Page | Explains |
|---|---|
| [Architecture](architecture/overview.md) | The parts, and what each may touch |
| [Where a value comes from](architecture/provenance.md) | Verified, indexed, derived, unavailable |
| [Credits and the ledger](architecture/ledger.md) | Why a balance can't be spent twice |
| [Life of a rental](architecture/rentals.md) | Every state, and when the meter runs |
| [Security and risks](security.md) | What protects you, and what doesn't |

## Look it up

| Page | Lists |
|---|---|
| [Public read API](reference/api.md) | Endpoints anyone can call without an account |
| [Limits and prices](reference/limits.md) | Sessions, deposits, AI answers, places |
| [Contracts](reference/contracts.md) | USDC and $SORE on X Layer |

## Code

| Repository | Holds |
|---|---|
| [soreya-app](https://github.com/soreyalabs/soreya-app) | The application behind soreya.run |
| [soreya-indexer](https://github.com/soreyalabs/soreya-indexer) | Transfer index, token and wallet readers |
| [soreya-intelligence](https://github.com/soreyalabs/soreya-intelligence) | Analyst, model comparison and agent |
| [soreya-compute](https://github.com/soreyalabs/soreya-compute) | GPU templates, boot script and billing maths |

Found a mistake? Open an issue. For a vulnerability, use the Security tab instead.

[soreya.run](https://soreya.run) · [x.com/soreyarun](https://x.com/soreyarun)

No licence is granted for this text. All rights reserved.
