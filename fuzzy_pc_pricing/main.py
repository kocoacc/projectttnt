"""
Chương Trình Chính: Định Giá Linh Kiện PC Cũ & Xuất Biểu Đồ Trực Quan - PQ Anh
"""

import os
import sys
import time
import tempfile
from typing import Dict, List

# Tránh cảnh báo cache Matplotlib
os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "matplotlib_cache"))

# Hỗ trợ chạy trực tiếp khi có .vendor cục bộ ở thư mục cha
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_vendor = os.path.join(os.path.dirname(current_dir), ".vendor")
if os.path.exists(parent_vendor) and parent_vendor not in sys.path:
    sys.path.insert(0, parent_vendor)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from KnowledgeBase import build_knowledge_base
from FuzzyEngine import MamdaniInferenceEngine

plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.sans-serif"] = "Arial"


def plot_all_membership_functions(engine: MamdaniInferenceEngine, save_path: str) -> None:
    """Vẽ và lưu đồ thị toàn bộ các hàm liên thuộc đầu vào & đầu ra."""
    all_vars = list(engine.input_vars.values()) + [engine.output_var]
    fig, axes = plt.subplots(len(all_vars), 1, figsize=(10, 2.3 * len(all_vars)))
    colors = ["#1D4ED8", "#D97706", "#059669", "#DC2626", "#7C3AED"]

    for ax, var in zip(axes, all_vars):
        step = (var.max_val - var.min_val) / 400
        x_vals = [var.min_val + i * step for i in range(401)]

        for idx, (term_name, mf) in enumerate(var.terms.items()):
            y_vals = [mf.compute(x) for x in x_vals]
            col = colors[idx % len(colors)]
            ax.plot(x_vals, y_vals, label=term_name, color=col, linewidth=2.0)
            ax.fill_between(x_vals, y_vals, alpha=0.08, color=col)

        ax.set_title(f"Fuzzy Variable: {var.name.upper()} ({var.unit})", fontsize=11, fontweight="bold")
        ax.set_ylim(-0.05, 1.1)
        ax.set_xlim(var.min_val, var.max_val)
        ax.grid(True, linestyle="--", alpha=0.4)
        ax.legend(loc="upper right", fontsize=8.5)
        ax.set_ylabel("mu(x)", fontsize=9)

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches="tight")
    plt.close(fig)


def evaluate_and_plot_case(
    engine: MamdaniInferenceEngine,
    title: str,
    base_price: float,
    age: float,
    condition: float,
    performance: float,
    warranty: float,
    save_path: str,
) -> Dict[str, float]:
    """Định giá 1 linh kiện và xuất đồ thị tiến trình suy luận Mamdani + COG."""
    raw_inputs = {
        "age": age,
        "condition": condition,
        "performance": performance,
        "warranty": warranty,
    }
    t0 = time.perf_counter()
    crisp_rate, active_rules, y_samples, agg_mu = engine.infer(raw_inputs)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    predicted_price = round((crisp_rate / 100.0) * base_price, -4)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.2))

    # Cột trái: Firing strength các luật kích hoạt
    rule_ids = list(active_rules.keys())
    alphas = [active_rules[rid][0] for rid in rule_ids]
    labels = [f"L{rid}: {active_rules[rid][2][:24]}" for rid in rule_ids]
    y_pos = range(len(rule_ids))

    bars = ax1.barh(y_pos, alphas, color="#1D4ED8", alpha=0.85, edgecolor="#0F172A")
    ax1.set_yticks(list(y_pos))
    ax1.set_yticklabels(labels, fontsize=8.5)
    ax1.set_xlim(0, 1.08)
    ax1.set_xlabel("Firing Strength (alpha)", fontsize=10, fontweight="bold")
    ax1.set_title(f"{title} - {len(rule_ids)} Active Rules", fontsize=11, fontweight="bold")
    ax1.grid(True, linestyle="--", alpha=0.4, axis="x")
    for bar, a in zip(bars, alphas):
        ax1.text(a + 0.02, bar.get_y() + bar.get_height() / 2, f"{a:.2f}", va="center", fontsize=8.5, fontweight="bold")

    # Cột phải: Bề mặt mờ & điểm trọng tâm COG
    ax2.plot(y_samples, agg_mu, color="#0F172A", linewidth=2, label="Aggregated Surface mu(y)")
    ax2.fill_between(y_samples, agg_mu, color="#0EA5E9", alpha=0.35, label="Fuzzy Output Area")
    ax2.axvline(crisp_rate, color="#DC2626", linestyle="--", linewidth=2.5, label=f"COG y* = {crisp_rate:.2f}%")
    ax2.set_xlim(10, 100)
    ax2.set_ylim(-0.05, 1.05)
    ax2.set_xlabel("Value Retention Rate (%)", fontsize=10, fontweight="bold")
    ax2.set_ylabel("Membership mu(y)", fontsize=10, fontweight="bold")
    ax2.set_title(f"COG Defuzzification -> {predicted_price:,.0f} VND", fontsize=11, fontweight="bold", color="#15803D")
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.legend(loc="upper right", fontsize=8.5)

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches="tight")
    plt.close(fig)

    return {
        "predicted_price": predicted_price,
        "crisp_rate": crisp_rate,
        "active_rules": len(active_rules),
        "runtime_ms": elapsed_ms,
    }


