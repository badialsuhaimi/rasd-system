import streamlit as st
import pandas as pd
import time
import random
from core.detector import ThreatDetector
from core.database import AlertLog

# 1. إعدادات الصفحة والألوان العامة (مستوحاة من الواجهة المرفقة)
st.set_page_config(
    page_title="منصة المراقبة الموحدة | رصد",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تخصيص الألوان وتقوية تباين الأرقام لتبدو واضحة جداً باللون الأسود الداكن
st.markdown("""
    <style>
        .main { background-color: #f8f9fa; }
        h1, h2, h3 { color: #0f5132; }
        
        /* تنسيق البطاقات الأربعة واستهداف الأرقام والنصوص بداخلها */
        div[data-testid="stMetric"] { 
            background-color: #ffffff !important; 
            padding: 15px; 
            border-radius: 10px; 
            border: 1px solid #e0e0e0; 
        }
        /* تحويل لون الرقم (Value) إلى الأسود الداكن وعريض */
        div[data-testid="stMetricValue"] { 
            color: #111111 !important; 
            font-weight: bold !important;
        }
        /* تحويل لون اسم المؤشر (Label) إلى لون داكن واضح */
        div[data-testid="stMetricLabel"] { 
            color: #333333 !important; 
            font-weight: 500 !important;
        }
        
        div[data-testid="stSidebar"] { background-color: #f1f3f5; }
    </style>
""", unsafe_allow_html=True)

# تهيئة محركات النظام
detector = ThreatDetector()
db = AlertLog()

# 2. قاعدة بيانات المناطق الإدارية الـ 13 وتوزيع الكاميرات الافتراضي (مطابق للصورة)
REGIONS_DATA = {
    "منطقة الرياض": {"cameras": 287, "provinces": 4, "status": "Warning", "alerts": 3},
    "المنطقة الشرقية": {"cameras": 224, "provinces": 3, "status": "Critical", "alerts": 5},
    "منطقة مكة المكرمة": {"cameras": 198, "provinces": 3, "status": "Warning", "alerts": 2},
    "منطقة المدينة المنورة": {"cameras": 142, "provinces": 3, "status": "Healthy", "alerts": 0},
    "منطقة القصيم": {"cameras": 118, "provinces": 3, "status": "Warning", "alerts": 4},
    "منطقة حائل": {"cameras": 86, "provinces": 2, "status": "Healthy", "alerts": 0},
    "منطقة تبوك": {"cameras": 95, "provinces": 3, "status": "Healthy", "alerts": 1},
    "منطقة الحدود الشمالية": {"cameras": 62, "provinces": 2, "status": "Healthy", "alerts": 0},
    "منطقة الجوف": {"cameras": 72, "provinces": 2, "status": "Warning", "alerts": 2},
    "منطقة نجران": {"cameras": 78, "provinces": 2, "status": "Healthy", "alerts": 1},
    "منطقة جازان": {"cameras": 89, "provinces": 3, "status": "Critical", "alerts": 6},
    "منطقة عسير": {"cameras": 118, "provinces": 3, "status": "Healthy", "alerts": 1},
    "منطقة الباحة": {"cameras": 78, "provinces": 2, "status": "Healthy", "alerts": 0}
}

## --- القائمة الجانبية (Sidebar): التحكم وفلترة المناطق ---
st.sidebar.title("📌 المناطق الإدارية")
st.sidebar.caption("المملكة العربية السعودية — 13 منطقة")
st.sidebar.write("---")

# تفعيل أو تعطيل التحديث الفوري
monitoring_active = st.sidebar.toggle("تفعيل التحديث الفوري للنظام", value=True)
scan_interval = st.sidebar.slider("معدل التحديث (ثواني)", 1, 10, 5)

st.sidebar.write("---")
st.sidebar.markdown("**📊 فحص الحالة السريعة:**")

# عرض قائمة جانبية ذكية ملونة حسب حالة المنطقة الإدارية
for region, info in REGIONS_DATA.items():
    if info["status"] == "Critical":
        icon = "🔴"
    elif info["status"] == "Warning":
        icon = "🟠"
    else:
        icon = "🟢"
    st.sidebar.text(f"{icon} {region} ({info['cameras']} كاميرا)")


## --- لوحة التحكم الرئيسية (Main Dashboard) ---

# الهيدر الرئيسي للمنصة (حسب رغبتك)
st.title("🟢 منصة المراقبة الموحدة")
st.markdown("### **رصد - نظام مركزي لمراقبة حالة الكاميرات واكتشاف التهديدات**")
st.caption("نظام ذكي متكامل لإدارة وتحليل الأجهزة الأمنية ونقاط الـ IoT في كافة المحافظات")
st.write("---")

# آلية التحديث المستمر دون تجميد
if monitoring_active:
    time.sleep(0.1)
    st.fragment(lambda: None)()

# فحص عشوائي لحظي لمحاكاة تدفق البيانات الفوري للتهديدات
current_detected_alerts = random.randint(15, 30)
active_connections = random.randint(1200, 1260)
connection_rate = round((active_connections / 1847) * 100, 1)

# 3. قسم المؤشرات العلوية الأربعة الرئيسي (نفس تصميم المربعات بالصورة)
kpi_cols = st.columns(4)

with kpi_cols[0]:
    st.metric(label="📊 إجمالي الكاميرات", value="1,847", delta="13 منطقة - 85 محافظة")

with kpi_cols[1]:
    st.metric(label="⚡ نشطة الآن", value=f"{active_connections:,}", delta=f"{connection_rate}% معدل الاتصال")

with kpi_cols[2]:
    st.metric(label="🏢 فروع مغطاة", value="184", delta="في 85 محافظة")

with kpi_cols[3]:
    st.metric(label="🚨 تنبيهات اليوم", value=f"{current_detected_alerts}", delta="حالات تحتاج تدخلاً", delta_color="inverse")


st.write("---")

# 4. محاكاة خريطة توزيع النقاط الجغرافية (توليد خريطة هيكلية بسيطة للمناطق)
st.subheader("🗺️ التوزيع الجغرافي وخريطة المعطيات")
map_data = pd.DataFrame(
    # إحداثيات تقريبية للمناطق الإدارية في المملكة للعرض المرئي
    [[24.7136, 46.6753], [26.4207, 50.0888], [21.3891, 39.8579], [24.5246, 39.5692], [26.3260, 43.9750]],
    columns=['lat', 'lon']
)
st.map(map_data, size=20, use_container_width=True)


st.write("---")

# 5. شبكة عرض بطاقات المناطق الإدارية (تحديد كل المناطق وفلترتها)
st.subheader("🏢 المصفوفة الرقابية للمناطق الإدارية")

# تقسيم العرض إلى 3 أعمدة متناسقة لعرض الـ 13 منطقة كاملة
grid_cols = st.columns(3)
region_list = list(REGIONS_DATA.keys())

for idx, region in enumerate(region_list):
    col = grid_cols[idx % 3]
    info = REGIONS_DATA[region]
    
    with col.container(border=True):
        # تلوين وتنسيق البطاقة حسب الحالة المعطاة في الصورة
        if info["status"] == "Critical":
            st.error(f"🚨 {region}")
            st.markdown(f"**عدد الكاميرات:** `{info['cameras']}` | **المحافظات:** {info['provinces']}")
            st.markdown(f"⚠️ **حالة الأمن:** تم رصد `{info['alerts']}` تهديدات نشطة حرجة!")
        elif info["status"] == "Warning":
            st.warning(f"⚠️ {region}")
            st.markdown(f"**عدد الكاميرات:** `{info['cameras']}` | **المحافظات:** {info['provinces']}")
            st.markdown(f"🟠 **حالة الأمن:** هناك `{info['alerts']}` تنبيهات خفيفة قيد المعالجة")
        else:
            st.success(f"🟢 {region}")
            st.markdown(f"**عدد الكاميرات:** `{info['cameras']}` | **المحافظات:** {info['provinces']}")
            st.markdown("✅ **حالة الأمن:** مستقرة تماماً ولا توجد أي مؤشرات اختراق")

st.write("---")

# 6. جدول السجلات والتحليل الجنائي المتكامل للتهديدات بالأسفل
st.subheader("📋 تفاصيل التنبيهات وسجلات الاستجابة للحوادث")
df_logs = db.get_logs()

if not df_logs.empty:
    st.dataframe(df_logs.sort_values(by="Timestamp", ascending=False), use_container_width=True)
else:
    # بيانات محاكاة في حال كان الملف فارغاً لأول مرة
    mock_data = pd.DataFrame([
        {"الوقت": "12:58:46", "المنطقة": "المنطقة الشرقية", "الحدث": "DDoS Anomaly Flow", "مستوى الخطورة": "Critical"},
        {"الوقت": "12:56:21", "المنطقة": "منطقة جازان", "الحدث": "Firmware Tampering Detect", "مستوى الخطورة": "Critical"},
        {"الوقت": "12:54:10", "المنطقة": "منطقة الرياض", "الحدث": "Brute-Force Attempt", "مستوى الخطورة": "Medium"}
    ])
    st.dataframe(mock_data, use_container_width=True)

# حلقة التحديث الزمني المستقر
if monitoring_active:
    time.sleep(scan_interval)
    st.rerun()