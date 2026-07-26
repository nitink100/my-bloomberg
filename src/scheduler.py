"""Scheduler - Daily digest automation"""

import schedule
import time
from datetime import datetime
from src.database import init_db
from src.email_client import EmailClient

def schedule_daily_digest():
    """Schedule daily digest for all users (production use)."""
    
    schedule.every().day.at("09:00").do(send_all_digests)
    
    print("📅 Scheduler started (Ctrl+C to stop)")
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n📌 Scheduler stopped")

def send_all_digests():
    """Send digest to all active users."""
    # This is where Harrish's features will integrate
    # It will call functions from src/features/ to build the digest
    
    print(f"🚀 Sending digests at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    # Digest logic will be added via Harrish's features

def send_test_digest(email: str):
    """Send test digest (for development)."""
    client = EmailClient()
    
    body = """
    <h1>📊 My Bloomberg - Daily Digest</h1>
    <p>This is a test digest.</p>
    <p>Real digests will include:</p>
    <ul>
        <li>Price changes</li>
        <li>News alerts</li>
        <li>Your watchlist</li>
    </ul>
    """
    
    client.send_digest(email, "📊 My Bloomberg - Daily Digest", body)

if __name__ == "__main__":
    init_db()
    send_test_digest("test@example.com")
