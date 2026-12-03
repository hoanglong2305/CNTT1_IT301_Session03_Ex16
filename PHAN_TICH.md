# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| choose_count_v1(n, k) | n: int, k: int | int — số cách chọn k trong n hộp (số nguyên lớn). | k == 0 hoặc k == n (n >= 0) → 1; n < 0, k < 0, k > n → 0. Bản đồ lớn (40, 20), (300, 150) quá chậm (> 2s). |
| choose_count_v2(n, k) | n: int, k: int | int — cùng kết quả nguyên lớn với v1, không dùng số thực. | k == 0 hoặc k == n (n >= 0) → 1; n < 0, k < 0, k > n → 0. (300, 150) cho số 89 chữ số trong ~0.012s, không RecursionError. |
| prize_message(n, k) | n: int, k: int | str — "Có {ways} cách chọn {k} ô trong {n} ô." (0 < k <= n). | n <= 0 hoặc k <= 0 → "Dữ liệu trò chơi không hợp lệ."; k > n → "Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô.". |

## 2. Giải pháp 1: Đệ quy trực tiếp (công thức Pascal)

**Ý tưởng:** Xét hộp cuối cùng: hoặc chọn nó (chọn k - 1 hộp trong n - 1 hộp còn lại), hoặc không chọn nó (chọn k hộp trong n - 1 hộp còn lại). Cộng hai nhánh theo $C(n, k) = C(n - 1, k - 1) + C(n - 1, k)$ cho đến trường hợp biên.

**Minh họa (n = 5, k = 2):**
$C(5, 2) = C(4, 1) + C(4, 2) = (1 + 3) + (3 + 3) = 4 + 6 = 10$.

