"""Main CLI - Entry point for My Bloomberg"""

import click
from src.database import init_db, create_user, get_user, get_watchlist, add_to_watchlist
from src.scheduler import schedule_daily_digest
import os

@click.group()
def cli():
    """My Bloomberg - Personal market briefing"""
    if not os.path.exists("my_bloomberg.db"):
        init_db()

@cli.command()
@click.option("--email", prompt="Email address", help="Your email")
@click.option("--timezone", default="Asia/Kolkata", help="Your timezone")
def signup(email, timezone):
    """Create new user."""
    user = get_user(email)
    if user:
        click.echo(f"❌ User {email} already exists")
        return
    
    create_user(email, timezone)
    click.echo(f"✅ Welcome {email}!")
    click.echo(f"📧 Daily digest will be sent to {email}")

@cli.command()
@click.option("--email", prompt="Email address")
def add_watchlist(email):
    """Add stock to watchlist."""
    user = get_user(email)
    if not user:
        click.echo("❌ User not found. Please signup first.")
        return
    
    symbol = click.prompt("Stock symbol").upper()
    quantity = click.prompt("Quantity", type=int)
    
    add_to_watchlist(user["id"], symbol, quantity)
    click.echo(f"✅ Added {symbol} x{quantity} to watchlist")

@cli.command()
@click.option("--email", prompt="Email address")
def view_watchlist(email):
    """View your watchlist."""
    user = get_user(email)
    if not user:
        click.echo("❌ User not found")
        return
    
    items = get_watchlist(user["id"])
    click.echo("\n📊 Your Watchlist:")
    for item in items:
        click.echo(f"  {item['symbol']}: {item['quantity']} shares")

@cli.command()
@click.option("--test", is_flag=True, help="Send test digest")
def send_digest(test):
    """Send daily digest (or test digest)."""
    if test:
        click.echo("📧 Sending test digest...")
        # Will implement actual digest logic
        click.echo("✅ Test digest would be sent here")
    else:
        click.echo("📅 Starting scheduler...")
        schedule_daily_digest()

if __name__ == "__main__":
    cli()
