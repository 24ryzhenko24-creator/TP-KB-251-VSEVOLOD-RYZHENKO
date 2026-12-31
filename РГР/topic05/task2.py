"""Тема 5. Завдання 2. Конвертація EUR, USD або PLN у гривні за курсом НБУ."""

from decimal import Decimal, DecimalException, ROUND_HALF_UP


NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchangenew?json"
CURRENCIES = ("EUR", "USD", "PLN")


def fetch_rates():
    try:
        import requests
        if not hasattr(requests, "get"):
            raise ImportError("Incomplete requests installation")
    except ImportError as error:
        raise RuntimeError("Install requests: python -m pip install requests") from error

    try:
        response = requests.get(NBU_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as error:
        raise RuntimeError(f"NBU API request failed: {error}") from error

    if not isinstance(data, list):
        raise ValueError("Unexpected NBU API response")
    rates = {}
    dates = {}
    for row in data:
        if isinstance(row, dict) and row.get("cc") in CURRENCIES:
            try:
                rate = Decimal(str(row.get("rate")))
            except DecimalException as error:
                raise ValueError("Invalid NBU rate") from error
            if not rate.is_finite() or rate <= 0:
                raise ValueError("Invalid NBU rate")
            rates[row["cc"]] = rate
            dates[row["cc"]] = row.get("exchangedate", "")
    if any(currency not in rates for currency in CURRENCIES):
        raise ValueError("NBU API response is missing EUR, USD or PLN")
    return rates, dates


def convert_to_uah(amount, currency, rates):
    currency = currency.strip().upper()
    if currency not in CURRENCIES:
        raise ValueError("Currency must be EUR, USD or PLN")
    amount = Decimal(str(amount))
    if not amount.is_finite() or amount < 0:
        raise ValueError("Amount must be a nonnegative finite number")
    try:
        return (amount * rates[currency]).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except DecimalException as error:
        raise ValueError("Amount outside the numeric range") from error


def main():
    try:
        amount = Decimal(input("Amount: ").replace(",", "."))
        if not amount.is_finite() or amount < 0:
            raise ValueError("Amount must be a nonnegative finite number")
        currency = input("Currency [EUR, USD, PLN]: ").strip().upper()
        if currency not in CURRENCIES:
            raise ValueError("Currency must be EUR, USD or PLN")
        rates, dates = fetch_rates()
        result = convert_to_uah(amount, currency, rates)
    except DecimalException:
        print("Error: enter a valid amount")
        return
    except (ValueError, RuntimeError) as error:
        print("Error:", error)
        return
    print(f"NBU rate for {currency} on {dates[currency]}: {rates[currency]} UAH")
    print(f"{amount} {currency} = {result} UAH")


if __name__ == "__main__":
    main()
