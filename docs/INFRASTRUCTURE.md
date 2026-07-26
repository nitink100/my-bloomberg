# Infrastructure Setup
## How My Bloomberg Works (Behind the Scenes)

This document explains the infrastructure that Harrish doesn't need to touch.

---

## Architecture

```
┌─────────────────────────────────────────┐
│         CLI / Entry Point               │
│         (src/cli.py)                    │
└────────┬────────────────────────────────┘
         │
         ├─→ Database (SQLite)
         │   └─ users, watchlists, digests
         │
         ├─→ Scheduler (Cron)
         │   └─ Daily digest automation
         │
         ├─→ Email Client (SMTP)
         │   └─ Send/receive emails
         │
         └─→ Features (Harrish writes these!)
             ├─ src/features/watchlist_validation.py
             ├─ src/features/email_parser.py
             └─ ... (Harrish adds more)
```

---

## Files

### src/database.py
Handles all database operations:
- User management (create, fetch)
- Watchlist management (add, remove, view)
- Digest logging

**Nitin maintains.** Harrish uses functions from here in his features.

### src/email_client.py
Sends and parses emails:
- `send_digest()` - Send daily briefing
- `parse_reply()` - Parse email commands

**Nitin maintains.** Harrish writes features that use this.

### src/scheduler.py
Schedules daily digest:
- `schedule_daily_digest()` - Runs at user's time
- `send_all_digests()` - Sends to all users

**Nitin maintains.** Calls Harrish's features to build content.

### src/cli.py
Command-line interface:
```bash
# Signup
python -m src.cli signup

# Add to watchlist
python -m src.cli add-watchlist

# View watchlist
python -m src.cli view-watchlist

# Send digest
python -m src.cli send-digest
```

**Nitin maintains.** User-facing commands.

---

## Database Schema

### users
```
id          INTEGER (primary key)
email       TEXT (unique)
timezone    TEXT (default: Asia/Kolkata)
created_at  TIMESTAMP
```

### watchlists
```
id          INTEGER (primary key)
user_id     INTEGER (foreign key)
symbol      TEXT (AAPL, TSLA, etc.)
quantity    INTEGER
```

### digests
```
id          INTEGER (primary key)
user_id     INTEGER (foreign key)
sent_at     TIMESTAMP
content     TEXT (email HTML)
```

---

## How Harrish's Features Integrate

### Example: Watchlist Validation Feature

**Harrish writes:** (src/features/watchlist_validation.py)
```python
def validate_quantity(symbol: str, quantity: int) -> dict:
    if quantity < 1 or quantity > 100000:
        raise ValueError("Invalid quantity")
    return {"valid": True}
```

**Nitin uses it:** (in src/cli.py)
```python
from src.features.watchlist_validation import validate_quantity

# When user adds to watchlist:
validate_quantity(symbol, quantity)  # Harrish's feature
add_to_watchlist(user_id, symbol, quantity)  # Database layer
```

### Workflow
```
User runs CLI
  ↓
CLI calls Harrish's feature (validation)
  ↓
Feature runs (Harrish wrote this)
  ↓
CLI calls database layer
  ↓
Data saved to SQLite
```

**Harrish writes features. Nitin connects them.**

---

## Running the App

### Development

```bash
# Initialize database
python -m src.database

# CLI (interactive)
python -m src.cli signup
python -m src.cli add-watchlist
python -m src.cli view-watchlist

# Send test digest
python -m src.scheduler
```

### Production (Scheduled)

```bash
# Runs daily at 9 AM (user's timezone)
python -m src.scheduler
```

---

## Setup Checklist

- [x] Database schema created
- [x] Email client configured
- [x] Scheduler implemented
- [x] CLI entry point ready
- [ ] Environment variables set (.env)
- [ ] SMTP credentials configured (Gmail app password)
- [ ] Database initialized (first run)
- [ ] Test digest sent (verify email works)

---

## Environment Variables (.env)

```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
```

**Never commit .env!** It's in .gitignore.

---

## Boundaries

### Nitin Owns
```
✅ src/database.py
✅ src/email_client.py
✅ src/scheduler.py
✅ src/cli.py
✅ Infrastructure & deployment
```

### Harrish Owns
```
✅ src/features/* (all features)
✅ tests/features/* (all tests)
✅ Writing feature logic
```

---

## Expansion Points

Where Harrish's features hook in:

```
1. Watchlist Validation
   → src/features/watchlist_validation.py
   → Called by cli.py add_watchlist()

2. Email Parsing
   → src/features/email_parser.py
   → Called by email_client.parse_reply()

3. Price Analysis
   → src/features/price_analysis.py
   → Called by scheduler send_all_digests()

4. News Filtering
   → src/features/news_filter.py
   → Called by scheduler send_all_digests()

... (Harrish keeps adding features)
```

---

## No Magic

Everything is explicit and readable:

- Database calls are direct (no ORM)
- Email is standard SMTP
- Scheduler is standard Python schedule library
- CLI is Click framework

**Simple. Testable. Understandable.**

---

## Next Steps

1. [ ] Set .env with your Gmail credentials
2. [ ] Run `python -m src.database` (create tables)
3. [ ] Run `python -m src.cli signup` (create user)
4. [ ] Harrish writes features in src/features/
5. [ ] Nitin integrates features into CLI/scheduler
6. [ ] Deploy & run scheduler

---

## Questions?

This infrastructure is YOURS (Nitin) to maintain.  
Harrish writes features in src/features/ only.

Clear separation = easy to work on independently.

