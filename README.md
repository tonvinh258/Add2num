# Add2num
Nội dung: cộng 2 số lớn với thuật toán như học sinh tiểu học
Ví dụ: sum(1234,897) sẽ được thực hiện bằng cách lấy 4 cộng 7 được 11 ghi 1 nhớ 1, lặp lại đến khi kết thúc.

# Cài Đặt

Import MyBigNumber class và gọi sum() method kiểu kiểu như dưới này:

from mybignumber import MyBigNumber

calculator = MyBigNumber()

result = calculator.sum("1234", "897")
print(result)

Expected output: 2131

# Thuật toán
- Check max length của 2 string
- Traverse hai string từ trái sang phải
- Convert char thành digit
- Cộng hai digit
- Lấy kết quả bước trước chia 10 lấy phần nguyên để nhớ sang vòng lặp tiếp theo
- Phần đơn vị của kết quả được đưa thẳng vào đầu string kết quả

# Logging

module dùng thư viện logging để theo dõi từng phép tính. Để cài đặt logging làm giống như sau:


import logging
from mybignumber import MyBigNumber

logging.basicConfig(level=logging.INFO)

calculator = MyBigNumber()
print(calculator.sum("1234", "897"))

# Test

Chạy testing như sau: python test_mybignumber

# Version

0.0.1 — Initial release.

# Requirements

Python 3.10 or later.