**Mã giả:**
text
choose_count_v1(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


**Ba câu hỏi kiểm tra & độ sâu call stack:**
1. *Base case đúng?* Đúng: ngoài khoảng trả 0; chọn 0 hoặc chọn hết n ô trả 1.
2. *Tiến về base case và dừng?* Có: mỗi bước n giảm 1, k giảm 1 hoặc giữ nguyên nên luôn chạm k == 0 hoặc k == n.
3. *Bước quy nạp đúng?* Có: hai tập cách chọn (có/không chứa hộp thứ n) rời nhau và phủ hết nghiệm, nên tổng bằng $C(n, k)$.
- **Độ sâu call stack lớn nhất:** $n$ (ví dụ 5 với n = 5, 300 với n = 300).

## 3. Giải pháp 2: Đệ quy có nhớ (@lru_cache)

**Ý tưởng:** Giữ nguyên công thức Pascal như Giải pháp 1 nhưng dùng @lru_cache(maxsize=None) lưu kết quả mỗi cặp (n, k) đã tính. Khi gặp lại cặp đã có trong cache, trả về ngay trong $O(1)$ thay vì đệ quy lại.

**Minh họa (n = 5, k = 2):**
Nhánh trái C(4, 1) = 4 tính và lưu (3, 1) = 3, (2, 1) = 2. Sang nhánh phải C(4, 2) = C(3, 1) + C(3, 2), cả C(3, 1) và C(2, 1) đều lấy trực tiếp từ cache → C(4, 2) = 3 + (2 + 1) = 6 → C(5, 2) = 10.

**Mã giả:**
text
@lru_cache(maxsize=None)
choose_count_v2(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về choose_count_v2(n - 1, k - 1) + choose_count_v2(n - 1, k)


**Ba câu hỏi kiểm tra & độ sâu call stack:**
1. *Base case đúng?* Giống GP1, thêm trả ngay nếu (n, k) đã có trong cache.
2. *Tiến về base case và dừng?* Có: n giảm nghiêm ngặt mỗi bước nên không có chu trình và luôn dừng.
3. *Bước quy nạp đúng?* Có: hàm thuần túy nên tái sử dụng kết quả lưu trong cache không đổi giá trị toán học.
- **Độ sâu call stack lớn nhất:** $n$ (300 với n = 300, k = 150, nhỏ hơn giới hạn mặc định 1000 của Python nên không RecursionError).

## 4. Đo thời gian và số lời gọi

Đo bằng timeit (GP2 gọi cache_clear() trước mỗi lần đo để đo lạnh; đếm gọi GP1 bằng biến đếm, GP2 bằng cache_info()):

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 (misses + hits) |
|---|---|---|---|---|
| n = 16, k = 8 | 0.002790 | 0.000022 | 25,739 | 129 (80 + 49) |
| n = 18, k = 9 | 0.011304 | 0.000032 | 97,239 | 163 (99 + 64) |
| n = 20, k = 10 | 0.038947 | 0.000034 | 369,511 | 201 (120 + 81) |
| n = 22, k = 11 | 0.154840 | 0.000041 | 1,410,863 | 243 (143 + 100) |

*(Kiểm chứng bản đồ lớn với GP2: (40, 20) mất 0.000172s — 801 lời gọi; (300, 150) mất 0.011613s — 45,001 lời gọi).*

**Phiên bản Python và máy đo:** Python 3.14.5 (64-bit), Windows 11, CPU AMD Ryzen 5 8640HS, RAM 7 GB.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(2^n)$ | $O(n \cdot k)$ |
| Bộ nhớ phụ, kể cả call stack (Big-O) | $O(n)$ (call stack) | $O(n \cdot k)$ (cache + call stack $O(n)$) |
| Kết quả đo | 0.1548s (1.41M gọi) ở n = 22; treo ở n = 40 | 0.000041s (243 gọi) ở n = 22; 0.0116s ở n = 300 |
| Dễ đọc, dễ bảo trì | Rất ngắn, dễ hiểu | Rất ngắn, chỉ thêm @lru_cache, dễ bảo trì |
| Phù hợp với bối cảnh | Không đạt (không kịp 2s cho bản đồ lớn) | Đạt hoàn toàn (< 2s ở n = 300, số nguyên chính xác, không dùng math) |

**Giải pháp được chọn và lý do:** Chọn **Giải pháp 2 (choose_count_v2)** cho prize_message vì giảm độ phức tạp từ $O(2^n)$ xuống $O(n \cdot k)$, nhanh hơn GP1 > 3,700 lần ở n = 22, xử lý (300, 150) chỉ trong 0.0116s (< 2s), đảm bảo chính xác số nguyên 89 chữ số, không RecursionError và vẫn giữ mã ngắn gọn.

## 6. Chạy tay (n = 5, k = 2)

**Cây lời gọi GP1 (* là bài toán con bị tính lặp lại):**
```text
C(5,2)=10
├── C(4,1)=4
│   ├── C(3,0)=1
│   └── C(3,1)=3
│       ├── C(2,0)=1
│       └── C(2,1)=2
│           ├── C(1,0)=1
│           └── C(1,1)=1
└── C(4,2)=6
    ├── C(3,1)*=3
    │   ├── C(2,0)*=1
    │   └── C(2,1)*=2
    │       ├── C(1,0)*=1
    │       └── C(1,1)*=1
    └── C(3,2)=3
        ├── C(2,1)*=2
        │   ├── C(1,0)*=1
        │   └── C(1,1)*=1
        └── C(2,2)=1
```

**Cây lời gọi GP2 ([HIT] lấy từ cache, không đệ quy xuống dưới):**
```text
C(5,2)=10
├── C(4,1)=4
│   ├── C(3,0)=1
│   └── C(3,1)=3
│       ├── C(2,0)=1
│       └── C(2,1)=2
│           ├── C(1,0)=1
│           └── C(1,1)=1
└── C(4,2)=6
    ├── C(3,1)=3 [HIT]
    └── C(3,2)=3
        ├── C(2,1)=2 [HIT]
        └── C(2,2)=1
```

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1–8 | Gọi (5,2)→(4,1)→(3,0)=1, (3,1)→(2,0)=1, (2,1)→(1,0)=1, (1,1)=1 ⇒ C(4,1)=4 | Tương tự GP1 (8 MISS), lưu vào cache (3,0),(2,0),(1,0),(1,1),(2,1),(3,1),(4,1) |
| 9 | Gọi (4,2) | Gọi (4,2) (MISS) |
| 10–14 | Tính lặp (3,1)→(2,0),(2,1)→(1,0),(1,1) (5 lời gọi lặp) ⇒ C(3,1)=3 | (3,1) **[HIT]** = 3; gọi (3,2) (MISS) → (2,1) **[HIT]** = 2, (2,2)=1 ⇒ C(5,2)=10 (xong tại bước 13) |
| 15–19 | Gọi (3,2) → tính lặp (2,1)→(1,0),(1,1) (3 lời gọi lặp) và (2,2)=1 ⇒ C(5,2)=10 | *(đã kết thúc)* |

**Bài toán con bị tính lặp lại; tổng số lời gọi:**
- **GP1:** **19 lời gọi** — lặp lại: C(3,1) (2 lần), C(2,0) (2 lần), C(2,1) (3 lần), C(1,0) (3 lần), C(1,1) (3 lần) (tổng 8 lời gọi dư).
- **GP2:** **13 lời gọi** (**11 misses** + **2 hits** tại C(3,1) và C(2,1)), **0** bài toán con bị tính lại.
