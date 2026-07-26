# Contributing to My Bloomberg

## Workflow Overview

This project uses a three-tier branching strategy:

```
feature/* branches  →  Auto-merge to dev  →  Weekly manual promote to main
   (Harrish codes)      (CI/CD validates)        (Nitin gates)
```

## For Harrish (Product Developer)

### Getting Started

1. **Setup** (one time)
   - Follow [HARRISH_SETUP.md](HARRISH_SETUP.md)
   - Local environment ready
   - SSH key configured

2. **Daily Workflow**
   - Reference [HARRISH_DAILY_WORKFLOW.md](HARRISH_DAILY_WORKFLOW.md)
   - Pick feature from README
   - Write tests first (TDD)
   - Push to feature branch
   - GitHub auto-merges when tests pass

### Branch Naming

```
feature/watchlist-edit-email    ← Feature implementation
bugfix/price-sync-timeout       ← Bug fixes
refactor/data-model-cleanup     ← Refactoring
exp/telegram-alternative        ← Experiments
```

### Rules

**DO:**
- ✅ Write tests first (before code)
- ✅ Keep features small (2-4 hours max)
- ✅ Push regularly (every 30-60 min)
- ✅ Read Nitin's feedback (learn from comments)
- ✅ Ask questions (in PR comments or GitHub issues)

**DON'T:**
- ❌ Push to main or dev directly (branch protection prevents it)
- ❌ Edit: `src/models.py`, `src/fetchers/`, `src/email/` (Nitin territory)
- ❌ Commit `.env` file (it's in .gitignore)
- ❌ Skip tests (always write them)
- ❌ Use `git push -f` (force push breaks things)

### Quick Git Commands

```bash
# Start your day
source venv/bin/activate

# Create feature branch
git checkout -b feature/your-feature-name

# Before pushing, verify
python scripts/self_test.py

# Commit and push
git add .
git commit -m "[FEATURE] Brief description"
git push origin feature/your-feature-name

# GitHub does the rest automatically!
```

### Code Review Process

Every week, Nitin reviews your features in a batch:

```
Monday morning: Nitin reviews all features from last week
└─ Leaves teaching comments in PR
└─ You read feedback and learn
└─ Next feature, you apply what you learned
```

Comments might look like:
```
💡 Nice work on the email parser!
   One pattern to note: We use regex for validation elsewhere.
   See src/features/price_alert.py line 42.
   Not blocking — just something to keep in mind!
```

---

## For Nitin (Tech Lead)

### Your Role

- ✅ Set up infrastructure (one time)
- ✅ Review Harrish's code weekly (Monday ritual)
- ✅ Teach via code comments (not blocking)
- ✅ Maintain production safety (gate to main)
- ✅ Handle src/models.py, src/fetchers/, src/email/

### Weekly Ritual (Monday 9 AM, 45 min)

```
9:00: Pull changes from dev branch
9:10: Review all features Harrish pushed this week
9:30: Leave 2-3 teaching comments per feature
9:50: Create promotion PR (dev → main)
10:00: Merge and close
```

### Code Review Checklist

```
FUNCTIONALITY
☐ Matches README spec?
☐ Tests comprehensive? (edge cases covered)
☐ Any obvious bugs?

CODE QUALITY
☐ Follows existing patterns?
☐ Clear naming?
☐ No unnecessary complexity?

SECURITY
☐ No secrets (API keys, passwords)?
☐ Validates input?
☐ Dependencies safe?

TEACHING
☐ One compliment (what he did well)
☐ One pattern reference
☐ One suggestion (non-blocking)

DECISION
☐ Ready for main?
```

### Branch Protection (Your Setup)

See [NITIN_FINAL_CHECKLIST.md](docs/NITIN_FINAL_CHECKLIST.md) for setup instructions.

```
main branch:
- Require 1 approval (you)
- Require status checks pass
- Require branches up to date
- Only you can push
- No force push

dev branch:
- Allow auto-merge (when tests pass)
- Auto-delete feature branches after merge
```

---

## File Structure

```
my-bloomberg/
├── src/
│   ├── models.py              ← (Nitin only)
│   ├── fetchers/              ← (Nitin only)
│   ├── email/                 ← (Nitin only)
│   └── features/              ← (Harrish writes here)
│
├── tests/
│   └── features/              ← (Harrish writes tests here)
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PATTERNS.md
│   └── LEARNINGS.md
│
├── scripts/
│   └── self_test.py           ← (Run before pushing)
│
├── .github/workflows/         ← (Auto CI/CD)
│
├── CONTRIBUTING.md            ← (You are here)
├── TASKS.md                   ← (Track work)
├── TOKENS.md                  ← (Track efficiency)
├── PATTERNS.md                ← (Learned patterns)
├── LEARNINGS.md               ← (Weekly notes)
└── README.md                  ← (Spec)
```

---

## Communication

### GitHub PRs
- Teaching comments
- Feature feedback
- Architecture discussions

### GitHub Issues
- Blockers
- Questions
- Planning

### PATTERNS.md
- Codified learnings
- Pattern library
- Reference

### LEARNINGS.md
- Weekly reflections
- Growth tracking
- Insights

---

## Questions?

- **Harrish:** See HARRISH_DAILY_WORKFLOW.md or ask Nitin in PR comments
- **Nitin:** See NITIN_FINAL_CHECKLIST.md or review other open-source projects for inspiration
- **Both:** Ask Claude directly in sessions
