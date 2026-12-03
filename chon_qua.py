"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0.

    Ý tưởng: Đệ quy trực tiếp theo công thức Pascal — xét ô cuối cùng,
    chọn ô đó (chọn k - 1 ô trong n - 1 ô còn lại) hoặc không chọn (chọn k ô trong n - 1 ô).
    Độ phức tạp: Thời gian O(2^n), bộ nhớ phụ O(n) (call stack).
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


@lru_cache(maxsize=None)
def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Đệ quy có nhớ (memoization) bằng lru_cache — vẫn áp dụng công thức Pascal
    nhưng lưu lại kết quả từng cặp (n, k) đã tính để tránh tính lặp lại bài toán con.
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n * k) (bảng nhớ + call stack O(n)).
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v2(n - 1, k - 1) + choose_count_v2(n - 1, k)


def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn (choose_count_v2).

    Ý tưởng: Kiểm tra dữ liệu hợp lệ (n <= 0 hoặc k <= 0), kiểm tra đủ ô (k > n),
    sau đó gọi choose_count_v2(n, k) để tính nhanh và chính xác cho cả bản đồ lớn.
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n * k).
    """
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
