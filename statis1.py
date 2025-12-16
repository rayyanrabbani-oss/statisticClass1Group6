import os
import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
import base64
from PIL import Image
import io

# Fungsi untuk encode gambar ke base64
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Survey Analysis Web App",
    layout="wide"
)

# =========================================================
# SIDEBAR – LANGUAGE & MENU
# =========================================================
language = st.sidebar.radio(
    " Language / Bahasa",
    ["Indonesia", "English"]
)

menu = st.sidebar.radio(
    " Menu",
    ["About Application", "Team Profile", "Data Analysis"]
)

# =========================================================
# TEXT VARIABLES BASED ON LANGUAGE
# =========================================================
if language == "Indonesia":
    app_title = "Aplikasi Analisis Data Survei"
    upload_label = "Unggah file Excel"
    desc_title = "Analisis Deskriptif"
    assoc_title = "Analisis Asosiasi Dua Variabel"
    var_select_label = "Pilih variabel numerik"
    x_label = "Variabel X"
    y_label = "Variabel Y"
    method_label = "Metode Korelasi"
    interpretation_label = "Interpretasi Korelasi"
else:
    app_title = "Survey Data Analysis Application"
    upload_label = "Upload Excel File"
    desc_title = "Descriptive Analysis"
    assoc_title = "Two-Variable Association Analysis"
    var_select_label = "Select numeric variables"
    x_label = "Variable X"
    y_label = "Variable Y"
    method_label = "Correlation Method"
    interpretation_label = "Correlation Interpretation"

# =========================================================
# MAIN TITLE
# =========================================================
st.title(app_title)

# =========================================================
# MENU SELECTION
# =========================================================

# MENU 1: ABOUT APPLICATION
if menu == "About Application":
    if language == "Indonesia":
        st.header("Tentang Aplikasi")
        st.write("""
Aplikasi ini dikembangkan sebagai *Web Application berbasis Streamlit*
untuk mendukung pembelajaran *Aljabar Linear dan Analisis Data*.

### Fungsi Utama:
- Analisis data survei berbasis Excel
- Analisis statistik deskriptif
- Analisis hubungan dua variabel (Pearson & Spearman)
- Implementasi konsep matriks dan korelasi

Aplikasi ini dirancang sebagai proyek akademik dan dapat diakses secara online
melalui *Streamlit Community Cloud*.
""")
    else:
        st.header("About This Application")
        st.write("""
This web application is developed using *Streamlit* to support learning in
*Linear Algebra and Data Analysis*.

### Main Features:
- Excel-based survey data analysis
- Descriptive statistical analysis
- Two-variable association analysis (Pearson & Spearman)
- Practical implementation of matrix and correlation concepts

This application is an academic project and is deployed using
*Streamlit Community Cloud*.
""")

# MENU 2: TEAM PROFILE
elif menu == "Team Profile":
    if language == "Indonesia":
        st.header("Profil Tim")
        
        # Rayyan Hasan Rabbani
        col1, col2 = st.columns([1, 2])
        with col1:
            # Gunakan placeholder saja untuk sekarang
            st.image("Rayyan.jpg", width=150)
        
        with col2:
            st.subheader("Rayyan Hasan Rabbani")
            st.write("""
*SID:* 004202400122  

*Kontribusi:*  
- Membuat Aplikasi

""")

        st.markdown("---")
        
        # Muhammad Nurul Falah
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("Falah.jpg", width=150)
        
        with col2:
            st.subheader("Muhammad Nurul Falah")
            st.write("""
*SID:* 004202400098  

*Kontribusi:*  
- Membuat Aplikasi
  
""")

        st.markdown("---")
        
        # Tobias Dashiel Hapsoro
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("Tobias.jpg", width=150)
        
        with col2:
            st.subheader("Tobias Dashiel Hapsoro")
            st.write("""
*SID:* 004202400077  

*Kontribusi:*  
- Membuat Aplikasi 
 
""")
    
    else:
        st.header("Team Profile")
        
        # Rayyan Hasan Rabbani
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("Rayyan.jpg", width=150)
        
        with col2:
            st.subheader("Rayyan Hasan Rabbani")
            st.write("""
*SID:* 004202400122  

*Contributions:*  
- Making App   
  
""")

        st.markdown("---")
        
        # Muhammad Nurul Falah
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("Falah.jpg", width=150)
        
        with col2:
            st.subheader("Muhammad Nurul Falah")
            st.write("""
*SID:* 004202400098  

*Contributions:*  
- Making App  
 
""")

        st.markdown("---")
        
        # Tobias Dashiel Hapsoro
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("Tobias.jpg", width=150)
        
        with col2:
            st.subheader("Tobias Dashiel Hapsoro")
            st.write("""
*SID:* 004202400077 

*Contributions:*  
- Making App
""")

# MENU 3: DATA ANALYSIS
elif menu == "Data Analysis":
    uploaded_file = st.file_uploader(upload_label, type=["xlsx", "xls"])

    if uploaded_file is None:
        if language == "Indonesia":
            st.info("Silakan unggah file Excel untuk memulai analisis.")
        else:
            st.info("Please upload an Excel file to begin the analysis.")
    else:
        df = pd.read_excel(uploaded_file)

        st.subheader("Dataset")
        st.dataframe(df, use_container_width=True)

        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

        # ---------------- DESCRIPTIVE ANALYSIS ----------------
        st.markdown("---")
        st.subheader(desc_title)

        if not numeric_cols:
            if language == "Indonesia":
                st.warning("Tidak ditemukan variabel numerik.")
            else:
                st.warning("No numeric variables found.")
        else:
            selected_vars = st.multiselect(
                var_select_label,
                numeric_cols,
                default=numeric_cols
            )

            if selected_vars:
                st.dataframe(df[selected_vars].describe().T)

        # ---------------- ASSOCIATION ANALYSIS ----------------
        st.markdown("---")
        st.subheader(assoc_title)

        if numeric_cols:
            col1, col2 = st.columns(2)
            with col1:
                x_var = st.selectbox(x_label, numeric_cols)
            with col2:
                y_var = st.selectbox(y_label, numeric_cols)

            method = st.radio(method_label, ["Pearson", "Spearman"])

            if x_var and y_var:
                x = df[x_var].dropna()
                y = df[y_var].dropna()

                if method == "Pearson":
                    corr, p_value = pearsonr(x, y)
                else:
                    corr, p_value = spearmanr(x, y)

                st.markdown("### Result")
                st.write("*Method:*", method)
                st.write("*Correlation Coefficient:*", round(corr, 4))
                st.write("*P-value:*", round(p_value, 4))

                st.markdown(f"### {interpretation_label}")

                if abs(corr) < 0.2:
                    strength = "Very weak / Sangat lemah"
                elif abs(corr) < 0.4:
                    strength = "Weak / Lemah"
                elif abs(corr) < 0.6:
                    strength = "Moderate / Sedang"
                elif abs(corr) < 0.8:
                    strength = "Strong / Kuat"
                else:
                    strength = "Very strong / Sangat kuat"

                st.write("*Strength:*", strength)
                st.write("*Direction:*", "Positive" if corr > 0 else "Negative")