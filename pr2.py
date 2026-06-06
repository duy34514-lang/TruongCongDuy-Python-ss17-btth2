from functools import reduce

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def check_int(string, left=None, right=None):
    while True:
        try:
            if left is not None and right is not None:
                value = int(
                    input(f'nhập {string} trong khoảng {left}-{right}: '))
                if left <= value <= right:
                    return value
                print(f'nhập {string} trong khoảng {left}-{right}')
        except ValueError:
            print('vui lòng nhập số')


def split_product(product):
    try:
        code, name, price, rating = product.split('-')
        return code, name, price, rating
    except ValueError:
        code = product.split('-')[0]
        print(f'Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu')
        return None


def display_labels(products):
    print('--- DANH SÁCH TEM NHÃN ---')

    template = (
        'Mã: {code:<10} | '
        'Tên: {name:<20} | '
        'Giá: {price} VND | '
        'Rating: {rating}*'
    )

    for product in products:
        data = split_product(product)

        if data is None:
            continue

        code, name, price, rating = data

        if not price.isdigit():
            print(f'Bỏ qua sản phẩm {code} do giá tiền không hợp lệ')
            continue

        info = {
            'code': code,
            'name': name,
            'price': f'{int(price):,}',
            'rating': rating
        }

        print(template.format_map(info))


def sort_key(product):
    data = split_product(product)

    if data is None:
        return (float('inf'), float('inf'))

    code, name, price, rating = data

    try:
        return (-float(rating), int(price))
    except ValueError:
        print(f'Bỏ qua sản phẩm {code} do dữ liệu số không hợp lệ')
        return (float('inf'), float('inf'))


def sort_products(products):
    products.sort(key=sort_key)

    print('--- SẮP XẾP SẢN PHẨM ---')
    print('Đã sắp xếp thành công! Cập nhật danh sách:')

    for index, product in enumerate(products, start=1):
        print(f'{index}. {product}')


def calculate_total(products):
    prices = []

    for product in products:
        data = split_product(product)

        if data is None:
            continue

        code, name, price, rating = data

        if not price.isdigit():
            print(f'Bỏ qua sản phẩm {code} do giá tiền không hợp lệ')
            continue

        prices.append(int(price))

    total = reduce(lambda acc, x: acc + x, prices, 0)

    print('--- TỔNG GIÁ TRỊ KHO ---')
    print(f'Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.')


def display_menu():
    print('\n============= E-COMMERCE ANALYTICS =============')
    print('1. Hiển thị tem nhãn sản phẩm (format_map & F-String)')
    print('2. Sắp xếp sản phẩm thông minh (sort key)')
    print('3. Tính tổng giá trị kho hàng (reduce)')
    print('4. Đóng hệ thống')
    print('================================================')


def main():
    while True:
        display_menu()

        choice = check_int('chức năng', 1, 4)

        if choice == 1:
            display_labels(product_list)

        elif choice == 2:
            sort_products(product_list)

        elif choice == 3:
            calculate_total(product_list)

        else:
            print('Đóng hệ thống thành công.')
            break


main()
