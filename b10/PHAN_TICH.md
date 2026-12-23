# Phân tích bảng thi đua tài xế

## 1. Input / Output

Một tài xế là tuple `(mã, tên gọi, số chuyến, điểm hài lòng)`, lần lượt có kiểu `str`, `str`, `int`, `int` hoặc `float`. Các hàm chỉ đọc dữ liệu đầu vào, không sắp xếp trực tiếp trên list của người gọi.

### `valid_drivers(drivers)`

- **Input:** list (hoặc iterable) các tuple tài xế.
- **Output:** `(valid, skipped)`, gồm hai list giữ thứ tự ban đầu.
- Điểm được kiểm tra trước: điểm ngoài `[0, 5]` tạo thông báo `Bỏ qua <mã>: điểm <điểm>`. Nếu điểm hợp lệ nhưng số chuyến âm, tạo `Bỏ qua <mã>: số chuyến <số chuyến>`.
- Bản ghi bị loại không xuất hiện trong `valid`; thông báo được giữ trong `skipped` theo thứ tự dữ liệu gốc.

### `rank_drivers(drivers, rule)`

- **Input:** list tài xế và chuỗi quy tắc.
- **Output:** list mã `str` theo quy tắc; nếu quy tắc sai, trả chuỗi `Quy tắc không hợp lệ: <quy tắc đã chuẩn hóa>`.
- `normalize` bỏ khoảng trắng hai đầu và đổi chữ thường, nên `" THI ĐUA "` và `" danh bạ "` đều được nhận.
- Hàm xếp các tài xế được truyền vào. `board` gọi `valid_drivers` trước khi xếp để loại bản ghi lỗi.

### `board(drivers, rule, k)`

- **Input:** list tài xế, chuỗi quy tắc, số dòng hạng `k` (số nguyên).
- **Output:** list chuỗi. Với quy tắc đúng, lấy tối đa `max(0, k)` tài xế đầu tiên, đánh số từ 1 theo dạng `1. TX098 Hưng 4.9 điểm, 61 chuyến`, rồi nối mọi thông báo bỏ qua theo thứ tự gốc. `k <= 0` không có dòng xếp hạng; nếu `k` lớn hơn số tài xế hợp lệ thì lấy hết.
- Quy tắc sai trả list chỉ có một dòng thông báo lỗi; không đưa thông báo bản ghi lỗi vào trường hợp này.

## 2. Thiết kế khóa

### Thi đua: một lượt

Khóa là `(-điểm, -số_chuyến, mã)` và dùng `sorted` mặc định tăng dần. Với điểm và số chuyến, đổi dấu biến giá trị lớn thành nhỏ nên tạo thứ tự giảm dần. Mã là chuỗi, không thể dùng phép đổi dấu số; để nguyên mã trong khóa nên mã tăng dần khi hai tiêu chí trước bằng nhau.

Với sáu tài xế hợp lệ của kịch bản, khóa theo thứ tự cho kết quả:

1. TX098 Hưng: `(-4.9, -61, "TX098")`
2. TX117 Khang: `(-4.9, -61, "TX117")`
3. TX150 Minh: `(-4.8, -52, "TX150")`
4. TX204 Minh: `(-4.8, -52, "TX204")`
5. TX309 Long: `(-4.8, -48, "TX309")`
6. TX221 Tâm: `(-4.6, -40, "TX221")`

### Danh bạ: hai lượt ổn định

Muốn khóa phụ mã tăng dần và khóa chính tên giảm dần, sắp **mã tăng dần trước**, sau đó sắp **tên giảm dần**. `sorted` ổn định nên trong nhóm cùng tên, lượt sau giữ nguyên thứ tự mã đã tạo ở lượt đầu.

Chạy tay trên sáu tài xế hợp lệ:

1. Lượt mã tăng dần: `TX098 Hưng, TX117 Khang, TX150 Minh, TX204 Minh, TX221 Tâm, TX309 Long`.
2. Lượt tên giảm dần (ổn định): `TX221 Tâm, TX150 Minh, TX204 Minh, TX309 Long, TX117 Khang, TX098 Hưng`.

Nếu dùng `reverse=True` với khóa `(tên, mã)`, cả hai thành phần đều giảm dần. Với hai tên Minh, kết quả sai là `TX204` rồi `TX150`; mã bị đảo ngược theo tên. Hai lượt trên giữ mã tăng dần trong nhóm tên trùng.

## 3. Giải thuật `board`

