import asyncio
import websockets
from api_client import PrivatBankAPI
from logger import log_exchange_command

CLIENTS = set()

async def send_to_all(message: str):
    """Send a message to all connected clients."""
    for client in CLIENTS.copy():
        try:
            await client.send(message)
        except Exception:
            CLIENTS.discard(client)

def format_rates(rates):
    """Format exchange rates for user-friendly output."""
    lines = []
    for day in rates:
        for date, day_rates in day.items():
            lines.append(f"Дата: {date}")
            if not day_rates:
                lines.append("  Даних немає.")
            else:
                for cur, vals in day_rates.items():
                    lines.append(f"  {cur}: продаж {vals['sale']}, купівля {vals['purchase']}")
    return "\n".join(lines)

async def handle_client(websocket):
    CLIENTS.add(websocket)
    client = PrivatBankAPI()

    try:
        async for message in websocket:
            parts = message.strip().split()

            if not parts:
                continue

            if parts[0].lower() == "exchange":
                await log_exchange_command(message)

                days = 1
                if len(parts) > 1 and parts[1].isdigit():
                    days = min(int(parts[1]), 10)

                rates = await client.get_exchange_rates(days)
                await send_to_all(format_rates(rates))
            else:
                await send_to_all(f"Користувач: {message}")
    finally:
        CLIENTS.discard(websocket)

async def main():
    async with websockets.serve(handle_client, "localhost", 8765):
        print("WebSocket сервер запущено на ws://localhost:8765")
        await asyncio.Future()