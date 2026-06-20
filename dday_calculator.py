"""
D-Day 계산기 (콘솔 프로그램)
-------------------------------------------------
일정 이름과 목표 날짜를 입력받아 D-Day를 계산하고,
JSON 파일에 저장/불러오기를 지원하는 콘솔 프로그램입니다.

[처리 흐름]
1단계: 파일 로드      - load_data()
2단계: 데이터 입력    - input_title(), input_date()
3단계: 유효성 검증    - input_date() 내 try-except
4단계: 디데이 연산    - calculate_status()
5단계: 저장 및 정렬   - sort_dday_list(), save_data()
6단계: 콘솔 출력      - print_dday_list()
"""

import json
import os
from datetime import date, datetime

DATA_FILE = "dday.json"

# ② 여러 일정을 담을 전역 리스트 (각 요소는 {'title': ..., 'date': ...} 딕셔너리)
dday_list = []


# ===================================================
# 1단계: 파일 로드 / 저장
# ===================================================
def load_data():
    """프로그램 시작 시 저장된 디데이 목록을 불러온다."""
    global dday_list
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                dday_list = json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            print(f"⚠ 파일을 불러오는 중 오류가 발생했습니다: {e}")
            dday_list = []
    else:
        dday_list = []


def save_data():
    """현재 디데이 목록을 JSON 파일에 저장한다."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(dday_list, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"⚠ 파일을 저장하는 중 오류가 발생했습니다: {e}")


# ===================================================
# 2~3단계: 데이터 입력 및 유효성 검증
# ===================================================
def input_title():
    """일정 이름을 입력받는다. 빈 값은 허용하지 않는다."""
    while True:
        title = input("일정 이름을 입력하세요: ").strip()
        if title:
            return title
        print("⚠ 일정 이름은 비워둘 수 없습니다. 다시 입력해주세요.")


def input_date():
    """YYYY-MM-DD 형식의 날짜를 입력받고, 형식이 틀리면 다시 입력받는다."""
    while True:
        date_str = input("목표 날짜를 입력하세요 (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")  # 형식 검증
            return date_str
        except ValueError:
            print("⚠ 날짜 형식이 올바르지 않습니다. 예: 2026-12-31")


# ===================================================
# 4단계: 핵심 디데이 계산 알고리즘
# ===================================================
def calculate_status(date_str):
    """목표 날짜 문자열을 받아 (남은 일수, 상태 문자열)을 반환한다."""
    today = date.today()
    target = datetime.strptime(date_str, "%Y-%m-%d").date()
    remaining = (target - today).days  # 날짜 차이 연산

    if remaining > 0:
        status = f"D-{remaining}"
    elif remaining == 0:
        status = "D-Day"
    else:
        status = f"종료 (D+{abs(remaining)})"

    return remaining, status


# ===================================================
# 일정 추가 (입력 → 리스트 추가 → 정렬 → 저장)
# ===================================================
def add_dday():
    title = input_title()
    date_str = input_date()

    dday_list.append({"title": title, "date": date_str})
    sort_dday_list()
    save_data()
    print(f"✅ '{title}' 일정이 추가되었습니다.\n")


# ===================================================
# 일정 삭제
# ===================================================
def delete_dday():
    if not dday_list:
        print("삭제할 일정이 없습니다.\n")
        return

    print_dday_list()
    try:
        idx = int(input("삭제할 일정 번호를 입력하세요: ")) - 1
        if 0 <= idx < len(dday_list):
            removed = dday_list.pop(idx)
            save_data()
            print(f"🗑 '{removed['title']}' 일정이 삭제되었습니다.\n")
        else:
            print("⚠ 올바른 번호를 입력해주세요.\n")
    except ValueError:
        print("⚠ 숫자를 입력해주세요.\n")


# ===================================================
# 5단계: 정렬
# ===================================================
def sort_dday_list():
    """날짜가 가까운 순서대로 리스트를 자동 정렬한다."""
    dday_list.sort(key=lambda x: x["date"])


# ===================================================
# 6단계: 콘솔 출력
# ===================================================
def print_dday_list():
    if not dday_list:
        print("등록된 일정이 없습니다.\n")
        return

    sort_dday_list()
    print("\n" + "=" * 44)
    print(f"{'번호':<4}{'일정':<20}{'날짜':<12}{'상태'}")
    print("-" * 44)
    for i, item in enumerate(dday_list, start=1):
        _, status = calculate_status(item["date"])
        print(f"{i:<4}{item['title']:<20}{item['date']:<12}{status}")
    print("=" * 44 + "\n")


# ===================================================
# 메인 메뉴
# ===================================================
def print_menu():
    print("┌─────────────────────────┐")
    print("│      D-DAY 계산기        │")
    print("├─────────────────────────┤")
    print("│ 1. 일정 추가              │")
    print("│ 2. 일정 목록 보기          │")
    print("│ 3. 일정 삭제              │")
    print("│ 4. 종료                  │")
    print("└─────────────────────────┘")


def main():
    load_data()
    sort_dday_list()
    print("📅 D-Day 계산기를 시작합니다.")
    print_dday_list()

    while True:
        print_menu()
        choice = input("원하는 메뉴 번호를 입력하세요: ").strip()

        if choice == "1":
            add_dday()
        elif choice == "2":
            print_dday_list()
        elif choice == "3":
            delete_dday()
        elif choice == "4":
            print("프로그램을 종료합니다. 👋")
            break
        else:
            print("⚠ 1~4 사이의 숫자를 입력해주세요.\n")


if __name__ == "__main__":
    main()
