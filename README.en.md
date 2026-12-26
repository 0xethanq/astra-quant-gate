<div align="center">

# AstraQuant · Gate Edition

**Self-hosted 24/7 Gate.io V4 USDT-M perpetuals AI quant terminal (`v1.5.1`)**

[![Version-v1.5.1](https://img.shields.io/badge/Version-v1.5.1_GA-FF5E2B?style=flat-square)](https://gate.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Gate_V4_API-2354E6?style=flat-square)](https://www.gate.com/share/MCHDBKYF)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[Decisions](https://gate.astraquant.top/decisions) · [Ledger](https://gate.astraquant.top/ledger) · [Docs](https://gate.astraquant.top/docs) · [简体中文](README.md)

</div>

---

## Follow a trade

Start with a contract in the read-only decisions view, then check fills and fees in the ledger. On your own instance, open Strategy Plaza to inspect [VWAP reclaim](backend/docs/STRATEGY_STARTERS.md). AI reviews the 15m setup. A stale quote can block entry even after approval. Imported presets stay inactive.

## Overview

**AstraQuant Gate Edition** is a single-venue, self-hosted trading and operations terminal engineered natively for **Gate.io V4 USDT-Settled Perpetual Futures** (`BTC_USDT`, `ETH_USDT`, `SOL_USDT`, ...).

- **Native Gate V4 Signed REST & Market Stack**: HMAC-SHA512 request signing (`id_string` precision safe), `contract_stats` derivatives telemetry, and 7-tier microstructure factor scoring.
- **V3 Multi-Playbook & 62 Fail-Closed Risk Guardrails**: Defaults to quant-first V3 multi-playbook routing (Zero-Token Idle + AI risk veto) and deterministic `quant_pure`, backed by an 8-tab Strategy Config (Workbench, Factor Library, Strategy Plaza, Risk & Orders, Model Council, Prompts, Memory & Review, Windows & Jobs), conversational AI Assistant with Diff rollback, and 62 physical risk checks.
- **Independent Trigger SL/TP Protection**: Synthetic OCO lifecycle over Gate `/api/v4/futures/usdt/price_orders` with native amend, post-fill protection mounting, and automatic orphan-order cleanup on close.
- **2-Key Single-Venue Isolation**: Uses `API Key + Secret Key` only (no passphrase) targeting `api.gateio.ws` (Live) and `fx-api-testnet.gateio.ws` (Sandbox), plus optional `ASTRA_STRICT_PROMO_MODE=1` clean mode.

---

## Quick Start

Fetch the pinned `tag` and `commit` from the [Gate stable manifest](https://astraquant.top/updates/v1/gate/stable.json):

```bash
TAG='tag_from_manifest'
COMMIT='full_commit_from_manifest'
git clone --branch "$TAG" --single-branch https://github.com/0xethanq/astra-quant-gate.git &&
  cd astra-quant-gate && test "$(git rev-parse HEAD)" = "$COMMIT" || exit 1

cp backend/env.example backend/.env
chmod 600 backend/.env
# Set a unique ASTRA_ADMIN_TOKEN, LLM key, and Gate API Key + Secret (no passphrase) in backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build
```

[1.5.1 · Features and upgrade notes](backend/docs/INSIGHTS.md)

For host-side pinned upgrades, see [Stable release guide](backend/docs/STABLE_RELEASES.md).

---

## Gate Invitation & Opt-In Attribution

- **Optional referral**: The project owner may receive a share of fees. Check current terms before registering via [gate.com/share/MCHDBKYF](https://www.gate.com/share/MCHDBKYF) (code `MCHDBKYF`). Existing accounts work unchanged.
- **Opt-In Channel Attribution**: Orders attach `X-Gate-Channel-Id` **only** when explicitly enabled by the operator and `ASTRA_GATE_CHANNEL_ID` is configured.

---

## Sister Project: TradeSkill

- **Gate CLI & Research Skills**: [TradeSkill Gate Hub](https://tradeskill.si/en/exchanges/gate.html) ([`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)) — Keyless market intelligence & risk audit skills for Claude Code, Cursor, and Codex.
- **Deployment & Rebate Guide**: [Gate Edition Guide](https://tradeskill.si/en/guides/astraquant-247-gate-ai-trading-bot.html) · [Fee Rebate Calculator](https://tradeskill.si/en/rebates.html?venue=gate)
