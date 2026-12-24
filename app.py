
# QUẢN LÝ ĐIỂM SINH VIÊN - STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 1. Tạo dữ liệu sinh viên
data = {
    'Họ tên': [
        'Nguyễn Văn An',
        'Trần Thị Bình',
        'Lê Văn Cường',
        'Phạm Thị Dung',
        'Hoàng Văn Đức',
        'Vũ Thị Hoa',
        'Đặng Văn Hùng',
        'Bùi Thị Lan',
        'Đỗ Văn Minh',
        'Nguyễn Thị Mai'
    ],
    'Chuyên cần': [9, 8, 10, 7, 8, 9, 7, 10, 8, 9],
    'Giữa kỳ': [8, 7, 9, 8, 7, 8, 6, 9, 8, 7],
    'Cuối kỳ': [9, 8, 8, 7, 9, 8, 7, 9, 8, 10]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tổng kết'] = (
    0.2 * df['Chuyên cần']
    + 0.3 * df['Giữa kỳ']
    + 0.5 * df['Cuối kỳ']
)

# 3. Xếp loại sinh viên
df['Xếp loại'] = df['Tổng kết'].apply(
    lambda x: 'Giỏi' if x >= 8.5
    else 'Khá' if x >= 7
    else 'Trung bình' if x >= 5
    else 'Yếu'
)

# 4. Tiêu đề ứng dụng
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.markdown("---")

# 5. Hiển thị bảng điểm
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 6. Thống kê điểm
st.subheader("📊 Thống kê kết quả học tập")

diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_max['Tổng kết'])
col3.metric("Điểm thấp nhất", sv_min['Tổng kết'])
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("🏆 Sinh viên có điểm cao nhất:",
         sv_max['Họ tên'])

st.write("📌 Sinh viên có điểm thấp nhất:",
         sv_min['Họ tên'])

# 7. Chọn sinh viên bằng Selectbox
st.subheader("🔎 Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df['Họ tên']
)

sv = df[df['Họ tên'] == ten_sv].iloc[0]

# 8. Hiển thị điểm chi tiết
st.write("### Thông tin điểm của:", ten_sv)

c1, c2, c3 = st.columns(3)

c1.metric("Chuyên cần", sv['Chuyên cần'])
c2.metric("Giữa kỳ", sv['Giữa kỳ'])
c3.metric("Cuối kỳ", sv['Cuối kỳ'])

c4, c5 = st.columns(2)

c4.metric("Điểm tổng kết", round(sv['Tổng kết'], 2))
c5.metric("Xếp loại", sv['Xếp loại'])

# 9. Biểu đồ cột điểm tổng kết
st.subheader("📈 Biểu đồ điểm tổng kết của 10 sinh viên")

chart_data = df.set_index('Họ tên')['Tổng kết']

st.bar_chart(chart_data, height=400)

# 10. Thông tin người tạo ứng dụng
st.markdown("---")

st.markdown(
    """
    <div style="text-align: center; color: gray;
                font-size: 12px;">
        Người tạo: Cao Việt Thắng |
        MSSV: 044208009380
    </div>
    """,
    unsafe_allow_html=True
)
