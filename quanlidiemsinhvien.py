import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 9.0, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ": [8.0, 8.5, 6.0, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df.index = df.index + 1

# 2. Tính điểm tổng kết và xếp loại
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] +
    0.3 * df["Giữa kỳ"] +
    0.5 * df["Cuối kỳ"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 3. Thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat}/{len(df)}")
with col2:
    st.write(f"**Cao nhất:** {sv_max['Họ và tên']} ({sv_max['Tổng kết']})")
    st.write(f"**Thấp nhất:** {sv_min['Họ và tên']} ({sv_min['Tổng kết']})")

# 4. Danh sách xổ xuống (Selectbox)
st.subheader("3. Tra cứu điểm sinh viên")
chon_sv = st.selectbox("Chọn sinh viên để xem chi tiết:", df["Họ và tên"])
thong_tin = df[df["Họ và tên"] == chon_sv].iloc[0]

st.write(f"- **Chuyên cần:** {thong_tin['Chuyên cần']}")
st.write(f"- **Giữa kỳ:** {thong_tin['Giữa kỳ']}")
st.write(f"- **Cuối kỳ:** {thong_tin['Cuối kỳ']}")
st.write(f"- **Điểm tổng kết:** {thong_tin['Tổng kết']}")
st.write(f"- **Xếp loại:** {thong_tin['Xếp loại']}")

# 5. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#5DA5FA")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
plt.gca().invert_yaxis()
st.pyplot(fig)

# Thông tin người tạo ở cuối trang
st.markdown("---")
st.caption("Người thực hiện: Lê Văn Kỳ Anh | MSSV: [082308004855]")
