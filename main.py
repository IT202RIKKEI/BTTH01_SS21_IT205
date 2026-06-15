import logging

logging.basicConfig(
    filename="management_momo.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding="utf-8"
)

current_balance_wallet = 0.0


# *** Chức năng 1: Nạp tiền vào ví (Deposit)
def deposit_money():
    global current_balance_wallet
    while True:
        try:
            deposit_amount = float(input("Số tiền nạp vào: "))

            if deposit_amount <= 0:
                print("Số tiền nạp vào phải lớn hơn 0")
                logging.warning(
                    f"InvalidAmountError: Attempted to process {deposit_amount} VND.")
                continue

            break
        except ValueError:
            print("Số tiền nạp vào phải lớn hơn 0")
            logging.error(
                "ValueError: Invalid numeric input for deposit.")

    # được r thì + tiền vào
    current_balance_wallet += deposit_amount
    print(f"Nạp tiền thành công với số tiền: {deposit_amount}")
    logging.info(
        f"Deposit successful: +{deposit_amount:,} VND. Current Balance: {current_balance_wallet:,} VND")


# *** Chức năng 2: Chuyển tiền (Transfer)
def transfer_money():
    global current_balance_wallet

    # nhập sdt ng nhận
    while True:
        receive_phone = input("Số điện thoại người nhận: ").strip()

        if not receive_phone:
            print("sdt không được để trống!")
            continue
        # length khác 10
        if len(receive_phone) != 10 or not receive_phone.isdigit():
            print("Số điện thoại không hợp lệ!")
            continue
        break
    # số tiền chuyển
    while True:
        try:
            transfer_amount = float(input("Số tiền chuyển đi: "))

            if transfer_amount <= 0:
                print("Số tiền nạp vào phải lớn hơn 0")
                logging.warning(
                    f"InvalidAmountError: Attempted to process {transfer_amount} VND.")
                continue

            # số dư k đủ
            if transfer_amount > current_balance_wallet:
                logging.warning(
                    f"Transfer failed - Insufficient balance: Wallet has {current_balance_wallet} VND, tried to transfer {transfer_amount} VND.")
                print("Số dư không đủ!")
                return

            # check số tiên chuyển lớn hơn 10 củ và ghi logging
            if transfer_amount >= 10000000:
                logging.warning(
                    f"High value transaction detected: [{transfer_amount:,}] VND to [{receive_phone}]")
            break
        except ValueError:
            print("Số tiền chuyển đi phải lớn hơn 0")
            logging.error(
                "ValueError: Invalid numeric input for deposit.")

    # trừ tiền tk người chuyển
    current_balance_wallet -= transfer_amount
    # in log
    print(f"Chuyển tiền thành công tới số điện thoại {receive_phone}.")
    print(f"Số tiền đã chuyển: {transfer_amount:,} VND")
    print(f"Số dư còn lại: {current_balance_wallet:,} VND")

    # ghi log
    logging.info(
        f"Transfer successful: -{transfer_amount} VND to {receive_phone}. Current Balance: {current_balance_wallet}")


# *** Chức năng 3: Xem số dư hiện tại
def show_current_balance():
    print("--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {current_balance_wallet}")
    logging.info(f"Balance checked. Current Balance: {current_balance_wallet}")


def main():
    while True:
        try:
            print("\n========== VÍ MOMO GIẢ LẬP ==========")
            print("1. Nạp tiền vào ví")
            print("2. Chuyển tiền")
            print("3. Xem số dư hiện tại")
            print("4. Thoát chương trình")
            print("===============================================")

            choice = input("Chọn chức năng (1-4): ").strip()

            if not choice:
                print("[Lỗi]: Vui lòng không được để trống lựa chọn!")
                continue

            user_choice = int(choice)

            match user_choice:
                case 1:

                    deposit_money()
                case 2:
                    transfer_money()
                case 3:
                    show_current_balance()
                case 4:
                    print("\nCảm ơn bạn đã sử dụng Ví MoMo Giả Lập. Tạm biệt!")
                    break
                case _:
                    print(
                        "[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập số nguyên từ 1 đến 4.")

        except ValueError:
            print(
                "[Lỗi]: Định dạng không hợp lệ! Vui lòng chỉ nhập số nguyên từ 1 đến 4.")


if __name__ == "__main__":
    main()
