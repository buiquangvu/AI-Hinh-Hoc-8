# -*- coding: utf-8 -*-
"""
Created on Tue Apr  7 00:50:39 2026

@author: Admin
"""

from openai import OpenAI
import os
import streamlit as st
from dotenv import load_dotenv


load_dotenv()

# modules/chat_module.py

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) or st.secrets.get("OPENAI_API_KEY")

def ask_ai(question):
    """
    Trả lời câu hỏi của học sinh
    """
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content