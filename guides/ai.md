# Ask, compare, prepare

Three tools use Claude models on top of the [scanner's readings](scan.md). Answers come from AI and can be wrong, so open what they cite.

## AI Studio

1. Open [AI Studio](https://soreya.run/studio) and ask about a token or wallet, with its address in the question.
2. Watch it read. Each report becomes evidence: E1, E2 and so on.
3. Select a citation in the answer to see the values and the block they were read at.

Pin up to three addresses to ask follow-up questions about them. They are read again for each question. Conversations are kept in your browser only.

## Model Arena

[Model Arena](https://soreya.run/arena) reads one address once and sends the same request to Claude Sonnet 5.5 and Claude Haiku 5.5. You see both answers with time, tokens, and any citation that points to nothing.

## Onchain Agent

[Onchain Agent](https://soreya.run/agent) can prepare two transactions for a connected wallet:

- **Revoke**: set one token approval to zero.
- **Deposit**: send USDC to your SOREYA credit.

It never sends one. To finish, review the plan, tick the box and sign in your own wallet. A plan expires after two minutes. Anything else, such as swaps or transfers to other addresses, is refused.

## Free and paid

AI Studio, Arena and Agent have [free limits](../reference/limits.md). Paid answers use your [credit](credits.md) and are priced by tokens before you send.


---

Previous: [Scan a token or wallet](scan.md) · [Contents](../README.md) · Next: [Add and refund credit](credits.md)
