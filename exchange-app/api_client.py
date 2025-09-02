import aiohttp
from datetime import datetime, timedelta
from typing import List, Dict, Any, Tuple, Optional

class PrivatBankAPI:
    BASE_URL = "https://api.privatbank.ua/p24api/exchange_rates?json&date={}"

    def __init__(self):
        pass

    async def fetch_rates(self, session: aiohttp.ClientSession, date: str) -> Optional[Dict[str, Any]]:
        """Fetch exchange rates for a specific date."""
        url = self.BASE_URL.format(date)
        try:
            async with session.get(url) as resp:
                if resp.status != 200:
                    print(f"Error {resp.status} while fetching rates for {date}")
                    return None
                return await resp.json()
        except aiohttp.ClientError:
            print(f"[!] Network error for {date}")
            return None

    async def get_exchange_rates(
        self, days: int, currencies: Tuple[str, ...] = ("EUR", "USD")
    ) -> List[Dict[str, Dict[str, Dict[str, float]]]]:
        """Get exchange rates for the last N days for specified currencies."""
        today = datetime.now()
        results = []

        async with aiohttp.ClientSession() as session:
            for i in range(days):
                date = (today - timedelta(days=i)).strftime("%d.%m.%Y")
                data = await self.fetch_rates(session, date)

                if not data:
                    results.append({date: {}})
                    continue

                day_rates = {}
                for rate in data.get("exchangeRate", []):
                    currency = rate.get("currency")
                    if currency in currencies:
                        day_rates[currency] = {
                            "sale": rate.get("saleRate") or rate.get("saleRateNB", 0),
                            "purchase": rate.get("purchaseRate") or rate.get("purchaseRateNB", 0),
                        }

                results.append({date: day_rates})

        return results