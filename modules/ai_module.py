# -*- coding: utf-8 -*-
"""
Created on Tue Apr  7 00:48:31 2026

@author: Admin
"""

from openai import OpenAI
import os
import streamlit as st
from dotenv import load_dotenv


load_dotenv()



openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) or st.secrets.get("OPENAI_API_KEY")

# def generate_problem(level, topic):
#     prompt = f"Tạo một bài toán Hình học không gian lớp 8, mức độ {level}, chủ đề {topic}, kèm gợi ý giải."
    
#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         messages=[{"role": "user", "content": prompt}]
#     )
#     return response.choices[0].message.content



# ai_module.py
from openai import OpenAI
import os
import streamlit as st
from dotenv import load_dotenv


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) or st.secrets.get("OPENAI_API_KEY")
# Khởi tạo client OpenAI

# Sinh bài toán
def generate_problem(level, topic):
    prompt = f"""
Tạo một bài toán Hình học không gian lớp 8, mức độ {level}, chủ đề {topic}.

YÊU CẦU TRÌNH BÀY:
- Viết rõ ràng, phù hợp học sinh THCS.
- TẤT CẢ công thức toán phải viết dưới dạng LaTeX.
- Công thức phải đặt trong $$...$$ để hiển thị đẹp.

Ví dụ:
$$V = \\frac{{1}}{{3}} S_{{đáy}} \\cdot h$$

Không giải bài, chỉ đưa ra đề bài.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Gợi ý bài giải
def generate_hint(problem_text):
    prompt = f"""
Đưa ra gợi ý cho bài toán sau:

{problem_text}

YÊU CẦU BẮT BUỘC:
1. Gợi ý ngắn gọn, không giải toàn bộ.
2. MỖI công thức toán phải đặt trên một dòng riêng.
3. MỌI công thức phải nằm trong $$...$$.
4. KHÔNG viết công thức chung với chữ.

VÍ DỤ:
Ta có công thức tính thể tích:

$$V = \\frac{{1}}{{3}} S_{{đáy}} \\cdot h$$

Thay số nếu cần:

$$V = \\frac{{1}}{{3}} \\cdot 12 \\cdot 6 = 24$$
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Đáp án
def generate_answer(problem_text):
    prompt = f"""
Giải bài toán sau và chỉ đưa ra ĐÁP ÁN CUỐI:

{problem_text}

YÊU CẦU BẮT BUỘC:
1. Chỉ đưa ra kết quả cuối cùng.
2. Nếu có biểu thức toán, bắt buộc viết trên một dòng riêng.
3. MỌI công thức phải nằm trong $$...$$.
4. KHÔNG trộn chữ + công thức.

VÍ DỤ:
$$V = 24$$
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Giải chi tiết
def generate_solution(problem_text):
    prompt = f"""
Giải chi tiết bài toán sau:

{problem_text}

YÊU CẦU BẮT BUỘC:
1. Trình bày từng bước rõ ràng.
2. MỖI công thức toán phải đặt trên một dòng riêng.
3. MỖI công thức phải nằm trong $$...$$ (KHÔNG viết inline).
4. KHÔNG viết công thức chung với chữ.

VÍ DỤ ĐÚNG:
Ta có công thức tính thể tích:

$$V = \\frac{{1}}{{3}} S_{{đáy}} \\cdot h$$

Thay số:

$$V = \\frac{{1}}{{3}} \\cdot 12 \\cdot 6 = 24$$

VÍ DỤ SAI (KHÔNG ĐƯỢC VIẾT):
V = 1/3 * S_day * h

Nếu không tuân thủ định dạng LaTeX $$...$$ thì câu trả lời bị coi là sai.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Trợ lý AI chat
def ask_ai(question):
    prompt = f"""Học sinh hỏi: {question}\nHãy trả lời ngắn gọn, dễ hiểu. Trình bày công thức toán dưới dạng LaTeX (ví dụ: $$V = \\frac{{1}}{{3}}Sh$$).
    """
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content