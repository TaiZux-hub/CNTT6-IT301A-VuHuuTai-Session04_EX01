def reverse_code(code):
    """Trả về chuỗi code viết ngược bằng đệ quy."""
    if code == "":
        return ""
    return reverse_code(code[1:]) + code[0]


def is_symmetric(code):
    """Kiểm tra chuỗi đối xứng, không phân biệt chữ hoa và chữ thường."""
    # Chuỗi rỗng và chuỗi một ký tự đều là đối xứng.
    if len(code) <= 1:
        return True

    # Nếu ký tự đầu và cuối khác nhau thì chuỗi không đối xứng.
    if code[0].upper() != code[-1].upper():
        return False

    # Tiếp tục kiểm tra phần giữa.
    return is_symmetric(code[1:-1])


if __name__ == "__main__":
    for code in ["MOMO24", "ABC", "X"]:
        print(f"Đảo {code}:", reverse_code(code))

    for code in ["121", "7887", "12321", "MOMO", "A"]:
        print(f"{code} đối xứng?", is_symmetric(code))

    print("Mã rỗng đối xứng?", is_symmetric(""))
