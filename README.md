# Lưu trữ đề thi HUST

Mỗi môn có một thư mục riêng, chia theo nhóm ngành rồi theo năm.

```
giai-tich-1/
├── header.tex          # phần khai báo LaTeX chung của môn
├── subject.json        # tiêu đề mục lục, thứ tự mã học phần
├── nhom-nganh-1/2025/MI1111_20251_1.tex
├── nhom-nganh-2/2025/MI1112_20251_5.tex
├── nhom-nganh-3/ ...
├── nhom-nganh-4/ ...
└── khac/               # học phần không ghi nhóm ngành (MI1016)
```

## Đặt tên file

`<mã học phần>_<năm><kỳ>_<số đề>.tex`

Ví dụ: `MI1111_20251_1` là Giải tích 1, nhóm ngành 1, kỳ 1 năm 2025, đề 1.
Nhóm ngành 2 có thể bắt đầu từ đề 5: `MI1112_20251_5`.

Mỗi file chứa một đề, từ `\examhead{...}` đến `\het`.

## Tạo PDF

```
python3 scripts/build.py giai-tich-1
```

PDF nằm ở `build/giai-tich-1.pdf`. Script tìm mọi file `MI*.tex`, sắp xếp (kỳ mới trước), tạo mục lục tự động, rồi chạy `pdflatex` hai lần. Cần TeX Live có gói tiếng Việt (`texlive-lang-other`).

GitHub Actions (`.github/workflows/build-pdf.yml`) chạy khi có thay đổi. Kết quả nằm ở artifact và ở release `latest`.

## Thêm môn mới

1. Tạo thư mục `<ten-mon>/` có `header.tex` và `subject.json`.
2. Thêm tên môn vào `matrix.subject` trong file workflow.