1. **B1:** Chuẩn hóa quy tắc bằng `normalize`.
2. **B2:** Nếu không thuộc `RULES`, trả list chứa thông báo quy tắc không hợp lệ.
3. **B3:** Gọi `valid_drivers`; nhận list hợp lệ và thông báo các bản ghi bị loại.
4. **B4:** Gọi `rank_drivers` để lấy thứ tự mã theo quy tắc.
5. **B5:** Dùng mã tra lại tuple tài xế, lấy tối đa `max(0, k)` tài xế đầu và định dạng thành dòng có số thứ tự.
6. **B6:** Nối các thông báo bỏ qua vào cuối, trả list kết quả.

Lưu đồ:

```text
 Bắt đầu
    |
 Chuẩn hóa rule
    |
 Rule hợp lệ? ---- không ----> Trả [thông báo lỗi] ---> Kết thúc
    |
   có
    |
 Lọc điểm rồi số chuyến
    |
 Xếp tài xế theo rule
    |
 Lấy max(0, k) dòng, đánh số
    |
 Nối thông báo bỏ qua
    |
 Trả kết quả
    |
  Kết thúc
```

## 4. Bộ dữ liệu thử và kết quả

Các kết quả mong đợi dưới đây được tính theo quy tắc trước khi chạy. Kết quả chạy thật được xác nhận bằng sáu test và lệnh chạy kịch bản.

| # | Đầu vào / trường hợp | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| 1 | Sáu tài xế mẫu, `rank_drivers(..., "thi đua")` | `TX098, TX117, TX150, TX204, TX309, TX221` | Khớp; test `test_thi_dua_ba_tieu_chi` qua |
| 2 | Sáu tài xế mẫu, `rank_drivers(..., "danh bạ")` | `TX221, TX150, TX204, TX309, TX117, TX098` | Khớp; test `test_danh_ba_ten_giam_cung_ten_ma_tang` qua |
| 3 | Hai người bằng điểm 4.9 và 61 chuyến; `board(..., " THI ĐUA ", 2)` | `1. TX098 Hưng 4.9 điểm, 61 chuyến`; `2. TX117 Khang 4.9 điểm, 61 chuyến` | Khớp; test `test_dong_hien_thi_va_quy_tac_sai` qua |
| 4 | Thêm TX999 điểm 5.5 và TX888 có -2 chuyến; gọi `valid_drivers` | Còn 6 tài xế; thông báo lần lượt `Bỏ qua TX999: điểm 5.5`, `Bỏ qua TX888: số chuyến -2` | Khớp; test `test_ban_ghi_loi_va_k_bien` qua |
| 5 | Cùng dữ liệu lỗi ở #4, `board(..., "thi đua", 0)` | Không có dòng hạng; chỉ có hai thông báo bỏ qua theo thứ tự đầu vào | Khớp; test `test_ban_ghi_loi_va_k_bien` qua |
| 6 | Cùng dữ liệu lỗi ở #4, `board(..., "thi đua", 99)` | 6 dòng tài xế hợp lệ rồi 2 thông báo bỏ qua; tổng 8 dòng | Khớp; độ dài kết quả chạy thật là 8 |
| 7 | Quy tắc `"doanh thu"` | `board` trả `["Quy tắc không hợp lệ: doanh thu"]` | Khớp; test `test_dong_hien_thi_va_quy_tac_sai` qua |
| 8 | 5.000 tài xế tên ngẫu nhiên cố định, xếp danh bạ; giữ lại list đầu vào | Thứ tự tên giảm dần, mã tăng dần khi trùng tên; list gốc không đổi; dưới 1 giây | Khớp thứ tự tham chiếu và thời hạn; test `test_5000_tai_xe` qua. Test giữ nguyên input cũng qua |
| 9 | Kịch bản `__main__` với TX999 điểm 5.5 | Bốn hạng thi đua, dòng bỏ qua TX999, danh bạ đúng, thông báo rule sai, cuối cùng `1 7` | In đúng toàn bộ đầu ra yêu cầu |

## 5. Độ phức tạp

Gọi `n` là số tài xế đầu vào, `m` là số tài xế hợp lệ, `r = n - m` là số bị loại, và `q = min(max(k, 0), m)`.

- `rank_drivers`, **thi đua**: một `sorted` với khóa tuple, thời gian `O(n log n)`, bộ nhớ phụ `O(n)` do danh sách sắp xếp và kết quả mã.
- `rank_drivers`, **danh bạ**: hai `sorted` ổn định, mỗi lượt `O(n log n)`, tổng `O(n log n)`; bộ nhớ phụ `O(n)` (các list trung gian có cùng cỡ).
- `board`: kiểm tra hợp lệ `O(n)`, xếp `m` tài xế `O(m log m)`, lập ánh xạ và tạo dòng kết quả `O(m + q + r)`. Tổng `O(n + m log m)`, tương đương `O(n log n)` ở trường hợp xấu nhất. Bộ nhớ phụ `O(n)` cho list lọc/sắp xếp và ánh xạ, cộng `O(q + r)` cho list kết quả.
