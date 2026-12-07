def select_clicks(raw_clicks, min_clicks=10):
    trimmed = map(lambda s: s.strip(), raw_clicks)
    non_empty = filter(None, trimmed)
    numbers = list(map(int, non_empty))
    qualified = list(filter(lambda x: x >= min_clicks, numbers))
    return (numbers, qualified)


def print_qualified_summary(qualified, prefix=""):
    count = len(qualified)
    total = sum(qualified)
    print(f"{prefix}合格結果：{qualified}")
    print(f"{prefix}合格筆數：{count}")
    print(f"{prefix}合格合計：{total}")
    if count == 0:
        print("無符合門檻的素材")


def main():
    student_id = input("D1490434").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    raw_clicks = [
        str(10 + a),
        "0",
        "",
        " " + str(5 + b) + " ",
        "   ",
        str(15 + c),
        str(5 + b),
    ]
    min_clicks = 5 + b

    numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)

    print(f"學號：{student_id}")
    print(f"點擊門檻：{min_clicks}")
    print(f"清理結果：{numbers}")
    print_qualified_summary(qualified)

    for rank, clicks in enumerate(sorted(qualified, reverse=True), start=1):
        print(f"第{rank}名：{clicks}次")

    _, qualified_100 = select_clicks(raw_clicks, min_clicks=100)
    print_qualified_summary(qualified_100, prefix="門檻100")


if __name__ == "__main__":
    main()