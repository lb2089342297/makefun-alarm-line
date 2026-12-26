import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("You win again, but tomorrow I am setting you five minutes earlier just to watch you panic first.\n")


if __name__ == "__main__":
    main()
