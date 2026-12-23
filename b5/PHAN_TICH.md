# Phân tích lỗi `boarding_order`

## Chạy tay mã hiện tại

Ban đầu:

- `app`: `[("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]`
- `counter`: `[("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]`
- `result`: `[]`

Mỗi vòng `while`:

| Vòng | Cặp được so sánh | Nhánh được chọn | `app` còn lại | `counter` còn lại | `result` |
|---|---|---|---|---|---|
| 1 | `("07:05", "V512") <= ("07:05", "V108")` → sai | Lấy `V108` | `[("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `["V108"]` |
| 2 | `("07:05", "V512") <= ("07:40", "V220")` → đúng | Lấy `V512` | `[("07:20", "V430"), ("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `["V108", "V512"]` |
| 3 | `("07:20", "V430") <= ("07:40", "V220")` → đúng | Lấy `V430` | `[("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `["V108", "V512", "V430"]` |
| 4 | `("08:00", "V601") <= ("07:40", "V220")` → sai | Lấy `V220` | `[("08:00", "V601")]` | `[("09:10", "V305")]` | `["V108", "V512", "V430", "V220"]` |
| 5 | `("08:00", "V601") <= ("09:10", "V305")` → đúng | Lấy `V601` | `[]` | `[("09:10", "V305")]` | `["V108", "V512", "V430", "V220", "V601"]` |

Sau vòng 5, `while` kết thúc vì `app` đã hết. Vòng `for time, code in app` thứ nhất không chạy vì `app` rỗng. Vòng `for time, code in app` thứ hai cũng không chạy vì vẫn lặp nhầm trên `app`. `counter` còn `("09:10", "V305")`, nên vé này bị bỏ lại.

## Nguyên nhân

- Khi giờ đặt bằng nhau, `app[0] <= counter[0]` so sánh **cả tuple** theo thứ tự từ trái sang phải. Sau phần tử giờ `"07:05"` bằng nhau, Python so mã vé `"V512" <= "V108"`; điều kiện sai nên lấy vé quầy `V108` trước. Cần so riêng giờ: `app[i][0] <= counter[j][0]`. Dấu `<=` bảo đảm ứng dụng được ưu tiên khi giờ bằng nhau.
- Dòng bỏ sót khách là vòng cuối `for time, code in app` bị lặp lại thay vì duyệt `counter`. Khi `counter` hết trước `app`, vòng đầu nối phần còn lại của ứng dụng và vòng thứ hai nối lại lần nữa, vì vậy lỗi khi đó là lặp trùng ứng viên của ứng dụng, không phải bỏ vé quầy. Trường hợp ấy không bộc lộ lỗi thiếu phần tử `counter`, vì quầy không còn vé nào sót lại.
- `app.pop(0)` và `counter.pop(0)` vừa làm thay đổi list đầu vào, vừa dịch chuyển các phần tử sau vị trí 0. Vì thế sau khi `app` bị rút hết, độ dài in ra là 0; `counter` còn đúng một vé chưa lấy là `V305`, nên độ dài in ra là 1.
- Với list dài `n`, một lần `pop(0)` cần dịch chuyển tối đa `n-1` phần tử, tức `O(n)` bước. Lặp thao tác này để trộn có thể cần `O((m+n)^2)` thời gian trong trường hợp xấu. Dùng chỉ số tránh dịch chuyển phần tử.

## Các bước trộn B1–B5

1. **B1 – Khởi tạo:** tạo `result` và hai chỉ số `i`, `j` bằng 0.
2. **B2 – So sánh:** khi cả hai nguồn còn vé, so giờ đặt ở hai vị trí đầu chưa xử lý. Mã cũ so cả tuple, không đúng tiêu chí khi trùng giờ.
3. **B3 – Chọn và tiến chỉ số:** thêm mã vé nhỏ hơn vào `result`, tăng chỉ số nguồn đó. Mã cũ dùng `pop(0)`, làm thay đổi đầu vào và dịch chuyển các phần tử.
4. **B4 – Nối phần còn lại:** nối lần lượt các vé còn lại của **cả hai** nguồn. Mã cũ lặp `app` hai lần, không nối `counter`.
5. **B5 – Trả kết quả:** trả `result`; bước này trong mã cũ là đúng.

## Kết quả và độ phức tạp sau sửa

Kịch bản chính thực hiện **5 phép so sánh giờ đặt** trong vòng trộn. Với `m` vé ứng dụng và `n` vé quầy, hàm chạy trong `O(m+n)` thời gian và dùng `O(m+n)` bộ nhớ cho list kết quả. Hai list đầu vào không bị thay đổi.

Nếu quy định đổi thành khách quầy lên trước khi cùng giờ, chỉ cần đổi một ký tự trong phép so sánh: thay `<=` bằng `<`. Khi giờ bằng nhau, điều kiện sẽ sai và nhánh quầy được chọn trước.

## Bốn bộ dữ liệu kiểm thử

Các kết quả thực tế bên dưới được chạy trực tiếp với hàm đã sửa.

| Trường hợp | `app` | `counter` | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|
| Một nguồn rỗng | `[]` | `[("06:00", "V2")]` | `["V2"]` | `["V2"]` |
| Cùng giờ ở đầu hai list | `[("07:05", "V512")]` | `[("07:05", "V108")]` | `["V512", "V108"]` | `["V512", "V108"]` |
| Quầy còn nhiều vé khi ứng dụng hết | `[("05:00", "V1")]` | `[("06:00", "V2"), ("07:00", "V3")]` | `["V1", "V2", "V3"]` | `["V1", "V2", "V3"]` |
| Ứng dụng còn vé khi quầy hết | `[("05:00", "A1"), ("07:00", "A2")]` | `[("06:00", "Q1")]` | `["A1", "Q1", "A2"]` | `["A1", "Q1", "A2"]` |
