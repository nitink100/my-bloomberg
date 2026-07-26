# Efficiency Skills
## How to Code Smart & Save Tokens

You share Nitin's Claude account. Budget is real. Learn these skills.

---

## Token Reality

**Weekly Budget:** 200K tokens

**Your Allocation:** ~140K for features (2-3 features/week)

**Per Feature:** ~40-50K tokens = 1-2 hours chatting

### Token Savers ✅
```
- Work locally first (don't chat about exploration)
- Specific questions (copy-paste errors, not descriptions)
- Check PATTERNS.md before asking
- Use templates (don't start from scratch)
- Read error messages (I can help faster)
```

### Token Killers ❌
```
- Exploring random approaches (huge waste)
- Vague questions (need 10 clarifications)
- Asking same question twice
- Pushing broken code to GitHub
- Skipping edge case testing
```

---

## Before You Chat

**Checklist:**
```
□ Did I read README.md? (understand spec)
□ Did I check PATTERNS.md? (already done?)
□ Did I check LEARNINGS.md? (did we learn this?)
□ Did I try locally for 10 min? (self-reliant first)
□ Do I have error message? (copy-pasted exactly)
□ Can I explain in 2 sentences? (clear + concise)
```

---

## Good vs Bad Questions

**Good:** "My test fails: [error]. Why?"
→ Specific, I can help immediately. ~5 min chat.

**Bad:** "Can you help me write validation?"
→ Vague. Need 10 clarifications. Wastes tokens.

---

## Testing Efficiently

**Always:**
```
1. Write tests FIRST (TDD)
2. Run tests every 5-10 min (know if on track)
3. Cover edge cases (not just happy path)
4. Test locally before pushing (don't let GitHub discover bugs)
```

**Test Template:** (Copy & adapt)
```python
def test_happy_path(self):
    result = my_function("valid")
    assert result["status"] == "success"

def test_edge_case_empty(self):
    with pytest.raises(ValueError):
        my_function("")

def test_edge_case_invalid(self):
    with pytest.raises(ValueError):
        my_function("bad input")
```

---

## Pattern Reuse

**ALWAYS check PATTERNS.md first.**

```
Need: Parse email
1. Open PATTERNS.md
2. Search: "parse"
3. Found: Example code
4. Copy & adapt
5. Done in 5 min!

SAVES: 30 min + tokens!
```

**Add patterns as you go:**
When you discover something useful, add to PATTERNS.md so next feature is faster.

---

## When to Ask vs Code

**Ask when:**
- Test fails with error → ask why
- Stuck after 10 min → ask for help
- Unsure of pattern → ask for guidance

**Code when:**
- Following a template → just adapt
- Similar to existing code → copy-paste
- You understand the requirement → just do it

**Decision:**
```
Understand requirement?
└─ YES: Know the pattern?
    ├─ YES (in PATTERNS.md): Copy & adapt
    └─ NO: Try 10 min locally, then ask
```

---

## Efficient Communication

**Be Clear:**
```
Working on: Watchlist validation (README#validation)
Feature: Reject quantities <1 or >100K
Test: test_quantity_too_high
Error: assert False, expected ValueError
Code: if qty > 100K: return {"error": ...}
Tried: Raising ValueError instead, but test wants dict
```
→ Clear. Can help immediately.

**Show Effort:**
```
✅ "I tried X approach, got this error, what am I missing?"
❌ "Can you write this for me?"
```

→ Respect the shared budget!

---

## Weekly Review

Every Friday:
```
This week I:
- Shipped [N] features
- Used [N]K tokens total
- Avg [N]K per feature
- Am I improving? ← key question

What was efficient:
- Using PATTERNS.md saved hours
- TDD caught bugs early

What was inefficient:
- Spent too long on [problem]
- Should've asked earlier

Next week I'll:
- Focus on [improvement]
- Learn [pattern]
```

Log in LEARNINGS.md

---

## Key Skills

✅ Read error messages (I explain them fast)  
✅ Work locally first (test before asking)  
✅ Use templates (don't build from scratch)  
✅ Reuse patterns (faster each feature)  
✅ Ask specific questions (clear = fast help)  
✅ Test edge cases (comprehensive)  
✅ Check before asking (PATTERNS.md, LEARNINGS.md)  

---

## Your Goal

**Ship great features. Learn patterns. Save tokens.**

You'll get better every week. Keep learning! 🚀

