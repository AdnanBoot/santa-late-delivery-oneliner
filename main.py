import os

LINE = "The reindeer unionized, Rudolph's nose burned out, and my sleigh GPS kept rerouting me to the North Pole \u2014 ho ho hold on, I'm coming!"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
