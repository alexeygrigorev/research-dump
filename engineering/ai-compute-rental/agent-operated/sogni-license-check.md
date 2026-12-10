# Sogni worker license: entry cost and availability check

Research date: **11 December 2026, Europe/Berlin**. Recorded at 00:15:56 CET (10 December 23:15:56 UTC). This is a public, read-only snapshot, not an offer or a completed transaction.

## Decision

The NVIDIA Fast Worker route requires a paid license. The canonical primary-mint page showed **0 mints left** after its public interface fully loaded. Secondary listings exist, but the headline collection floor is a **blacklisted token** and must not be used as the cost of a usable worker license.

The lowest listed token whose OpenSea metadata showed **active** was **0.09 ETH**. Two such listed tokens together cost **0.19 ETH**, before unverified network/marketplace charges and any separately required upgrade. These are asking prices and displayed status metadata; neither proves successful worker admission or availability at the eventual transaction time.

The Mac Studio Pro Worker Mode is a separate route: Sogni's official setup comparison explicitly says it uses the Sogni account and **does not need an NFT**. Do not apply the NVIDIA license cost to a Mac pilot.

## Public evidence and quoted listings

The official [Token Overview](https://docs.sogni.ai/token-overview/) identifies the Base Prospect collection contract as `0x1b228dbb1989b96d6fe989822ee25b979812da29` and links directly to the [OpenSea collection](https://opensea.io/collection/sogni-prospect-worker). The inspected item URLs use that same contract. The collection displayed three listings.

| Token | Displayed asking price | Item-page USD equivalent | Displayed status trait | Treatment |
|---|---:|---:|---|---|
| [#141](https://opensea.io/item/base/0x1b228dbb1989b96d6fe989822ee25b979812da29/141) | 0.0097 ETH | $14.38 | **blacklisted** | Exclude from usable entry cost; this creates the misleading collection floor |
| [#978](https://opensea.io/item/base/0x1b228dbb1989b96d6fe989822ee25b979812da29/978) | 0.09 ETH | $133.44 | **active** | Lowest non-blacklisted listing observed; eligibility still requires verification |
| [#470](https://opensea.io/item/base/0x1b228dbb1989b96d6fe989822ee25b979812da29/470) | 0.10 ETH | $148.10 | **active** | Second non-blacklisted listing observed |

Using the research baseline's frozen **1.0855 USD/EUR**, the displayed dollar amounts correspond to approximately **€122.93** for #978, **€136.43** for #470, or **€259.36** together. This is illustrative conversion of the item-page quotations, not a current executable ETH/EUR conversion. The collection-page USD equivalents differed slightly from the item pages, so ETH amounts are the primary comparison. There was only one 0.09 ETH listing; do not assume two licenses can be bought for twice that floor.

## What the license does and what remains unknown

The current [Fast Worker FAQ](https://docs.sogni.ai/run-a-worker/fast-worker/fast-worker-faq/) states that the Prospect NFT is a paid mint in ETH on Base, with gas. Every concurrently running worker needs its own token ID, though workers can share an account and worker key. The same identity can be reused after finishing and stopping the prior worker when switching worker types. No evidence establishes that this is a refundable deposit.

The [NFT documentation](https://docs.sogni.ai/rewards/nfts/) distinguishes the starter Prospect license from a Fast Worker Upgrade, which gates enhanced earning features and depends on performance/reputation. **Current Upgrade price and the upgrade entitlement of these secondary listings were not established.** An OpenSea `active` trait alone does not establish full-speed earnings, current reputation, transfer eligibility, or successful admission. The older 0.0125 ETH primary mint quote is historical and is not substituted for today's unavailable primary quote.

For two independent PGX workers the concurrency rule implies two identities. Sogni also documents a [paired DGX Spark deployment](https://docs.sogni.ai/run-a-worker/fast-worker/dgx-spark-deepseek-pair/) as one logical worker with one NFT; that is a different deployment and workload choice, not a blanket rule for two independently serving machines.

The official [Fast Worker setup guide](https://blog.sogni.ai/blogs/run-a-sogni-fast-worker/), updated 21 September 2026, explicitly contrasts the account-only Mac Worker identity with NVIDIA's NFT identity. Its old hardware floors and historical mint price are not used to override newer requirements.

## Verification provenance

- **Canonical mint availability:** observed in the fully loaded public Browser page at [nft.sogni.ai](https://nft.sogni.ai/), including the zero-mints notice and links to the waitlist and OpenSea. The static web reader returned only a JavaScript shell, so this finding is explicitly a live UI observation.
- **Secondary prices/status:** retrieved from the public OpenSea collection and individual item pages listed above. The blacklisted trait was checked on the actual cheapest item, not inferred from its low price.
- **No account or financial action:** no signup, login, wallet connection, bid, purchase, checkout, or license transfer was performed.
- Recheck actual supply, status, reputation, upgrade requirements and the final total before any separately authorized purchase. This note does not authorize an agent to buy a license.

Machine-readable snapshot: [sogni-license-check.json](sogni-license-check.json).
