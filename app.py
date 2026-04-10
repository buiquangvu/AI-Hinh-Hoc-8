# -*- coding: utf-8 -*-
"""
Created on Tue Mar 31 10:25:46 2026

@author: Admin
"""

# app.py
import streamlit as st
from modules import geogebra_module, ai_module  # Giả sử bạn có module riêng

st.set_page_config(page_title="Học Hình học không gian 8 với AI", layout="wide")

st.title("Hệ thống hỗ trợ dạy học Hình học không gian lớp 8 ứng dụng AI")

# --- Tab chính ---
tabs = st.tabs(["Trực quan hóa", "Sinh bài tập", "Trợ lý AI"])

# -------------------
# Tab 1: Trực quan hóa
# -------------------
with tabs[0]:
    st.header("Trực quan hóa hình học 3D")
    st.write("Xoay, cắt, phóng to, thu nhỏ các hình khối không gian.")

    # Subtab con
    subtabs = st.tabs(["Hình chóp tam giác đều", "Hình chóp tứ giác đều", "Nhập hình từ link"])

    with subtabs[0]:
        st.subheader("Hình chóp tam giác đều")
     
        ggb_url = "https://www.geogebra.org/3d/cpzgqwja"  # link Geobra hình chóp tam giác đều
        geogebra_module.show_geogebra(ggb_url)


    with subtabs[1]:
        st.subheader("Hình chóp tứ giác đều")
        ggb_url = "https://www.geogebra.org/calculator/cznqypqj"  # link Geobra hình chóp tứ giác đều
        geogebra_module.show_geogebra(ggb_url)

    with subtabs[2]:
        st.subheader("Nhập hình từ link GeoGebra")
        user_link = st.text_input("Nhập URL GeoGebra:", "")
        if user_link:
            geogebra_module.show_geogebra(user_link)




# with tabs[1]:
#     st.header("Sinh bài tập Hình học không gian lớp 8")
#     level = st.selectbox("Chọn mức độ", ["Nhận biết", "Thông hiểu", "Vận dụng"])
#     topic = st.selectbox("Chọn chủ đề", ["Hình chóp tam giác đều", "Hình chóp tứ giác đều"])
#     if st.button("Sinh bài tập"):
#         problem_text = ai_module.generate_problem(level, topic)
#         st.markdown(f"**Bài tập:**\n{problem_text}")


# -------------------
# Tab 2: Sinh bài tập
# -------------------
# with tabs[1]:
#     st.header("Sinh bài tập Hình học không gian lớp 8")

#     topic_options = {
#         "Hình chóp tam giác đều": "https://www.geogebra.org/3d/cpzgqwja",
#         "Hình chóp tứ giác đều": "https://www.geogebra.org/calculator/cznqypqj"

#     }

#     topic = st.selectbox("Chọn chủ đề hình học", list(topic_options.keys()))
#     level = st.selectbox("Chọn mức độ", ["Nhận biết", "Thông hiểu", "Vận dụng"])

#     st.markdown("**Xem hình trực quan hóa trước khi làm bài:**")
#     geogebra_module.show_geogebra(topic_options[topic])

#     if st.button("Sinh bài tập"):
#         problem_text = ai_module.generate_problem(level, topic)
#         st.markdown(f"**Bài tập:**\n{problem_text}")

#         st.subheader("Tính năng hỗ trợ:")
#         col1, col2, col3 = st.columns(3)

#         with col1:
#             if st.button("Gợi ý bài giải"):
#                 hint_text = ai_module.generate_hint(problem_text)
#                 st.markdown(f"**Gợi ý:**\n{hint_text}")

#         with col2:
#             if st.button("Đáp án"):
#                 answer_text = ai_module.generate_answer(problem_text)
#                 st.markdown(f"**Đáp án:**\n{answer_text}")

#         with col3:
#             if st.button("Giải chi tiết"):
#                 solution_text = ai_module.generate_solution(problem_text)
#                 st.markdown(f"**Giải chi tiết:**\n{solution_text}")




with tabs[1]:
    st.header("Sinh bài tập Hình học không gian lớp 8")

    # =========================
    # KHỞI TẠO SESSION STATE
    # =========================
    if "problem" not in st.session_state:
        st.session_state.problem = None

    if "show_hint" not in st.session_state:
        st.session_state.show_hint = False

    if "show_answer" not in st.session_state:
        st.session_state.show_answer = False

    if "show_solution" not in st.session_state:
        st.session_state.show_solution = False

    # =========================
    # CHỌN CHỦ ĐỀ
    # =========================
    topic_options = {
       "Hình chóp tam giác đều": "https://www.geogebra.org/3d/cpzgqwja",
       "Hình chóp tứ giác đều": "https://www.geogebra.org/calculator/cznqypqj"
    }

    topic = st.selectbox("Chọn chủ đề hình học", list(topic_options.keys()))
    level = st.selectbox("Chọn mức độ", ["Nhận biết", "Thông hiểu", "Vận dụng"])

    # =========================
    # HIỂN THỊ HÌNH
    # =========================
    st.markdown("**Xem hình trực quan hóa trước khi làm bài:**")
    geogebra_module.show_geogebra(topic_options[topic])

    # =========================
    # SINH BÀI TẬP
    # =========================
    if st.button("Sinh bài tập"):
        st.session_state.problem = ai_module.generate_problem(level, topic)

        # Reset trạng thái
        st.session_state.show_hint = False
        st.session_state.show_answer = False
        st.session_state.show_solution = False

    # =========================
    # HIỂN THỊ BÀI TẬP
    # =========================
    if st.session_state.problem:
 #       st.markdown(f"### 📝 Bài tập")
       # st.write(st.session_state.problem)
        st.markdown(st.session_state.problem)

        st.subheader("Tính năng hỗ trợ")

        col1, col2, col3 = st.columns(3)

        # -------------------------
        # NÚT GỢI Ý
        # -------------------------
        with col1:
            if st.button("Gợi ý"):
                st.info("💡 Gợi ý:")
                st.session_state.show_hint = True

        # -------------------------
        # NÚT ĐÁP ÁN
        # -------------------------
        with col2:
            if st.button("Đáp án"):
                st.session_state.show_answer = True

        # -------------------------
        # NÚT GIẢI CHI TIẾT
        # -------------------------
        with col3:
            if st.button("Giải chi tiết"):
                st.session_state.show_solution = True

        # =========================
        # HIỂN THỊ KẾT QUẢ
        # =========================
        if st.session_state.show_hint:
            hint = ai_module.generate_hint(st.session_state.problem)
            st.info(f"💡 Gợi ý:\n{hint}")

        if st.session_state.show_answer:
            answer = ai_module.generate_answer(st.session_state.problem)
            st.success(f"✅ Đáp án:\n{answer}")

        if st.session_state.show_solution:
            solution = ai_module.generate_solution(st.session_state.problem)
            st.warning(f"📘 Giải chi tiết:\n{solution}")

# -------------------
# Tab 3: Trợ lý AI
# -------------------
with tabs[2]:
    st.header("Trợ lý AI")
    st.write("Bạn có thể hỏi về bài tập, khái niệm hoặc yêu cầu giải thích các bước.")

    user_question = st.text_input("Nhập câu hỏi của bạn:", "")

    if st.button("Gửi câu hỏi"):
        if user_question:
            answer = ai_module.ask_ai(user_question)
            st.markdown(f"**Trợ lý AI trả lời:**\n{answer}")