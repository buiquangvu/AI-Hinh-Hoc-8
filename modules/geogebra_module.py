# -*- coding: utf-8 -*-
"""
Created on Tue Apr  7 00:49:41 2026

@author: Admin
"""

# modules/geogebra_module.py
# geogebra_module.py
import streamlit as st



def show_geogebra(ggb_url: str):
    """
    Nhúng GeoGebra iframe vào Streamlit.
    """
    if ggb_url:
        iframe_code = f"""
        <iframe src="{ggb_url}" width="1200" height="600" style="border:1px solid #ccc;"></iframe>
        """
        st.components.v1.html(iframe_code, width=1500, height=650)

        

# def show_geogebra(ggb_url):
#     """
#     Nhúng GeoGebra 3D vào Streamlit bằng iframe.
#     ggb_url: link đến mô hình GeoGebra
#     """
#     st.components.v1.iframe(src=ggb_url, width=1200, height=600)
    
    
    
        
# def show_geogebra(ggb_embed_url):
#     iframe_code = f"""
#     <iframe src="{ggb_embed_url}" width="800" height="600" style="border:1px solid #ccc;"></iframe>
#     """
#     st.components.v1.html(iframe_code, height=650)