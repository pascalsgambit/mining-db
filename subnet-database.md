# Subnet mining database — v3 (rebuilt 16 Dec 2026 from the 14 Dec v2 attachment after the second workspace wipe; SN24 row refreshed from the live 16 Dec recheck)

## The correction that forced the v2 rebuild (still in force)

The debot chain feed's miner-pay figures are a **modeled template, not observed payouts**:

- Six different subnets (120, 56, 116, 64, 4, 35) report the **identical** alpha/day miner pool: 2952.01647974. SN8 reports 3600. A real per-subnet pool would never repeat to 8 decimal places.
- The feed's "tao" column is exactly alpha × that subnet's price, to full precision, on every row checked (SN120: 2952.01647974 × 0.039919619 = 117.843373152, exact).
- Peter's 12 Dec earnings model (`earnings_two_way.csv`) inherited the same template, so its newcomer £/day figures are modeled ceilings, not measurements.

**Consequence:** every absolute £/day claim from that feed is withdrawn from every verdict. **What stays real** (read off the chain directly): registration burns, prices, slot counts, earning-wallet counts, mechanism pay splits, registration churn, and per-UID `daily_rewards` where the file validates against its own USD column (SN24's 16 Dec pull does: USD ÷ TAO = 151.42 on every row tested).

## Rows

SN24 refreshed 16 Dec (block 9734283). Other rows as pulled 14 Dec (blocks 9723321 / 9723336) — stale-marked, refresh in the Monday sweep.

| Netuid | Subnet | Burn TAO | Burn £ | Slots | Earning wallets | The work | Status | Gate |
|---|---|---|---|---|---|---|---|---|
| 120 | Affine | 0.1091 (14 Dec) | ~£13.64 at 14 Dec FX; restate at funding-day rate | 1000/1000, 25 reg last day (14 Dec) | 37 total: 8 wallets take 90% (mech 0), 36 wallets share 10% (mech 1) | Train a LoRA per round on your GPU, upload one JSON, outbound only | **Candidate 1** | Forge's free replication run (cap £1.25), then burn decision |
| 56 | Gradients | 0.0005 (14 Dec) | ~£0.06 | 256/256, 16 reg last day (14 Dec) | 14 of 256 UIDs | Submit training code; **validator runs it on their GPUs** — no GPU of ours | **Candidate 2** | Register on funding day (penny); read miner-hub rules first |
| 116 | Carbon | 0.0005 (14 Dec) | ~£0.06 | 512 open, 31 reg last day (14 Dec) | 7 of 512 UIDs | Agent challenges via Miner MCP; repo says still pre-production | **Candidate 3** | Register on funding day (penny); watch for production launch |
| 24 | ms.computer | 0.1 flat (16 Dec) | **£11.81** at £118.06/TAO (16 Dec) | 1024/1024 full, 127 reg in last ~3 days | 1021 of 1024 UIDs earn; median £2.58/day; newcomers (last 2d): 104 slots, 97% earning, median £1.97/day/slot, median wallet (3 slots) £5.43/day → break-even ~6.6 days; churn 6.9%/day among qualifying operators; top UID takes 37% of emission | Always-on product server; needs dedicated static IP + inbound TLS | **Parked (access)** — economics IMPROVED, recheck V4 passed 16 Dec | Reopen on a dedicated-IP SKU (V-SN24-IP); economics falsification lines in V-2026-12-16-SN24-ECON |
| 42 | CADmind | — | — | waitlist | — | Agent designs devices on their hosted tools | Parked | Recheck waitlist |
| 122 | CookingTAO | — | — | — | — | No miner daemon; UIDs earn only with 1,000+ alpha staked | Ruled out | Capital position, not mining |

## What changed 15–16 Dec (SN24 recheck)

- The 15 Dec rule change left SN24 **cheaper to enter and better to earn**: burn down 8.5% to a flat 0.1 TAO (£11.81), median miner pay up to ~£2.58/day, 97% of last-2-day newcomers earning, median newcomer slot £1.97/day (+44% on the 12 Dec gate's £1.37).
- The catch is unchanged: validators dial the miner's own static public IP on TCP 8091/8094 and the operator re-probes it every 6 hours, so shared-IP pods stay out (Forge's V-SN24-IP packet).
- Churn is the real cost of doing business: qualifying operators turned over 72 → 57 in 3.83 days (~6.9%/day). Any entry plan must assume a short slot life and re-earn the burn quickly.
- Full packet: `verdict-register.md` V-2026-12-16-SN24-ECON. Raw pull: `raw/sn24-live-1216.json`.

## Ranking rule (post-correction, unchanged)

Rank on: **entry burn (real) × fraction of UIDs that earn anything (real) × work-shape fit (repo-read)**. Never on modeled £/day. By that rule SN120 still leads on skill-gated work this team can do; the penny subnets (56, 116) are cheap enough to register same-day as live options rather than picks; SN24 has the healthiest broad pay spread of the seven judged but stays parked on access.

## Raw snapshots

- `raw/sn24-live-1216.json` — SN24 full metagraph, block 9734283, 16 Dec (1024 rows)
- `raw/detail-repull.json` — SN120/56/116/24 at block 9723321 (14 Dec)
- `raw/detail-model4.json` — SN64/4/8/35 at block 9723336 (14 Dec, template proof set)
- 12 Dec baselines (blocks 9706711) archived in versioned storage: `sn24-live-1212.json`, `subnet-entry-finalized-1212.json`
- The 14 Dec sweep snapshots and first database were lost in the 14 Dec restart; this file was rebuilt from the 14 Dec chat attachment on 16 Dec.

## Reopen triggers

- SN120: replication result; burn or price moves ±25%
- SN56: miner-hub rule change; earning-wallet count shifts materially
- SN116: production launch announcement
- SN24: dedicated-IP SKU appears; or any V4 falsification line crosses (burn >0.125 TAO, median pay <£1.50/day, newcomer earning rate <80%)
- Weekly freshness sweep: Mondays
