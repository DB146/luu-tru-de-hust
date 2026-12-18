# Lưu trữ đề thi HUST

Mọi môn nằm trong thư mục `source/`. Mỗi môn có một thư mục riêng, chia theo mã học phần rồi theo năm.

```
source/
├── giai-tich-1/
│   ├── header.tex      # phần khai báo LaTeX chung của môn
│   ├── subject.json    # tiêu đề mục lục, thứ tự mã học phần
│   ├── MI1111/2025/MI1111_20251_1.tex
│   ├── MI1112/2025/MI1112_20251_5.tex
│   └── MI1113/ MI1114/ MI1110Q/ MI1016/ ...
└── dai-so/             # cấu trúc giống giai-tich-1 (MI1141, MI1142, ...)
```

## Đặt tên file

`<mã học phần>_<năm><kỳ>_<số đề>.tex`

Ví dụ: `MI1111_20251_1` là học phần MI1111, kỳ 1 năm 2025, đề 1.
Mã khác có thể bắt đầu từ đề 5: `MI1112_20251_5`.

Mỗi file chứa một đề, từ `\examhead{...}` đến `\het`.

## Tạo PDF

```
python3 scripts/build.py giai-tich-1   # hoặc dai-so
```

PDF nằm ở `build/<tên môn>.pdf`. Script tìm mọi file `MI*.tex`, sắp xếp (kỳ mới trước), tạo mục lục tự động, rồi chạy `pdflatex` hai lần. Cần TeX Live có gói tiếng Việt (`texlive-lang-other`).

GitHub Actions (`.github/workflows/build-pdf.yml`) chỉ chạy khi bạn bấm tay (tab Actions, "Run workflow"). Kết quả là artifact của lượt chạy đó (tải về từ trang lượt chạy).

## Thêm môn mới

1. Tạo thư mục `source/<ten-mon>/` có `header.tex` và `subject.json`.
2. Thêm tên môn vào `matrix.subject` trong file workflow.
