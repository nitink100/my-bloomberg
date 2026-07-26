# Architecture Overview

## System Design

My Bloomberg is a personal daily market briefing application with multi-user support.

### Core Components

#### 1. **Data Layer** (`src/models.py`)
- Users (multi-tenant)
  - `user_id`: unique identifier
  - `email`: email address
  - `timezone`: user's timezone
  
- Watchlists (per user)
  - `watchlist_id`: unique identifier
  - `user_id`: owner
  - `symbols`: list of stock symbols [AAPL, TSLA, ...]
  - `quantities`: number of shares per symbol

#### 2. **API Integrations** (`src/fetchers/`)

**yfinance** (free stock prices)
- Current price for symbols
- Historical price data
- Price changes ($ and %)

**News APIs** (free news sources)
- Latest news per symbol
- News materiality scoring
- Confirmation status (confirmed vs. reported)

#### 3. **Email Layer** (`src/email/`)
- Send daily digest emails
- Parse email replies for watchlist edits
- Confirm edits back to user

#### 4. **Features** (`src/features/`)
- Watchlist management (create, edit, delete)
- Digest generation (daily market briefing)
- Price analysis (highs, lows, changes)
- News integration (material news only)

---

## Data Flow

```
User's Watchlist
    ↓
Fetch Prices (yfinance)
Fetch News (News API)
    ↓
Calculate Changes & Rating
    ↓
Format Email Digest
    ↓
Send to User Email
    ↓
User replies to email: "EDIT AAPL 50"
    ↓
Parse Email Command
    ↓
Update Watchlist
    ↓
Confirm to User
```

---

## Multi-Tenant Design

Every user has:
- Separate watchlist
- Separate email inbox
- Separate timezone settings
- Separate digest history

**Why:** Flexible for future expansion (multiple users, pricing tiers, etc.)

---

## Security Boundaries

### Harrish Can Modify
```
✅ src/features/       (new features)
✅ tests/features/     (tests)
```

### Only Nitin Modifies
```
❌ src/models.py       (data schema - breaks multi-tenant if wrong)
❌ src/fetchers/       (API clients - needs careful error handling)
❌ src/email/          (email delivery - can lose user data if broken)
❌ requirements.txt    (dependencies - security implications)
```

---

## Tech Stack

- **Language:** Python 3.11+
- **Email:** SMTP (Gmail)
- **Price Data:** yfinance (free)
- **News Data:** News APIs (free)
- **Testing:** pytest
- **CI/CD:** GitHub Actions
- **Deployment:** (TBD)

---

## Current Status

### Complete
- ✅ Project structure
- ✅ CI/CD setup
- ✅ Testing framework
- ✅ Collaboration system

### In Progress
- 🔄 Feature development (Harrish)

### Planned
- ⏳ Database schema
- ⏳ Email parsing
- ⏳ Daily digest generation
- ⏳ Production deployment

---

## Design Decisions

### Multi-tenant from Day 1
**Why:** Retrofitting multi-tenancy is expensive. Build for it now.

### Email-based UX
**Why:** Simple for users, no app installation needed, reply-based editing.

### Free APIs Only (MVP)
**Why:** Keep costs down during development. Upgrade later if needed.

### Tests First (TDD)
**Why:** Catches bugs early, clarifies requirements, easier refactoring.

---

## Future Considerations

- Database persistence (currently in memory / local)
- User authentication & authorization
- Telegram/WhatsApp alternatives to email
- Machine learning for news relevance
- Portfolio analytics & recommendations
- Paid tiers (premium features)

---

## Questions?

- Check with Nitin for architectural decisions
- Reference PATTERNS.md for implementation examples
- See LEARNINGS.md for past insights
