from datetime import datetime

FILE_NAME = "log.txt"


def add_log():
    text = input("今天做了什么：")

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"\n===== {date} =====\n")
        f.write(f"[{time}] {text}\n")

    print("✅ 已保存！")


def view_logs():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            print("\n📒 --- 日志记录 ---")
            content = f.read()
            if content.strip() == "":
                print("（暂无记录）")
            else:
                print(content)
    except FileNotFoundError:
        print("（还没有任何记录）")


def count_logs():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"📊 总记录数：{len(lines)} 条")
    except FileNotFoundError:
        print("📊 总记录数：0 条")


def search_log():
    keyword = input("输入关键词：")

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            print("\n🔍 --- 搜索结果 ---")
            found = False

            for line in f:
                if keyword in line:
                    print(line.strip())
                    found = True

            if not found:
                print("没有找到相关记录")
    except FileNotFoundError:
        print("还没有任何记录")


def delete_logs():
    confirm = input("确定清空所有记录吗？(y/n): ")

    if confirm.lower() == "y":
        open("log.txt", "w").close()
        print("🗑️ 已清空所有记录")
    else:
        print("已取消")


def show_menu():
    print("\n" + "="*30)
    print("🌧️  Riley Daily Log")
    print("="*30)
    print("1. 添加记录")
    print("2. 查看记录")
    print("3. 统计记录数量")
    print("4. 搜索记录")
    print("5. 退出")
    print("6. 清空记录")
    print("="*30)




def main():
    while True:
        show_menu()
        choice = input("请选择：")

        if choice == "1":
            add_log()
        elif choice == "2":
            view_logs()
        elif choice == "3":
            count_logs()
        elif choice == "4":
            search_log()
        elif choice == "5":
            print("👋 再见 Riley！")
        elif choice == "6":
            delete_logs()
            break
        else:
            print("❌ 无效选择，请重新输入")


if __name__ == "__main__":
    main()