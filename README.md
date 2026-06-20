import json
import os
from datetime import datetime, date

FILE_NAME = "dday.json"

def load_data():
    """[1단계] 기존 파일에서 데이터 로드"""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_data(data):
    """[5단계] 데이터를 날짜순 정렬 후 파일 저장"""
    # 날짜 기준 오름차순 정렬
    data.sort(key=lambda x: x['date'])
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def get_dday_status(target_date_str):
    """[4단계] 날짜 차이 연산 및 상태 분류"""
    target_date = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    today = date.today()
    delta = (target_date - today).days

    if delta > 0:
        return f"D-{delta}"
    elif delta == 0:
        return "D-Day"
    else:
        return f"종료 (D+{abs(delta)})"

def add_dday(dday_list):
    """[2단계 & 3단계] 데이터 입력 및 유효성 검증"""
    title = input("일정 이름을 입력하세요: ").strip()
    if not title:
        print("일정 이름은 필수입니다.")
        return

    user_date = input("목표 날짜를 입력하세요 (YYYY-MM-DD): ")
    try:
        # 형식 검사
        datetime.strptime(user_date, "%Y-%m-%d")
        dday_list.append({'title': title, 'date': user_date})
        save_data(dday_list)
        print("일정이 추가되었습니다.")
    except ValueError:
        print("잘못된 날짜 형식입니다. YYYY-MM-DD 형식으로 입력해주세요.")

def show_list(dday_list):
    """[6단계] 콘솔 출력"""
    print("\n--- 현재 디데이 목록 ---")
    if not dday_list:
        print("등록된 일정이 없습니다.")
    for item in dday_list:
        status = get_dday_status(item['date'])
        print(f"[{status}] {item['title']} ({item['date']})")
    print("------------------------\n")

def main():
    dday_list = load_data()
    while True:
        choice = input("1. 일정 추가  2. 목록 보기  3. 종료: ")
        if choice == '1':
            add_dday(dday_list)
        elif choice == '2':
            show_list(dday_list)
        elif choice == '3':
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 선택입니다.")

if __name__ == "__main__":
    main()
