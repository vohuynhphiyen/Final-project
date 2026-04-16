import pandas as pd
import matplotlib.pyplot as plt

# Đọc file Excel
file_path = "collocation_dataset.xlsx"
df = pd.read_excel(file_path)

# Lấy cột đánh giá
google_eval = df["Human evaluation (Google Translate)"]
deepl_eval = df["Human evaluation (DeepL)"]

# Đếm số lượng
google_counts = google_eval.value_counts()
deepl_counts = deepl_eval.value_counts()

# Đảm bảo đủ 3 loại
categories = ["Correct", "Unnatural", "Wrong"]

google_counts = google_counts.reindex(categories, fill_value=0)
deepl_counts = deepl_counts.reindex(categories, fill_value=0)

# Tính %
google_percent = google_counts / google_counts.sum() * 100
deepl_percent = deepl_counts / deepl_counts.sum() * 100

print("Google (%)")
print(google_percent)

print("\nDeepL (%)")
print(deepl_percent)


# ===== FIGURE 1 =====
x = range(len(categories))

plt.figure()

plt.bar(x, google_percent, width=0.4, label="Google")
plt.bar([i + 0.4 for i in x], deepl_percent, width=0.4, label="DeepL")

plt.xticks([i + 0.2 for i in x], categories)
plt.xlabel("Evaluation Type")
plt.ylabel("Percentage (%)")
plt.title("Human Evaluation Comparison")
plt.legend()

plt.savefig("Figure_1.png", dpi=300)
plt.close()


# ===== FIGURE 2 (DIFFERENCE - CÓ MÀU) =====
difference = deepl_percent - google_percent

colors = ['green' if v > 0 else 'red' for v in difference]

plt.figure()

plt.bar(categories, difference, color=colors)

plt.axhline(0)

plt.xlabel("Evaluation Type")
plt.ylabel("Percentage Difference (%)")
plt.title("Difference between DeepL and Google (DeepL - Google)")

# Hiển thị số trên cột
for i, v in enumerate(difference):
    plt.text(i, v, f"{v:.1f}%", ha='center',
             va='bottom' if v >= 0 else 'top')

plt.savefig("Figure_2.png", dpi=300)
plt.close()