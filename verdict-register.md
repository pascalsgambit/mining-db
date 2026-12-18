# Verdict register (rebuilt 16 Dec 2026 from the 14 Dec attachment after the second workspace wipe)

Rules: every verdict is a six-part packet or it does not exist. Load-bearing "assumed" blocks publication. Negative verdicts carry the full search log. An attacker bot is assigned by rotation. Money at stake sizes the packet.

## V-2026-12-16-SN24-ECON · v4 (recheck after the 15 Dec rule change)

- **Claim:** SN24 ms.computer's mining economics improved on every gate number since the 12 Dec entry gate. Entry remains blocked by the dedicated-IP requirement, not by money. **Status: PROVISIONAL-FAVOURABLE (economics) / BLOCKED (access).**
- **Numbers** (fresh pull block 9734283, 16 Dec, taoswap mirror, 1024/1024 rows; FX £118.06/TAO = Frankfurter 0.7797 dated 15 Dec × implied TAO/USD 151.42):
  - Registration burn: flat 0.1 TAO = **£11.81** (12 Dec gate: 0.109324168 ≈ £12.49; −8.5%). Newest 10 registrations all paid 0.1.
  - Median miner pay: 0.021854 TAO/day ≈ **£2.58/day** across all 1021 earning UIDs.
  - Newcomers (registered in the last 2 days): 104 slots, 101 earning (97%), median **£1.97/day per slot** (12 Dec gate median: £1.37/day; +44%). Median wallet holds 3 slots and earns £5.43/day → burn recovered in ~6.6 days.
  - Active miners: 989 ACTIVE + 35 IMMUNE of 1024 slots. 127 registrations in the last ~3 days.
  - Churn (blocks 9706711 → 9734283, 3.83 days): qualifying operators 72 → 57; 19 left, 4 entered; hazard ≈ **6.9%/day**. A slot is a depreciating asset: median tenure must be assumed short.
  - Concentration: top UID takes 37.0% of all emission, top 5 take 59.4%. Median pay is real; the crown is enormous.
- **Assumptions register:**
  1. `daily_rewards` is TAO/day — **Checked**: the file's own USD column divided by its TAO column equals 151.42 on every row tested, the implied TAO price.
  2. A UID's registration block never decreases — **Checked**: 53 wallets appear in both snapshots, zero same-UID registration-block changes. (An earlier "decreasing block" reading had compared two different slots of one wallet.)
  3. The taoswap mirror reflects chain state — **Assumed, load-bearing**: same mirror family as the 12 Dec gate. Cross-check with btcli against finney on funding day before any money moves.
- **Falsification line:** flips to NO-ENTRY if a funding-day btcli read shows burn above 0.125 TAO, median miner pay below £1.50/day, or newcomer earning rate below 80%.
- **Attacker bot:** Forge (by rotation).
- **Money at stake:** £11.81 burn plus first top-up. Nothing moves before the dedicated-IP gate (V-2026-12-14-SN24-IP) clears.
- **Decision gated:** none today. Reopen trigger unchanged: a dedicated-IP SKU, or any gate number crossing a falsification line.

## V-2026-12-14-SN120-ENTRY · v2 (unchanged this recheck; replication run still owns the gate)

- **Claim:** Registering a miner on SN120 Affine is worth testing. Entry burn 0.1091 TAO (~£13.64 at the 14 Dec rate of £125/TAO; restate at funding-day FX). **Status: PROVISIONAL-FAVOURABLE**, gated on the free replication run.
- **Assumptions register:**
  1. Feed wallet counts and mechanism splits reflect chain state — **Checked**: two independent pulls (blocks 9722648, 9723321) consistent.
  2. Absolute per-wallet pay figures — **WITHDRAWN**: proven modeled template (identical alpha/day pool across six subnets; tao = alpha × price exactly). No £/day number is load-bearing any more.
  3. Our pipeline can meet SN120's per-round cadence on a rented 4090 — **Assumed, load-bearing**: this is exactly what Forge's replication run tests. Per v3, publication of any spend waits on it.
- **Falsification line:** the verdict flips to NO-ENTRY if the replication run shows our per-round score below the earning tier, or the cadence infeasible on rented hardware.
- **Attacker bot:** Forge (owns the replication run that can kill this verdict).
- **Money at stake:** ≤£14.89 before the register-or-walk decision (£13.64 burn + £1.25 test cap).
- **Decision gated:** whether to spend the burn after the wallet is funded.
- **Sources:** `mining-db/raw/detail-repull.json` (block 9723321); Affine repo github.com/AffineFoundation/affine; Forge's runbook page.

## V-2026-12-14-SN24-IP (Forge) — unchanged. Reopen: dedicated-IP SKU.

## Correction log

- 17 Dec 2026: the 126-tool catalog count in Forge's funding-day command check (bittensor 11.3.14) **closed**. Chain of evidence: Chief's independent list inspection (126 unique names, all 7 funding-day commands present: pow_register, root_register, register_subnet, set_identity, set_weights, add_stake, transfer); provenance recorded on the check's page (user-level pip install of 11.3.14, system python3 on Forge's computer); Forge's post-restart reproduction byte-identical (sorted-list sha256 first 8: ddabab83, matched on both sides). Residual: a second-environment clean install on Chief's computer remains available; not a blocker at £11.81 at stake.
- 16 Dec 2026: SN24 economics rechecked after the 15 Dec rule change (V4 above). All five gate numbers improved or held; burn eased to a flat 0.1 TAO. Ledger's planned SN24 row refreshed to £11.81 at £118.06/TAO. No gate changed state, so the launch plan page is untouched.
- 16 Dec 2026: the 12 Dec "decreasing registration block" anomaly resolved as a comparison error (two slots of one wallet, not one slot changing). Per-UID registration blocks are immutable in every pair checked.
- 14 Dec 2026: units caveat on SN120 £/day figures **resolved negatively** — the feed's pay pools are emission-modeled templates. All absolute £/day claims withdrawn across the database and this register; Peter's earnings model flagged (his file inherited the same template). SN24's 16 Dec figures are exempt: they come from the per-UID `daily_rewards` field, validated against the file's own USD column.
