"""Module xử lý các nghiệp vụ tài chính của ví điện tử bằng hàm thuần túy."""


from main import deposit, transfer


def deposit(wallet: dict, amount: float) -> dict:
    """Nạp tiền vào ví và kiểm tra điều kiện biên."""
    if amount <= 0:
        # Ghi chữ 'InvalidAmountError' vào thông điệp để file test tóm lấy
        raise ValueError("InvalidAmountError: Số tiền nạp phải lớn hơn 0")

    wallet["balance"] += amount
    return wallet


def transfer(wallet: dict, amount: float, phone: str) -> dict:
    """Chuyển tiền từ ví đến số điện thoại khác và kiểm tra số dư."""
    if amount <= 0:
        raise ValueError("InvalidAmountError: Số tiền chuyển phải lớn hơn 0")

    if amount > wallet["balance"]:
        # Ghi chữ 'InsufficientBalanceError' vào thông điệp lỗi
        raise ValueError("InsufficientBalanceError: Số dư tài khoản không đủ")

    wallet["balance"] -= amount
    return wallet


"""Module tự động chạy Unit Test bằng hàm thuần túy để bảo vệ logic ví."""

# Import các hàm nghiệp vụ từ file main sang để kiểm tra


def test_deposit_success():
    """Test Case 1: Kiểm tra nạp tiền đúng có tăng số dư không."""
    print("Đang chạy Test Case 1 (Nạp tiền thành công)...")
    wallet = {"balance": 1000.0}

    result = deposit(wallet, 500.0)
    # Khẳng định số dư sau khi nạp 500 phải bằng 1500
    assert result["balance"] == 1500.0
    print("➔ Kết quả: THÀNH CÔNG (Số dư tăng chính xác lên 1500.0)")


def test_transfer_insufficient_balance():
    """Test Case 2: Kiểm tra hàm chuyển tiền có sinh lỗi InsufficientBalanceError không."""
    print("Đang chạy Test Case 2 (Chuyển tiền vượt quá số dư)...")
    wallet = {"balance": 2000.0}

    try:
        transfer(wallet, 3000.0, "0123456789")
        # Nếu chạy qua dòng trên mà không dính lỗi -> Test thất bại
        assert False, "Hàm không chặn được khi số dư không đủ!"
    except ValueError as e:
        # Kiểm tra xem chuỗi thông điệp có chứa tên lỗi yêu cầu không
        assert "InsufficientBalanceError" in str(e)
        print("➔ Kết quả: THÀNH CÔNG (Đã kích hoạt lỗi InsufficientBalanceError)")


def test_invalid_amount():
    """Test Case 3: Kiểm tra xem có sinh lỗi InvalidAmountError khi nạp tiền âm không."""
    print("Đang chạy Test Case 3 (Nạp tiền âm)...")
    wallet = {"balance": 500.0}

    try:
        deposit(wallet, -100.0)
        assert False, "Hàm không chặn được khi nạp tiền âm!"
    except ValueError as e:
        # Kiểm tra xem chuỗi thông điệp có chứa tên lỗi yêu cầu không
        assert "InvalidAmountError" in str(e)
        print("➔ Kết quả: THÀNH CÔNG (Đã kích hoạt lỗi InvalidAmountError)")


def run_all_wallet_tests():
    """Hàm khởi chạy và gom toàn bộ các kịch bản kiểm thử."""
    print("=== KÍCH HOẠT HỆ THỐNG KIỂM THỬ VÍ ĐIỆN TỬ ===")
    try:
        test_deposit_success()
        print("-" * 60)
        test_transfer_insufficient_balance()
        print("-" * 60)
        test_invalid_amount()
        print("=" * 60)
        print("KẾT QUẢ CHUNG: Toàn bộ 3 Test Cases đều ĐẠT CHUẨN (PASSED)!")
    except AssertionError as e:
        print(
            f"\n[THẤT BẠI LOGIC]: Thuật toán đang bị sai biên! Chi tiết: {e}")


if __name__ == "__main__":
    run_all_wallet_tests()
