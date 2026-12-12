# <div align="center">projectttnt</div>

Đồ án môn **Nhập Môn Trí Tuệ Nhân Tạo** — Hệ thống định giá linh kiện PC cũ ứng dụng **Logic Mờ (Mamdani Fuzzy Inference System)** tự cài đặt từ đầu (**From-Scratch**).

## fuzzy_pc_pricing:

### membership_functions:

- input_variables: 4 (`age`, `condition`, `performance`, `warranty`)
- output_variable: 1 (`retention_rate` 10% - 100%)
- rule_base: 45 IF-THEN rules

![](fuzzy_pc_pricing/membership_functions.png)

### case_cpu_i5_10400f:

- runtime: 0.48ms
- base_price: 3,600,000 VND
- market_price: 1,900,000 VND
- predicted_price: 2,020,000 VND (56.06%)
- error: 6.32%

![](fuzzy_pc_pricing/case_cpu_i5_10400f.png)

### case_rtx_3060_miner:

- runtime: 0.82ms
- base_price: 9,500,000 VND
- market_price: 3,600,000 VND
- predicted_price: 3,430,000 VND (36.12%)
- error: 4.72%

![](fuzzy_pc_pricing/case_rtx_3060_miner.png)

### case_ram_16gb_likenew:

- runtime: 0.66ms
- base_price: 1,100,000 VND
- market_price: 880,000 VND
- predicted_price: 920,000 VND (83.36%)
- error: 4.55%

![](fuzzy_pc_pricing/case_ram_16gb_likenew.png)

### case_gtx_750ti_old:

- runtime: 0.36ms
- base_price: 3,200,000 VND
- market_price: 600,000 VND
- predicted_price: 590,000 VND (18.39%)
- error: 1.67%

![](fuzzy_pc_pricing/case_gtx_750ti_old.png)

### benchmark_10_samples:

- dataset: `fuzzy_pc_pricing/benchmark_dataset` (Chợ Tốt / VOZ F68)
- mae: 130,000 VND
- mape: 6.69%

![](fuzzy_pc_pricing/benchmark_comparison.png)

---

## project_structure:

- `fuzzy_pc_pricing/` — Mã nguồn Python mô-đun hóa (`MembershipFunction.py`, `FuzzyEngine.py`, `KnowledgeBase.py`, `main.py`, `benchmark_dataset`, ảnh kết quả `.png`).
- `cpp_implementation/` — Mã nguồn C++17 thuần (`dinh_gia_linh_kien.cpp`).
- `notebook/` — Jupyter Notebook chạy trực tiếp trên VS Code (`Dinh_Gia_Linh_Kien_PC_Logic_Mo.ipynb`).
- `slides/` — Slide báo cáo đồ án 30 trang (`Dinh_Gia_Linh_Kien_PC_Logic_Mo.pptx`).
- `scripts/` — Script tự động sinh notebook và slide thuyết trình.

## team_members:

| Thành viên | Vai trò | Nhiệm vụ chính |
| :--- | :--- | :--- |
| **NDQ Minh** | Kỹ sư Tri thức & Dữ liệu | Khảo sát thị trường, thiết kế không gian biến mờ, xây dựng bộ 45 luật mờ `IF-THEN`. |
| **TQ Minh** | Lập trình viên AI Lõi | Tự cài đặt toán học Logic mờ không dùng thư viện ngoài (`TriangularMF`, `TrapezoidalMF`, Mamdani, COG). |
| **PQ Anh** | Giao diện & Báo cáo | Pipeline trực quan hóa kết quả, đối soát sai số (MAE, MAPE) và tài liệu báo cáo. |

## quick_start:

```bash
# Chạy phiên bản Python module & tạo lại biểu đồ
python3 fuzzy_pc_pricing/main.py

# Biên dịch và chạy phiên bản C++17
clang++ -std=c++17 -O3 cpp_implementation/dinh_gia_linh_kien.cpp -o dinh_gia_linh_kien
./dinh_gia_linh_kien
```
