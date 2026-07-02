import streamlit as st
import pandas as pd

# تنظیمات ظاهری صفحه
st.set_page_config(page_title="مدیریت استندها", layout="wide", page_icon="📊")

# اضافه کردن استایل برای راست‌چین کردن سایت (مخصوص زبان فارسی)
st.markdown("""
    <style>
    * {
        direction: rtl;
        text-align: right;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📊 داشبورد وضعیت استندهای تبلیغاتی")
st.write("این پنل برای مدیریت یکپارچه بیلبوردها و جلوگیری از تداخل کاری بازاریاب‌ها طراحی شده است.")

# لینک گوگل شیت شما
SHEET_URL = "https://docs.google.com/spreadsheets/d/1wPHgNt59qs6CbNIY5nAbnv1sMgU2ap1BEg2W_j9IuMc/export?format=csv"

@st.cache_data(ttl=60) # بروزرسانی هر ۶۰ ثانیه
def load_data():
    # خواندن اطلاعات و تنظیم نوع ستون شماره استند به صورت متن
    data = pd.read_csv(SHEET_URL, dtype={'شماره استند': str})
    return data

try:
    df = load_data()
    
    # --- بخش فیلترها و جستجو ---
    st.subheader("🔍 جستجو و فیلتر وضعیت")
    
    # تقسیم صفحه به دو ستون برای زیبایی بیشتر
    col1, col2 = st.columns(2)
    
    with col1:
        # ساخت یک منوی کشویی برای انتخاب وضعیت (آزاد، اجاره، رزرو)
        status_options = ["همه وضعیت‌ها"] + list(df['وضعیت استند'].dropna().unique())
        selected_status = st.selectbox("فیلتر بر اساس وضعیت:", status_options)
        
    with col2:
        # ساخت کادر جستجوی شماره استند
        search_stand = st.text_input("جستجوی شماره استند (مثلاً 126):")
        
    # اعمال فیلترها روی جدول
    filtered_df = df.copy()
    
    if selected_status != "همه وضعیت‌ها":
        filtered_df = filtered_df[filtered_df['وضعیت استند'] == selected_status]
        
    if search_stand:
        filtered_df = filtered_df[filtered_df['شماره استند'].astype(str).str.contains(search_stand, na=False)]
    
    # نمایش تعداد نتایج پیدا شده
    st.info(f"تعداد استندهای پیدا شده: {len(filtered_df)}")
    
    # نمایش جدول نهایی به کاربران (مخفی کردن شماره ردیف‌های پیش‌فرض)
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    
except Exception as e:
    st.error("خطا در خواندن اطلاعات. لطفاً وضعیت فایل را بررسی کنید.")