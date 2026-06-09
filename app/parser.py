import re

def parse_receipt(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    
    merchant = lines[0] if lines else "Unknown"

    amount = None
    amount_pattern = re.compile(r'(?:total|amount|sum|due)[^\d]*(\d+[\.,]\d{2})', re.IGNORECASE)
    for line in lines:
        match = amount_pattern.search(line)
        if match:
            amount = float(match.group(1).replace(',', '.'))
            break
    if not amount:
        fallback = re.compile(r'\d+[\.,]\d{2}')
        matches = fallback.findall(text)
        if matches:
            amount = float(matches[-1].replace(',', '.'))

    date = None
    date_pattern = re.compile(r'\b(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})\b')
    for line in lines:
        match = date_pattern.search(line)
        if match:
            date = match.group(1)
            break

    category = categorise(merchant)

    return {
        "merchant": merchant,
        "amount": amount,
        "date": date,
        "category": category
    }

def categorise(merchant: str) -> str:
    merchant_lower = merchant.lower()
    if any(word in merchant_lower for word in ["cafe", "coffee", "restaurant", "pizza", "burger", "eat", "food", "kfc", "mcd"]):
        return "Food & Drink"
    if any(word in merchant_lower for word in ["uber", "lyft", "bus", "train", "rail", "tfl", "taxi"]):
        return "Transport"
    if any(word in merchant_lower for word in ["amazon", "asos", "ebay", "shop", "store", "market"]):
        return "Shopping"
    if any(word in merchant_lower for word in ["netflix", "spotify", "gym", "cinema"]):
        return "Subscriptions"
    return "General"