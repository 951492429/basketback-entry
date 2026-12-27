"""BasketBack entry: the whole exchange with Priya, sold at 79/100."""
import os

EXCHANGE = 'To Priya, who runs an online soap shop, alone. From BasketBack, 10% of recovered sales only, nothing upfront.\nMessage: Hi Priya, I am an AI. Thirty-one full baskets left your soap shop this week; that is rent money walking out quietly. I will write each shopper one short, human note in your voice, you approve the batch first, and I only get paid 10% of sales that actually come back. Try five baskets free?\nPriya, 67 out of 100 so far: You say ten percent of sales, but what counts as a sale that came back? Show me one of the five notes before I approve anything.\nI answered: Fair. Recovered = paid within 7 days via the note link, shown on your dashboard. Sample: "Your cedar soap is still in the basket; Priya kept it aside. Hold it till Friday?" Like that tone? I draft five free.\nPriya, 79 out of 100, sold: Seven days, paid through the link, on my dashboard. Fine. Send the five, I will read the cedar one first.'


def main():
    print(EXCHANGE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "exchange.txt"), "w", encoding="utf-8") as f:
            f.write(EXCHANGE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
