available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(ticket_quantity, ticket_class):
    """
    Tính tổng chi phí đặt vé.

    Parameters:
        ticket_quantity (int): Số lượng vé cần đặt.
        ticket_class (int): 1 = Economy, 2 = Business.

    Returns:
        float: Tổng tiền sau khi cộng 5% phí dịch vụ.
    """

    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05

    total_cost = subtotal + service_fee

    print("-> Xác nhận đặt chỗ:")
    print(
        f"Số lượng: {ticket_quantity} | "
        f"Hạng: {'Economy' if ticket_class == 1 else 'Business'}"
    )
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${total_cost}")

    return total_cost


def book_tickets(ticket_quantity, total_cost):
    """
    Xử lý đặt vé và cập nhật dữ liệu chuyến bay.

    Parameters:
        ticket_quantity (int): Số lượng vé đặt.
        total_cost (float): Tổng tiền thanh toán.

    Returns:
        bool: True nếu đặt vé thành công.
    """

    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_cost

    print(
        f"Đặt vé thành công! Ghế trống còn lại: "
        f"{available_seats}"
    )

    return True


def cancel_ticket(ticket_quantity):
    """
    Hủy vé và hoàn tiền.

    Parameters:
        ticket_quantity (int): Số lượng vé muốn hủy.

    Returns:
        float: Số tiền được hoàn.
    """

    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        print(
            "Lỗi: Số lượng vé hủy vượt quá "
            "số vé đã bán ra."
        )
        return 0

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    print(
        f"Hủy vé thành công. Hệ thống đã hoàn lại: "
        f"${refund_amount} (80% giá cơ bản)."
    )
    print(f"Ghế trống hiện tại: {available_seats}")

    return refund_amount


def display_flight_status():
    """
    Hiển thị báo cáo tình trạng chuyến bay.

    Bao gồm:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu hiện tại

    Returns:
        None
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")
    print("------------------------------------")


def main():
    while True:

        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")

            try:
                ticket_quantity = int(
                    input("Nhập số lượng vé: ")
                )

                if ticket_quantity <= 0:
                    print("Số lượng vé không hợp lệ.")
                    continue

                ticket_class = int(
                    input(
                        "Chọn hạng vé "
                        "(1: Economy, 2: Business): "
                    )
                )

                if ticket_class not in [1, 2]:
                    print("Hạng vé không hợp lệ.")
                    continue

                total_cost = calculate_ticket_cost(
                    ticket_quantity,
                    ticket_class
                )

                book_tickets(
                    ticket_quantity,
                    total_cost
                )

            except ValueError:
                print("Dữ liệu nhập không hợp lệ.")

        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")

            try:
                ticket_quantity = int(
                    input("Nhập số lượng vé muốn hủy: ")
                )

                if ticket_quantity <= 0:
                    print("Số lượng vé không hợp lệ.")
                    continue

                cancel_ticket(ticket_quantity)

            except ValueError:
                print("Dữ liệu nhập không hợp lệ.")

        elif choice == "3":
            display_flight_status()

        elif choice == "4":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


main()