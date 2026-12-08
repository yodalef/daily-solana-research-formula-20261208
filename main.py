# The Daily Solana Research Formula
# A practical daily Solana research and alert automation formula.
# Concrete steps, named data and tools, daily loop, alert design, robustness, in that order.
# Every alert carries its evidence, and every source has a fallback.
import os

TEXT = "Each morning at 09:00: list new Solana tokens from Birdeye and DEX Screener, keep only liquidity over $50k and age under 24h; check holder spread on Solscan and drop any token where the top 10 holders own over 30%; watch the survivors on Jupiter for volume. Alerts: Telegram message when price rises 20% in one hour or volume triples in 30 minutes, with token, price, and liquidity attached. Log every alert and its outcome daily; if Birdeye is down, fall back to DEX Screener alone and note the gap."
LIMIT = 600

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
