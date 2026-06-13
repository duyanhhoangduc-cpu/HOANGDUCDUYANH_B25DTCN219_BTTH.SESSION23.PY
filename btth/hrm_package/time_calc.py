from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ FLEX-TIME ---")
    late_limit = datetime.strptime(
        "10:00",
        "%H:%M"
    )
    for employee in attendance_book:
        clock_in, clock_out = employee["times"]
        if clock_out is None:
            print(
                f'{employee["id"]} - Chưa hoàn thành ca làm việc.'
            )
            continue
        start_time = datetime.strptime(
            clock_in,
            "%H:%M"
        )
        end_time = datetime.strptime(
            clock_out,
            "%H:%M"
        )
        if start_time > late_limit:
            print(
                f'{employee["id"]} - Vi phạm: Đến muộn quá 90 phút.'
            )
            continue
        working_hours = (
            end_time - start_time
        ).total_seconds() / 3600

        if working_hours < 9:
            print(
                f'{employee["id"]} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.'
            )
        else:
            print(
                f'{employee["id"]} - Hợp lệ: Hoàn thành ca làm việc.'
            )