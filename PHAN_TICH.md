# PHAN_TICH.md – Trò chơi Mã may mắn

## 1. Phân tích lỗi `reverse_code()`

Mã cũ:

```python
def reverse_code(code):
    if code == "":
        return ""
    return code[0] + reverse_code(code[1:])
```

Chạy tay với `reverse_code("ABC")`:

### Quá trình gọi

1. `reverse_code("ABC")` gọi `reverse_code("BC")`.
2. `reverse_code("BC")` gọi `reverse_code("C")`.
3. `reverse_code("C")` gọi `reverse_code("")`.
4. `reverse_code("")` gặp trường hợp cơ sở và trả về `""`.

### Quá trình trả về

- `reverse_code("C")` trả về `"C" + ""` = `"C"`.
- `reverse_code("BC")` trả về `"B" + "C"` = `"BC"`.
- `reverse_code("ABC")` trả về `"A" + "BC"` = `"ABC"`.

**Nguyên nhân:** Ký tự đầu được ghép vào phía trước kết quả đệ quy nên thứ tự ký tự không thay đổi.

**Cách sửa:** Đảo phần còn lại trước, sau đó nối ký tự đầu vào cuối:

```python
return reverse_code(code[1:]) + code[0]
```

Khi đó `reverse_code("ABC")` trả về `"CBA"`.

## 2. Phân tích lỗi `is_symmetric()`

Mã cũ chỉ có trường hợp cơ sở `len(code) == 1`.

Chạy tay `is_symmetric("7887")`:

1. `is_symmetric("7887")`: so sánh ký tự đầu `7` với ký tự cuối `7`; bằng nhau, gọi `is_symmetric("88")`.
2. `is_symmetric("88")`: so sánh `8` với `8`; bằng nhau, gọi `is_symmetric("")`.
3. `is_symmetric("")`: độ dài bằng 0 nên không thỏa `len(code) == 1`. Hàm tiếp tục truy cập `code[0]` và `code[-1]`, gây `IndexError`.

**Lời gọi gây lỗi:** `is_symmetric("")`, vì chuỗi rỗng không có ký tự ở vị trí đầu hoặc cuối.

## 3. Vì sao `is_symmetric("121")` vẫn đúng?

- `is_symmetric("121")`: ký tự đầu và cuối đều là `1`, nên gọi `is_symmetric("2")`.
- `is_symmetric("2")`: độ dài bằng 1 nên trả về `True`.

Vì vậy mã đối xứng có độ dài lẻ vẫn hoạt động.

Thử thêm `"123"`:
- Ký tự đầu `1` khác ký tự cuối `3`.
- Hàm trả về `False` ngay, đúng với kết quả mong đợi.

## 4. Sửa trường hợp cơ sở

Thay:

```python
if len(code) == 1:
    return True
```

bằng:

```python
if len(code) <= 1:
    return True
```

Điều kiện mới bao phủ cả chuỗi rỗng (độ dài 0) và chuỗi một ký tự (độ dài 1).

| Dữ liệu | Kết quả mong đợi | Kết quả sau sửa |
|---|---:|---:|
| `""` | `True` | `True` |
| `"11"` | `True` | `True` |
| `"12"` | `False` | `False` |

## 5. Ba câu hỏi kiểm tra đệ quy

### Hàm `reverse_code()`

1. **Trường hợp cơ sở có đúng không?** Có. Chuỗi rỗng trả về `""`, là chuỗi đảo ngược của chính nó.
2. **Phần ghép có đúng không?** Có. Đảo `code[1:]` rồi nối `code[0]` vào cuối sẽ tạo đúng chuỗi đảo ngược.
3. **Có tiến về trường hợp cơ sở không?** Có. Mỗi lần gọi dùng `code[1:]`, làm chuỗi ngắn đi một ký tự; cuối cùng chuỗi rỗng.

### Hàm `is_symmetric()`

1. **Trường hợp cơ sở có đúng không?** Có. Chuỗi rỗng và chuỗi một ký tự đều là đối xứng.
2. **Bước xử lý có đúng không?** Có. Nếu ký tự đầu và cuối khác nhau thì trả về `False`; nếu bằng nhau thì chỉ cần kiểm tra tiếp phần giữa.
3. **Có tiến về trường hợp cơ sở không?** Có. Mỗi lần gọi dùng `code[1:-1]`, làm chuỗi ngắn đi hai ký tự; cuối cùng còn 0 hoặc 1 ký tự.

## 6. Số lần gọi và độ phức tạp

Gọi `k` là độ dài chuỗi.

### `reverse_code()`

- Có đúng `k` lời gọi đệ quy và 1 lời gọi cơ sở, tổng cộng `k + 1` lần gọi hàm.
- Độ sâu ngăn xếp đệ quy là `O(k)`.
- Do phép nối chuỗi trong Python tạo chuỗi mới ở mỗi bước, tổng thời gian là `O(k²)`.

### `is_symmetric()`

- Với chuỗi đối xứng, có `floor(k/2)` lời gọi đệ quy và 1 lời gọi cơ sở, tổng cộng `floor(k/2) + 1` lần gọi hàm.
- Nếu phát hiện cặp ký tự khác nhau, hàm có thể dừng sớm.
- Thời gian tối đa là `O(k)`; độ sâu ngăn xếp là `O(k)`.

### Trường hợp mã dài 5.000 ký tự

- `reverse_code()` cần 5.001 lần gọi hàm.
- `is_symmetric()` với chuỗi đối xứng cần tối đa 2.501 lần gọi hàm.
- Python thường có giới hạn đệ quy mặc định khoảng 1.000 mức, nên các trường hợp này có thể gây `RecursionError`.
- Đề bài giới hạn mã giao dịch từ 1 đến 20 ký tự nên không gặp vấn đề đó trong phạm vi sử dụng đã nêu. Nếu cần hỗ trợ 5.000 ký tự, nên cân nhắc giải pháp lặp hoặc thuật toán không dùng đệ quy; tuy nhiên bài này yêu cầu giữ cách viết đệ quy.

## 7. Bốn bộ dữ liệu kiểm thử

| Trường hợp | Dữ liệu | Kết quả mong đợi | Kết quả sau sửa |
|---|---|---:|---:|
| Đối xứng độ dài lẻ | `"12321"` | `True` | `True` |
| Đối xứng độ dài chẵn | `"7887"` | `True` | `True` |
| Không đối xứng, khác ở giữa | `"12341"` | `False` | `False` |
| Chuỗi rỗng | `""` | `True` | `True` |

## 8. Kết luận

- `reverse_code()` được sửa bằng cách nối ký tự đầu vào **cuối** kết quả đệ quy.
- `is_symmetric()` được sửa trường hợp cơ sở thành `len(code) <= 1` để xử lý cả chuỗi rỗng và chuỗi một ký tự.
- Hàm đối xứng so sánh bằng `upper()` để không phân biệt chữ hoa, chữ thường.
- Cả hai hàm vẫn sử dụng đệ quy, không dùng vòng lặp, `[::-1]` hoặc `reversed()`.
