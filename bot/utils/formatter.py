class Formatter:
    @staticmethod
    def format_price(price: float) -> str:
        if price < 1:
            return f"{price:.8f}"
        elif price < 10:
            return f"{price:.4f}"
        else:
            return f"{price:.2f}"

    @staticmethod
    def format_large_number(num: float) -> str:
        if num >= 1_000_000_000:
            return f"{num / 1_000_000_000:.2f}B"
        elif num >= 1_000_000:
            return f"{num / 1_000_000:.2f}M"
        elif num >= 1_000:
            return f"{num / 1_000:.2f}K"
        else:
            return str(num)
