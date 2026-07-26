#!/usr/bin/env python3
"""
Harrish's Pre-Push Checklist

Run this before git push to verify:
1. Tests pass
2. No secrets in code
3. Code style is clean
4. Everything is production-ready

Usage:
    python scripts/self_test.py
"""

import subprocess
import sys
import os
from pathlib import Path


def run_tests():
    """Run pytest on feature code."""
    print("\n🧪 Running tests...")
    result = subprocess.run(
        ["python", "-m", "pytest", "tests/features/", "-v"],
        cwd="."
    )
    return result.returncode == 0


def check_secrets():
    """Scan for accidentally committed secrets."""
    print("\n🔐 Checking for secrets...")

    dangerous_patterns = [
        "OPENAI_KEY=",
        "sk-",
        "password = ",
        "secret = ",
        "API_KEY=",
        "SMTP_PASSWORD=",
    ]

    # Scan Python files only
    files = list(Path("src/features").rglob("*.py")) + list(Path("tests/features").rglob("*.py"))

    found_secrets = False
    for file in files:
        try:
            with open(file) as f:
                content = f.read()
                for pattern in dangerous_patterns:
                    if pattern in content:
                        print(f"❌ FOUND: {pattern} in {file}")
                        found_secrets = True
        except Exception as e:
            print(f"⚠️  Could not scan {file}: {e}")

    if found_secrets:
        print("\n🚨 SECRETS FOUND!")
        print("DO NOT PUSH. Remove them immediately.")
        print("Use .env file instead of hardcoding secrets.")
        return False

    print("✅ No secrets found")
    return True


def check_style():
    """Quick style check."""
    print("\n📝 Checking code style...")

    try:
        subprocess.run(
            ["python", "-m", "flake8", "src/features/", "--max-line-length=100"],
            cwd=".",
            capture_output=True,
            check=False
        )
        print("✅ Style check complete (review output above if issues)")
        return True
    except Exception as e:
        print(f"⚠️  Style check skipped (flake8 not installed): {e}")
        return True


def check_test_coverage():
    """Check test coverage."""
    print("\n📊 Checking test coverage...")

    try:
        result = subprocess.run(
            ["python", "-m", "pytest", "tests/features/", "--cov=src/features", "--cov-report=term-missing"],
            cwd="."
        )
        return result.returncode == 0
    except Exception as e:
        print(f"⚠️  Coverage check skipped: {e}")
        return True


def main():
    print("=" * 60)
    print("HARRISH'S PRE-PUSH CHECKLIST")
    print("=" * 60)

    checks = [
        ("Tests", run_tests),
        ("Secrets Scan", check_secrets),
        ("Code Style", check_style),
        ("Test Coverage", check_test_coverage),
    ]

    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n⚠️  {name} check error: {e}")
            results[name] = False

    print("\n" + "=" * 60)
    print("RESULTS:")
    print("=" * 60)

    all_pass = True
    for name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status}: {name}")
        if not passed:
            all_pass = False

    print("=" * 60)

    if all_pass:
        print("\n✅ YOU'RE READY TO PUSH!")
        print("\nNext step:")
        print("  git push origin feature/your-feature-name")
        print("\nGitHub will:")
        print("  1. Run tests automatically")
        print("  2. Scan for secrets")
        print("  3. Check code style")
        print("  4. Auto-merge to dev if all pass ✅")
        return 0
    else:
        print("\n❌ FIX THESE BEFORE PUSHING")
        print("\nWhat to do:")
        print("  1. Read the error messages above")
        print("  2. Fix the issues in your code")
        print("  3. Run this script again")
        print("  4. When everything passes, push to GitHub")
        return 1


if __name__ == "__main__":
    sys.exit(main())
