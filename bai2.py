data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]
def calculate_bonus(matches, mmr):
    bonus = (matches * 10) + (int(mmr) * 0.5)
    return bonus
def process(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
        except IndexError:
            print(f"{record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"{record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
process(data)
# loi vi p[2] dang lay phan tu thu 3 trong tuple
# nếu sửa SofM rồi chạy đến sẽ bị lỗi ValueError ở dòng int
# Thêm:print("Dang xu ly:", p) để biết chương trình đang xử lý bản ghi nào trước khi bị lỗi
# nên đổi tên biến ds player_records