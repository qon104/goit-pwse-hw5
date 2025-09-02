from datetime import datetime

async def log_exchange_command(message: str):
    """Log exchange command with timestamp to a file."""
    with open("exchange.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} - {message}\n")