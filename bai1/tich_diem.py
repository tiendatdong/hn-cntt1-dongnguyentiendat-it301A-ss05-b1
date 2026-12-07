
def tier(points):
    if points >= 200:
        return "Kim cương"
    elif points >= 100:
        return "Vàng"
    elif points >= 50:
        return "Bạc"
    return "Thành viên"


def total_points(bills):
    if len(bills) == 0:
        return 0

    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    if len(bills) == 0:
        return 0

    count = 1 if bills[0] >= threshold else 0

    return count + count_big(bills[1:], threshold)


def largest(bills):
    if len(bills) == 0:
        return None

    if len(bills) == 1:
        return bills[0]

    rest_largest = largest(bills[1:])

    if bills[0] > rest_largest:
        return bills[0]

    return rest_largest
