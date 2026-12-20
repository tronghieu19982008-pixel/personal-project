# app.py - Toàn bộ xử lý nằm ở Python (Flask), không còn dùng JavaScript
import unicodedata

from flask import Flask, render_template, request

app = Flask(__name__)

# DU LIEU 21 MV: 2020 - 2026
# views la so lieu tham khao, co the thay doi theo thoi gian.

songs = [
    # NAM 2020
    {"name": "Hoa Nở Không Màu", "singer": "Hoài Lâm", "year": 2020, "views": 230000000},
    {"name": "Anh Thanh Niên", "singer": "HuyR", "year": 2020, "views": 170000000},
    {"name": "Hơn Cả Yêu", "singer": "Đức Phúc", "year": 2020, "views": 100000000},

    # NAM 2021
    {"name": "Muộn Rồi Mà Sao Còn", "singer": "Sơn Tùng M-TP", "year": 2021, "views": 246000000},
    {"name": "Rồi Tới Luôn", "singer": "Nal", "year": 2021, "views": 215000000},
    {"name": "Laylalay", "singer": "Jack", "year": 2021, "views": 57000000},

    # NAM 2022
    {"name": "Đám Cưới Nha", "singer": "Hồng Thanh, DJ Mie", "year": 2022, "views": 144000000},
    {"name": "Waiting For You", "singer": "MONO", "year": 2022, "views": 110000000},
    {"name": "Vì Mẹ Anh Bắt Chia Tay", "singer": "Miu Lê, Karik", "year": 2022, "views": 90000000},

    # NAM 2023
    {"name": "Cắt Đôi Nỗi Sầu", "singer": "Tăng Duy Tân", "year": 2023, "views": 180000000},
    {"name": "Bạn Đời", "singer": "Karik, G.Ducky", "year": 2023, "views": 139000000},
    {"name": "Em Đồng Ý (I Do)", "singer": "Đức Phúc, 911", "year": 2023, "views": 100000000},

    # NAM 2024
    {"name": "Đừng Làm Trái Tim Anh Đau", "singer": "Sơn Tùng M-TP", "year": 2024, "views": 190000000},
    {"name": "Chúng Ta Của Tương Lai", "singer": "Sơn Tùng M-TP", "year": 2024, "views": 120000000},
    {"name": "Mất Kết Nối", "singer": "Dương Domic", "year": 2024, "views": 80000000},

    # NAM 2025
    {"name": "Bắc Bling", "singer": "Hòa Minzy, Xuân Hinh, Tuấn Cry", "year": 2025, "views": 200000000},
    {"name": "Phép Màu", "singer": "MAYDAYs", "year": 2025, "views": 50000000},
    {"name": "Còn Gì Đẹp Hơn", "singer": "Nguyễn Hùng", "year": 2025, "views": 35000000},

    # NAM 2026
    {"name": "Tìm Em", "singer": "Hngle, Bảo Anh", "year": 2026, "views": 103000000},
    {"name": "Come My Way", "singer": "Sơn Tùng M-TP, Tyga", "year": 2026, "views": 45600000},
    {"name": "Như Một Người Dưng", "singer": "Osad, Hà An Huy", "year": 2026, "views": 32000000}
]


# ===== CÁC HÀM HỖ TRỢ =====

def normalize(text):
    """Bỏ dấu tiếng Việt và viết thường: "Sơn Tùng" -> "son tung"."""
    text = unicodedata.normalize("NFD", text.lower())
    # Bỏ các ký tự dấu (loại "Mn") sau khi tách dấu ra khỏi chữ
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return text.replace("đ", "d")


def get_singers(song):
    """Tách "Karik, G.Ducky" -> ["Karik", "G.Ducky"]."""
    return [name.strip() for name in song["singer"].split(",")]


def filter_songs(keyword, year, sort):
    """Tìm kiếm, lọc theo năm rồi sắp xếp theo lượt xem."""
    keyword = normalize(keyword.strip())
    result = []

    for song in songs:
        match_text = keyword in normalize(song["name"]) or keyword in normalize(song["singer"])
        match_year = year == "all" or str(song["year"]) == year
        if match_text and match_year:
            result.append(song)

    # sort = "high": nhiều view -> ít view; ngược lại: ít view -> nhiều view
    result.sort(key=lambda s: s["views"], reverse=(sort == "high"))
    return result


def rank_singers():
    """Tính tổng lượt xem của từng ca sĩ (MV hợp tác tính cho từng người)."""
    singers = {}  # dạng { "Jack": {"name": ..., "total_views": ..., "total_songs": ...} }

    for song in songs:
        for name in get_singers(song):
            if name not in singers:
                singers[name] = {"name": name, "total_views": 0, "total_songs": 0}
            singers[name]["total_views"] += song["views"]
            singers[name]["total_songs"] += 1

    return sorted(singers.values(), key=lambda s: s["total_views"], reverse=True)


# ===== ROUTE =====

@app.route("/")
def home():
    # Lấy dữ liệu từ địa chỉ web, ví dụ: /?q=son tung&year=2024&sort=high
    keyword = request.args.get("q", "")
    year = request.args.get("year", "all")
    sort = request.args.get("sort", "high")

    years = sorted({song["year"] for song in songs}, reverse=True)  # năm mới lên đầu

    return render_template(
        "index.html",
        songs=filter_songs(keyword, year, sort),
        singers=rank_singers(),
        years=years,
        keyword=keyword,
        selected_year=year,
        selected_sort=sort,
    )


if __name__ == "__main__":
    app.run(debug=True)
