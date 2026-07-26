# My Bloomberg

A personal daily market briefing app: news + price coverage for a watchlist of stocks/crypto/commodities, rated Red/Yellow/Green by urgency — Bloomberg-style, simplified. Long-term goal: a product filling the price gap between Bloomberg/FactSet and cheaper alternatives.

Spec authored by Bittu, built by [Nitin]. This README is the source of truth for the current spec — it supersedes any earlier chat messages.

## Locked decisions (v4, 2026-07-15)

- **Delivery:** email (not Telegram — availability/security concerns ruled it out)
- **Access model:** closed beta, but multi-tenant data model from day one (per-user watchlists, not one shared list)
- **Watchlist editing:** reply-to-email (subscriber replies with tickers to add/remove)
- **When markets are closed:** digest becomes an "overnight cues" briefing (no price ratings, since there's nothing to rate)
- **Rating logic — two inputs, take the higher:**
  - *News materiality* (works even when markets closed): 🔴 regulatory/systemic/>₹1,000cr or $100M+/insolvency/leadership exits/major M&A · 🟡 single-company contained impact · 🟢 routine/rumor/informational
  - *Price move* (only when markets open): 🔴 >3% · 🟡 1–3% · 🟢 <1%
  - A 🟢 price move with 🔴 news still shows Red (news not yet priced in). A big price move with no clear news shows Yellow, flagged explicitly as "no clear news driver found."
  - Every Red/Yellow item tagged **Confirmed** (official) or **Reported** (unconfirmed/sourced)
- **Display format:** raw number + color together (Yahoo Finance style) — color is a sort/priority signal, the number is the real information
- **Newsletter sections** (only shown if there's real content — no filler):
  1. 🌍 Global Macro & Geopolitics
  2. 📈 Macro Data & Commodities (inflation, currency, bonds, oil/gold/silver)
  3. 🌾 Seasonal/Structural Watch (slow-moving recurring themes, updates weekly/monthly)
  4. 📊 Index Levels & Flow Data (Nifty/Sensex, FII/DII flows)
  5. 🏢 Corporate & Sector News (main bucket)
  6. ⚠️ Public Interest / Consumer Safety Alert (optional, not stock-related)
- **Auto-generated sentiment summary** at the top of the email, no human review for MVP

If sections 1/2/3/6 feel like scope bloat for v1, ship with just 4 and 5 first.

## Starting watchlist

| Category | Tickers |
|---|---|
| US stocks/ETFs | IBIT, SNDK, MU, GLD |
| Indian stocks/ETFs | Tata Capital, Motherson, Infosys, Goldbees, Silverbees |
| Crypto | Bitcoin |
| Currency | USD/INR |

## Known limitations (accepted, not blockers)

- Free-tier APIs may lag 15–20 min / cap daily requests — not real-time
- Ratings will feel imperfect early on since context-detection is new

## Build plan

1. ✅ Watchlist + live price fetch (hardcoded, single script)
2. News fetch + ticker matching → raw headline list
3. Red/Yellow/Green rating logic (price-only first, then layer in news materiality via LLM)
4. Assemble Morning Digest as HTML email → send to self
5. Move watchlist to a database, multi-tenant shape
6. Reply-to-email watchlist editing (inbound webhook)
7. Standing sections, one at a time
8. Flash alerts + follow-up linking
9. Invite first beta users

## Stack

- Python
- Prices: `yfinance` (free, no signup)
- Database: TBD (Supabase planned)
- Email: TBD (Postmark planned — send + inbound reply parsing)
- LLM: Claude API (rating logic, sentiment summary)
- Hosting/scheduling: TBD (GitHub Actions cron planned for MVP)

Budget: free tiers only until we hit a real limitation.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python price_check.py
```
