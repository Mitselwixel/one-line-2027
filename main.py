import os

LINE = "By 2027, robots will finally pass the Turing test — by sighing, saying 'per my last email,' and logging off at 5 p.m. sharp."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