def run_benchmark(engine: MamdaniInferenceEngine, dataset_path: str, save_path: str) -> None:
    """Đọc file benchmark_dataset, đánh giá MAE/MAPE và xuất biểu đồ so sánh."""
    items: List[dict] = []
    with open(dataset_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            items.append({
                "name": parts[0].strip(),
                "base": float(parts[1]),
                "age": float(parts[2]),
                "cond": float(parts[3]),
                "perf": float(parts[4]),
                "war": float(parts[5]),
                "market": float(parts[6]),
            })

    names, market_prices, ai_prices = [], [], []
    total_ae, total_ape = 0.0, 0.0

    print("\n=== BENCHMARK 10 GIAO DỊCH THỰC TẾ (CHỢ TỐT / VOZ F68) ===")
    for idx, item in enumerate(items, 1):
        raw_in = {
            "age": item["age"],
            "condition": item["cond"],
            "performance": item["perf"],
            "warranty": item["war"],
        }
        rate, _, _, _ = engine.infer(raw_in)
        pred = round((rate / 100.0) * item["base"], -4)
        diff = abs(pred - item["market"])
        ape = (diff / item["market"]) * 100.0

        total_ae += diff
        total_ape += ape
        names.append(item["name"])
        market_prices.append(item["market"] / 1e6)
        ai_prices.append(pred / 1e6)

        print(f"{idx:2d}. {item['name']:<24} | Market: {item['market']:>10,.0f} | AI: {pred:>10,.0f} | Err: {ape:>5.2f}%")

    mae = total_ae / len(items)
    mape = total_ape / len(items)
    print(f"-> MAE: {mae:,.0f} VND | MAPE: {mape:.2f}%")

    # Vẽ biểu đồ cột đối chiếu Giá thị trường vs Giá AI
    fig, ax = plt.subplots(figsize=(12, 5))
    x = list(range(len(names)))
    width = 0.36

    ax.bar([i - width / 2 for i in x], market_prices, width, label="Market Price (Cho Tot / VOZ)", color="#475569")
    ax.bar([i + width / 2 for i in x], ai_prices, width, label="AI Fuzzy Prediction", color="#1D4ED8")

    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=28, ha="right", fontsize=9)
    ax.set_ylabel("Price (Million VND)", fontsize=10, fontweight="bold")
    ax.set_title(f"Market Price vs. AI Prediction (MAE = {mae:,.0f} VND | MAPE = {mape:.2f}%)", fontsize=12, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.4, axis="y")
    ax.legend()

    plt.tight_layout()
    plt.savefig(save_path, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    engine = build_knowledge_base()
    print(f"Initialized Fuzzy Engine with {len(engine.rules)} IF-THEN rules.")

    # 1. Xuất biểu đồ tất cả hàm liên thuộc
    plot_all_membership_functions(engine, os.path.join(current_dir, "membership_functions.png"))

    # 2. Chạy & xuất biểu đồ cho 4 case điển hình
    cases = [
        ("case_cpu_i5_10400f.png", "CPU Intel Core i5-10400F", 3600000, 2.2, 9.0, 6.5, 0.0, 1900000),
        ("case_rtx_3060_miner.png", "VGA RTX 3060 12GB (Miner)", 9500000, 2.8, 3.2, 7.5, 0.0, 3600000),
        ("case_ram_16gb_likenew.png", "RAM Kingston Fury 16GB", 1100000, 0.3, 9.8, 6.0, 32.0, 880000),
        ("case_gtx_750ti_old.png", "VGA GTX 750Ti 2GB (Old)", 3200000, 4.5, 6.0, 3.0, 0.0, 600000),
    ]

    print("\n=== 4 CASE STUDIES ===")
    for fname, title, base, age, cond, perf, war, market in cases:
        res = evaluate_and_plot_case(
            engine, title, base, age, cond, perf, war, os.path.join(current_dir, fname)
        )
        err = abs(res["predicted_price"] - market) / market * 100.0
        print(
            f"- {title}: rate={res['crisp_rate']:.2f}%, pred={res['predicted_price']:,.0f} VND, "
            f"market={market:,.0f} VND, err={err:.2f}%, runtime={res['runtime_ms']:.2f}ms"
        )

    # 3. Chạy benchmark 10 mẫu & xuất biểu đồ tổng hợp
    run_benchmark(
        engine,
        os.path.join(current_dir, "benchmark_dataset"),
        os.path.join(current_dir, "benchmark_comparison.png"),
    )


if __name__ == "__main__":
    main()
