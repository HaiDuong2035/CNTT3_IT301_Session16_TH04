
# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem thứ tự | Không có | Danh sách khách theo thứ tự ưu tiên | Danh sách rỗng: Không còn khách chờ |
| Check-in | Mã vé, nhóm, ghế | Đã check-in VJxxxx | Mã vé sai, mã trùng, nhóm sai, ghế sai, ghế trùng |
| Mời khách | Số lượng k | Danh sách mã vé được mời | k = 0, k lớn hơn số khách hoặc nhập chữ |
| Thoát | Lựa chọn 4 | Thông báo số khách còn chờ | Không có |

### Các trường hợp kiểm tra dữ liệu

- Mã vé:
  - Hợp lệ: VJ1007, vj1007.
  - Không hợp lệ: VN1008, VJ123, VJ12345.
  - Mã vé trùng: Hành khách đã check-in: VJ1002.

- Nhóm:
  - Hợp lệ: Hỗ trợ đặc biệt, SkyBoss, Thường.
  - Không phân biệt chữ hoa, chữ thường.
  - Không hợp lệ: VIP.

- Ghế:
  - Hợp lệ: 31F, 25d, 1A, 40F.
  - Không hợp lệ: 0A, 41A, 12G, A12.
  - Ghế trùng: Ghế 31F đã có người.

- Mời khách:
  - k = 0: Không hợp lệ.
  - k lớn hơn số khách chờ: Không hợp lệ.
  - Nhập chữ: Không hợp lệ.
  - Mời hết khách: Danh sách chờ rỗng.

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng make_passengers().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Xử lý chức năng tương ứng:
   - Chức năng 1: Tạo bản sao và sắp xếp bằng Insertion sort, sau đó in kết quả.
   - Chức năng 2: Nhận mã vé, nhóm, ghế; kiểm tra dữ liệu; chuẩn hóa và thêm khách.
   - Chức năng 3: Kiểm tra số lượng k; sắp xếp; lấy k khách đầu; xóa khỏi danh sách chờ.
   - Chức năng 4: In số khách còn chờ và kết thúc.
5. Nếu dữ liệu sai, in thông báo lỗi và quay lại menu.
6. Nếu lựa chọn sai, in thông báo và quay lại menu.

## 3. Khóa so sánh ba tiêu chí

Thứ tự ưu tiên gồm ba tiêu chí:

1. Nhóm:
   - Hỗ trợ đặc biệt: 0.
   - SkyBoss: 1.
   - Thường: 2.
   - Nhóm có thứ hạng nhỏ hơn được lên trước.

2. Hàng ghế:
   - Hàng lớn hơn được lên trước.
   - Sử dụng số âm của hàng ghế để sắp xếp tăng dần.

3. Chữ ghế:
   - Chữ A đến F theo thứ tự tăng dần.

Khóa so sánh:

    key = (group_rank, -row, letter)

Ví dụ:

    Hành khách 1: Thường, 31A
    Hành khách 2: Thường, 31F

Hai khách cùng nhóm và cùng hàng, A nhỏ hơn F nên 31A lên trước.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Nguyên lý

Insertion sort chia danh sách thành hai phần:

- Phần bên trái: đã được sắp xếp.
- Phần bên phải: chưa được sắp xếp.

Mỗi lượt lấy một phần tử ở phần chưa sắp xếp, so sánh với các phần tử bên trái và dịch chuyển phần tử lớn hơn sang phải.

Sau đó chèn phần tử đang xét vào vị trí phù hợp.

### 4.2. Các bước giải thuật

1. Bắt đầu từ phần tử thứ hai (i = 1).
2. Lưu phần tử hiện tại vào biến current.
3. So sánh khóa của current với phần tử đứng trước.
4. Nếu phần tử đứng trước có khóa lớn hơn thì dịch sang phải.
5. Lặp lại đến khi tìm được vị trí phù hợp.
6. Chèn current vào vị trí đó.
7. Tăng i và tiếp tục đến hết danh sách.

### 4.3. Lưu đồ

    Bắt đầu
       |
    i = 1
       |
    i < n ?
      / \
    Có   Không
    |      |
    Lưu    Kết thúc
    current
    |
    j = i - 1
    |
    j >= 0 và key[j] > key[current] ?
       / \
     Có   Không
     |      |
    Dịch    Chèn current
    sang phải vào vị trí j+1
     |      |
    j = j-1 |
       \   /
       i = i+1
          |
       Quay lại i < n

### 4.4. Chạy tay trên 6 khách mẫu

Danh sách ban đầu:

| Mã vé | Nhóm | Ghế |
|---|---|---|
| VJ1001 | Thường | 12C |
| VJ1002 | SkyBoss | 2A |
| VJ1003 | Thường | 31F |
| VJ1004 | Hỗ trợ đặc biệt | 18B |
| VJ1005 | Thường | 31A |
| VJ1006 | SkyBoss | 1C |

Thực hiện Insertion sort:

- Ban đầu:
  VJ1001

- Lượt 1: Xét VJ1002.
  SkyBoss ưu tiên hơn Thường.
  VJ1002, VJ1001.

- Lượt 2: Xét VJ1003.
  VJ1003 thuộc nhóm Thường, đứng sau SkyBoss.
  VJ1002, VJ1001, VJ1003.

- Lượt 3: Xét VJ1004.
  Hỗ trợ đặc biệt ưu tiên cao nhất.
  VJ1004, VJ1002, VJ1001, VJ1003.

- Lượt 4: Xét VJ1005.
  Cùng nhóm và cùng hàng với VJ1003.
  Ghế 31A đứng trước 31F.
  VJ1004, VJ1002, VJ1001, VJ1005, VJ1003.

- Lượt 5: Xét VJ1006.
  Cùng nhóm SkyBoss với VJ1002.
  Hàng 2 đứng trước hàng 1.
  VJ1004, VJ1002, VJ1006, VJ1001, VJ1005, VJ1003.

### 4.5. Kết quả cuối cùng

| Thứ tự | Mã vé | Nhóm | Ghế |
|---|---|---|---|
| 1 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1006 | SkyBoss | 1C |
| 4 | VJ1005 | Thường | 31A |
| 5 | VJ1003 | Thường | 31F |
| 6 | VJ1001 | Thường | 12C |

### 4.6. Độ phức tạp

- Thời gian tốt nhất: O(n) khi danh sách đã có thứ tự.
- Thời gian trung bình: O(n²).
- Thời gian xấu nhất: O(n²).
- Bộ nhớ phụ: O(n) do tạo bản sao danh sách.
- Insertion sort ổn định nếu chỉ dịch phần tử có khóa lớn hơn, không dịch phần tử có khóa bằng nhau.
