<div align="center">

# AstraQuant · Gate Edition

<a href="https://github.com/0xethanq"><img src="https://raw.githubusercontent.com/0xethanq/0xethanq/main/assets/fay.png" width="36" height="36" align="absmiddle" alt="" /> Maintained by 小菲鹅 FAY</a>

**Self-hosted 24/7 Gate.io V4 USDT-M perpetuals AI quant terminal (`v2.0.0`)**

[![Version-v2.0.0](https://img.shields.io/badge/Version-v2.0.0_GA-FF5E2B?style=flat-square)](https://gate.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Gate_V4_API-2354E6?style=flat-square)](https://www.gate.com/share/MCHDBKYF)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[Decisions](https://gate.astraquant.top/decisions) · [Ledger](https://gate.astraquant.top/ledger) · [Docs](https://gate.astraquant.top/docs) · [简体中文](README.md)

</div>

---

## Investigate a missing fill

Open the read-only Decisions and Ledger pages to compare plans with fills and fees. On your own instance, ask the [admin Agent](backend/docs/AGENT_GUIDE.md#english-guide) in Analyze mode to show the original action, rejection code and order status. Chat cannot place trades directly.

In the [Strategy Center](backend/docs/STRATEGY_STARTERS.md#english-guide), import an inactive suite, clone a candidate and compare replay costs and fills. Check shadow results and position handoff before publishing. Verify the version loaded on the next cycle.

## Overview

**AstraQuant Gate Edition** is a single-venue, self-hosted trading terminal for **Gate.io V4 USDT-Settled Perpetual Futures** (`BTC_USDT`, `ETH_USDT`, `SOL_USDT`, ...).

- **Gate V4 Signed REST & Market Data**: HMAC-SHA512 request signing (`id_string` safe), `contract_stats` open interest / long-short ratio, and multi-timeframe market factors.
- **Portfolio decisions** — A model or optional council proposes entries and exits. Execution checks price ordering, account limits and quotes before submission.
- **Trigger SL/TP Protection**: Synthetic OCO lifecycle over Gate `/api/v4/futures/usdt/price_orders` with native amend, post-fill protection placement, and orphan-order cleanup on close.
- **Single-Venue Credentials**: Uses `API Key + Secret Key` only (no passphrase) targeting `api.gateio.ws` (Live) and `fx-api-testnet.gateio.ws` (Sandbox), plus optional `ASTRA_STRICT_PROMO_MODE=1`.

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
# Set ASTRA_ADMIN_TOKEN (12–128 characters with letters and digits). Keep trading paused.
${EDITOR:-vi} backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build --wait
curl -fsS http://127.0.0.1:8081/api/v1/health
```

Sign in as `admin` at http://127.0.0.1:8081/admin/login. Verify the account, model and gateway before enabling entries. Edit `backend/config/.env` after first boot. See [recovery](RECOVERY_GUIDE.md).

[2.0.0 · Features and upgrade notes](backend/docs/INSIGHTS.md)

For host-side pinned upgrades, see [Stable release guide](backend/docs/STABLE_RELEASES.md).

---

## Gate Invitation & Opt-In Attribution

- **Optional referral**: The project owner may receive a share of fees. Check current terms before registering via [gate.com/share/MCHDBKYF](https://www.gate.com/share/MCHDBKYF) (code `MCHDBKYF`). Existing accounts work unchanged.
- **Opt-In Channel Attribution**: Orders attach `X-Gate-Channel-Id` **only** when explicitly enabled by the operator and `ASTRA_GATE_CHANNEL_ID` is configured.

---

## Sister Project: TradeSkill

- **Gate CLI & Research Skills**: [TradeSkill Gate Hub](https://tradeskill.si/en/exchanges/gate.html) ([`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)) — Keyless market intelligence & risk audit skills for Claude Code, Cursor, and Codex.
- **Deployment & Rebate Guide**: [Gate Edition Guide](https://tradeskill.si/en/guides/astraquant-247-gate-ai-trading-bot.html) · [Fee Rebate Calculator](https://tradeskill.si/en/rebates.html?venue=gate)
