def collect_codes(raw_codes, saved=None):
    result = list(saved) if saved is not None else []
    for item in raw_codes:
        cleaned = item.strip().upper()
        if cleaned and cleaned not in result:
            result.append(cleaned)
    return result


def main():
    student_id = input("D1490434").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    saved = ["BASE"]
    raw_a = [
        " welcome" + tail + " ",
        "vip" + tail,
        "",
        "WELCOME" + tail,
        "   ",
    ]
    raw_b = [
        " new" + tail + " ",
        " welcome" + tail + " ",
    ]

    activity_a = collect_codes(raw_a, saved=saved)
    activity_b = collect_codes(raw_b)

    print(f"學號：{student_id}")
    print(f"活動A：{activity_a}")
    print(f"活動B：{activity_b}")
    print(f"原始saved：{saved}")
    print(f"原始raw_a：{raw_a}")
    print(f"空資料：{collect_codes([])}")


if __name__ == "__main__":
    main()