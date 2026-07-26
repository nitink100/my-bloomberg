# Harrish's Complete Handbook
## Your Guide to Building Features in Claude

**Start here.** This is everything you need to work independently.

---

## Quick Start (5 min)

```bash
# 1. Clone repo
git clone https://github.com/nitink100/my-bloomberg.git
cd my-bloomberg

# 2. Setup Python
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Verify it works
python scripts/self_test.py
# Should show: ✅ YOU'RE READY TO PUSH!
```

**You're ready!** Now read: [Full Handbook Below]

---

## What You'll Do

1. **Pick a feature** from README.md
2. **Write tests first** (use template)
3. **Implement code** (make tests pass)
4. **Push to GitHub** (auto-merge to dev)
5. **Nitin reviews weekly** (you learn via comments)
6. **Repeat** each week

---

## Your Boundaries (IMPORTANT)

### You Write Here ✅
```
src/features/          ← Your features
tests/features/        ← Your tests
docs/ (some)          ← Documentation
```

### DON'T Touch ❌
```
src/models.py         ← Nitin only (data schema)
src/fetchers/         ← Nitin only (APIs)
src/email/            ← Nitin only (email delivery)
requirements.txt      ← Ask Nitin first
.env file            ← Use .env.example template
```

---

## Claude Rules (How to Chat With Me)

### When You Start a Chat
I'll ask: **"Are you Harrish or Nitin?"**

**You say:** `"I'm Harrish"`

Then I'll give you:
- ✅ Simple explanations
- ✅ Step-by-step guidance
- ✅ Learning-focused feedback
- ✅ No unnecessary jargon

### Tell Me Your Context
Each session, say:
```
"I'm Harrish. Working on: [FEATURE NAME]
Status: [just starting / writing tests / implementing]
Stuck on: [specific problem if any]"
```

### Good vs Bad Questions

**Good Questions:**
```
"My test fails with: [error message]. Why?"
"Should I use dict or if-else here?"
"I'm stuck after 10 min of trying. Help?"
```

**Bad Questions:**
```
"Build this for me"
"How do I code?"
"Is my code good?"
```

### Token Reality
You share Nitin's budget. Be smart:
```
✅ Work locally first
✅ Check PATTERNS.md before asking
✅ Specific questions save tokens
✅ Copy templates, adapt
✅ Ask when truly stuck
```

---

## Daily Workflow

### Morning (5 min)
```bash
source venv/bin/activate
git pull origin dev
# You're ready!
```

### Pick Feature (10 min)
1. Open README.md
2. Find "Ready to Start" feature
3. Read the requirement
4. Pick something ~2-4 hours

### Write Tests (TDD - 30-60 min)

**ALWAYS write tests first.** This is non-negotiable.

```bash
touch tests/features/test_my_feature.py
```

**Copy this template, adapt it:**
```python
"""
Tests for: [Feature Name]
Spec: README#[section]
"""

import pytest
from src.features.my_feature import my_function

class TestMyFeature:
    def test_happy_path(self):
        """Normal case."""
        result = my_function("input")
        assert result["status"] == "success"
    
    def test_edge_case_1(self):
        """Edge case."""
        with pytest.raises(ValueError):
            my_function("bad")
    
    def test_edge_case_2(self):
        """Another edge case."""
        result = my_function("")
        assert result == None
```

**Run tests (will fail - expected!):**
```bash
pytest tests/features/test_my_feature.py -v
```

### Write Code (1-2 hours)

Now make tests pass.

```bash
touch src/features/my_feature.py
```

**Write implementation:**
```python
"""
Implements: [Feature Name]
Spec requirement: [quote from spec]
"""

def my_function(input_value: str) -> dict:
    """What does this do?
    
    Args:
        input_value: What is this?
    
    Returns:
        dict with result
    
    Raises:
        ValueError: If invalid
    """
    
    if not input_value:
        return None
    
    if input_value == "bad":
        raise ValueError("Bad input")
    
    return {"status": "success", "value": input_value}
```

**Run tests again:**
```bash
pytest tests/features/test_my_feature.py -v
# Should show: PASSED ✅
```

### Verify (10 min)
```bash
python scripts/self_test.py
# Shows:
# ✅ Tests pass
# ✅ No secrets found
# ✅ Code style OK
# ✅ YOU'RE READY TO PUSH!
```

### Push (5 min)
```bash
git add .
git commit -m "[FEATURE] Brief description"
git push origin feature/your-feature-name
```

### GitHub Auto-Merges ✅
```
Your push → Tests run → Pass → Auto-merge to dev
You're done! Move to next feature.
```

### End of Week (Friday)
```bash
# Reflect on LEARNINGS.md
# Log tokens in TOKENS.md
```

---

## Common Files

```
README.md           ← What to build
CONTRIBUTING.md     ← Workflow rules
PATTERNS.md         ← How we do things
LEARNINGS.md        ← What we've learned
TOKENS.md           ← Token tracking
EFFICIENCY_SKILLS.md ← Smart coding tips
```

---

## Git Commands You'll Use

```bash
# Start
source venv/bin/activate

# Create branch
git checkout -b feature/your-feature

# Before push
python scripts/self_test.py

# Push
git add .
git commit -m "[FEATURE] Description"
git push origin feature/your-feature

# Check status
git status
git diff
```

---

## When Stuck

1. Check PATTERNS.md (is this already done?)
2. Check LEARNINGS.md (did we learn this?)
3. Try locally for 10 min
4. Start Claude chat with specifics

---

## Success Checklist

- [ ] Repo cloned locally
- [ ] Python venv created
- [ ] Dependencies installed
- [ ] self_test.py passes
- [ ] README.md read
- [ ] First feature picked
- [ ] Tests template saved
- [ ] Ready to code

**You're ready to build! 🚀**

