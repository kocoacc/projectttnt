# Hệ Thống Định Giá Linh Kiện PC Cũ (Logic Mờ & Hệ Chuyên Gia)

Đồ án môn **Nhập Môn Trí Tuệ Nhân Tạo** — Ứng dụng Hệ chuyên gia và thuật toán Logic mờ (**Mamdani Fuzzy Inference System**) cài đặt từ đầu (**From-Scratch**) để định giá linh kiện máy tính cũ dựa trên tri thức thị trường thực tế.

## Nhóm Thực Hiện

| Thành viên | Vai trò | Nhiệm vụ chính |
| :--- | :--- | :--- |
| **NDQ Minh** | Kỹ sư Tri thức & Dữ liệu | Khảo sát giá thực tế Chợ Tốt / VOZ F68, thiết kế 4 biến đầu vào + 1 biến đầu ra, xây dựng bộ 45 luật mờ `IF-THEN`. |
| **TQ Minh** | Lập trình viên AI Lõi | Tự cài đặt toán học Logic mờ không dùng thư viện ngoài: Fuzzification (`TriangularMF`, `TrapezoidalMF`), Mamdani Inference, Defuzzification (COG). |
| **PQ Anh** | Giao diện & Báo cáo Kỹ thuật | Xây dựng pipeline dữ liệu, trực quan hóa tiến trình suy luận, đối soát sai số thực nghiệm (MAE, MAPE) và tài liệu báo cáo. |

## Cấu Trúc Dự Án

- `Dinh_Gia_Linh_Kien_PC_Logic_Mo.ipynb` — Chương trình Python (Jupyter Notebook) cài đặt lõi Logic mờ, trực quan hóa đồ thị Matplotlib và kiểm thử 10 mẫu thực tế.
- `dinh_gia_linh_kien.cpp` — Phiên bản cài đặt bằng C++17 thuần chuẩn hiệu năng cao kèm bảng đối soát và thanh trực quan ASCII.
- `Dinh_Gia_Linh_Kien_PC_Logic_Mo.pptx` — Slide thuyết trình báo cáo đồ án (30 slides).
- `generate_clean_notebook.py` & `build_slides.py` — Script tạo notebook và bộ slide thuyết trình.

## Hướng Dẫn Chạy Nhanh

### 1. Chạy phiên bản Python Notebook
Mở `Dinh_Gia_Linh_Kien_PC_Logic_Mo.ipynb` bằng VS Code hoặc Jupyter Notebook (yêu cầu `matplotlib`), sau đó nhấn **Run All**.

### 2. Biên dịch và chạy phiên bản C++17
```bash
clang++ -std=c++17 -O3 dinh_gia_linh_kien.cpp -o dinh_gia_linh_kien
./dinh_gia_linh_kien
```
