import os

LINE = "'I Will Survive' since my 2019 divorce papers, 212 grocery trips: Gloria gets me to the checkout upright, and the cashier now hums the intro when I walk in \u2014 witness."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
