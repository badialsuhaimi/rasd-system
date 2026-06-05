import streamlit as st
import pandas as pd
import time
import random
from core.detector import ThreatDetector
from core.database import AlertLog

# 1. إعدادات الصفحة والهوية البصرية الأمنية
st.set_page_config(
    page_title="رصد | مركز إدارة التهديدات السيبرانية",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تعزيز التباين والألوان (الخلفية رمادية خفيفة، النصوص والعدادات واضحة جداً بالأسود والداكن)
st.markdown("""
    <style>
        .main { background-color: #f4f6f9; }
        h1, h2, h3 { color: #0f5132; font-weight: bold; }
        
        /* تحسين مظهر البطاقات الرقمية لزيادة وضوح الأرقام */
        div[data-testid="stMetric"] { 
            background-color: #ffffff !important; 
            padding: 20px; 
            border-radius: 12px; 
            border: 1px solid #dee2e6;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        div[data-testid="stMetricValue"] { 
            color: #111111 !important; 
            font-weight: 800 !important;
            font-size: 2rem !important;
        }
        div[data-testid="stMetricLabel"] { 
            color: #212529 !important; 
            font-weight: 600 !important;
            font-size: 1rem !important;
        }
        div[data-testid="stSidebar"] { background-color: #ffffff; border-right: 1px solid #dee2e6; }
    </style>
""", unsafe_allow_html=True) # تم تصحيح السطر هنا بقبول الـ HTML بنجax

# تهيئة محركات نظام رصد
detector = ThreatDetector()
db = AlertLog()

# محاكاة حالة اتصال الكاميرات الفورية في المنظمة
TOTAL_CAMERAS = 150
disconnected_cameras = random.randint(3, 7)  # الكاميرات المتعطلة حالياً
connected_cameras = TOTAL_CAMERAS - disconnected_cameras  # الكاميرات المتصلة بنجاح

## --- 👈 القائمة الجانبية (Sidebar) في اليسار: حالة الاتصال والتحكم ---
st.sidebar.markdown("## 📊 حالة شبكة الكاميرات")
st.sidebar.caption("مؤشرات الاتصال الفوري للأجهزة (IoT Connectivity)")
st.sidebar.write("---")

# عرض ميزات وعدد الكاميرات في اليسار بشكل واضح جداً
st.sidebar.metric(label="📹 إجمالي كاميرات المنظمة", value=TOTAL_CAMERAS)
st.sidebar.metric(label="🟢 الكاميرات المتصلة حالياً", value=connected_cameras, delta="Online")
st.sidebar.metric(label="🔴 الكاميرات المتعطلة / المفصولة", value=disconnected_cameras, delta="- التمّس الحظر", delta_color="inverse")

st.sidebar.write("---")
st.sidebar.markdown("### ⚙️ إعدادات الرصد اللحظي")
monitoring_active = st.sidebar.toggle("تفعيل الفحص الفوري للتهديدات", value=True)
scan_interval = st.sidebar.slider("معدل تحديث تدفق البيانات (ثواني)", 1, 10, 3)

# فلترة سجل الهجمات حسب الخطورة
severity_filter = st.sidebar.multiselect(
    "تصفية الهجمات حسب الخطورة", 
    options=["Low", "Medium", "High", "Critical"], 
    default=["Low", "Medium", "High", "Critical"]
)


## --- 🖥️ لوحة التحكم الرئيسية (Real-Time Threat Detection Dashboard) ---

st.title("🛡️ مركز رصد التهديدات السيبرانية (SOC)")
st.markdown("### **نظام مركزي للتحليل الفوري وكشف الهجمات اللحظية على كاميرات المراقبة**")
st.caption("مراقبة أمنية مستمرة مدعومة بنماذج التعلم الآلي لتأمين نقاط الـ IoT داخل المنظمة")
st.write("---")

# آلية تشغيل التحديث التلقائي المستقر
if monitoring_active:
    time.sleep(0.1)
    st.fragment(lambda: None)()

# فحص فوري ومحاكاة التهديدات الحالية اللحظية
current_alerts = []
CAM_TEST_LIST = ["CAM-01", "CAM-02", "CAM-03", "CAM-04", "CAM-05", "CAM-06"]

if monitoring_active:
    for cam in CAM_TEST_LIST:
        result = detector.analyze_stream(cam)
        if result["status"] == "Threat Detected":
            db.log_alert(result)
            current_alerts.append(result)

# جلب السجلات وتصفيتها
df_logs = db.get_logs()
filtered_logs = df_logs[df_logs["Severity"].isin(severity_filter)] if not df_logs.empty else df_logs

total_attacks_recorded = len(df_logs)
critical_attacks = len(df_logs[df_logs["Severity"] == "Critical"]) if total_attacks_recorded > 0 else 0

# مؤشرات التهديدات العلوية الرئيسية (واضحة، سوداء، ومباشرة)
kpi_cols = st.columns(4)
with kpi_cols[0]:
    st.metric(label="🚨 الهجمات النشطة الآن", value=len(current_alerts), delta="فحص لحظي تلقائي")
with kpi_cols[1]:
    st.metric(label="🔥 إجمالي التهديدات المرصودة", value=f"{total_attacks_recorded:,}")
with kpi_cols[2]:
    st.metric(label="❌ اختراقات حرجة (Critical)", value=critical_attacks, delta="تتطلب استجابة فورية", delta_color="inverse")
with kpi_cols[3]:
    st.metric(label="🔒 مستوى أمن الشبكة", value="94.2%", delta="مستقر")

st.write("---")

# 🖥️ قسم مصفوفة الهجمات اللحظية للكاميرات (Real-Time Attack Vector View)
st.subheader("⚡ حالة التهديدات الفورية لكاميرات المنظمة (Real-Time Vector)")

# عرض الكاميرات الستة الأساسية التي تتعرض للفحص ومحاكاة الهجمات عليها
grid_cols = st.columns(3)

# عناوين IP وعناوين افتراضية لمواقع الكاميرات بالمنظمة
CAM_META = {
    "CAM-01": {"ip": "192.168.10.21", "loc": "البوابة الرئيسية"},
    "CAM-02": {"ip": "192.168.10.22", "loc": "مبنى الإدارة - الدور 1"},
    "CAM-03": {"ip": "192.168.10.23", "loc": "مركز البيانات (Data Center)"},
    "CAM-04": {"ip": "192.168.10.24", "loc": "مستودع المنظمة الخارجي"},
    "CAM-05": {"ip": "192.168.10.25", "loc": "مواقف السيارات الشرقية"},
    "CAM-06": {"ip": "192.168.10.26", "loc": "صالة الاستقبال الرئيسية"}
}

for idx, cam in enumerate(CAM_TEST_LIST):
    col = grid_cols[idx % 3]
    meta = CAM_META[cam]
    
    # التحقق مما إذا كانت الكاميرا تواجه هجوماً نشطاً في هذه الثانية
    cam_attack = next((a for a in current_alerts if a["camera_id"] == cam), None)
    
    with col.container(border=True):
        if cam_attack:
            # بطاقة الهجوم (حمراء) تركز على تفاصيل الاختراق
            st.error(f"🚨 هجوم نشط: {cam} ({meta['loc']})")
            st.markdown(f"🌐 **IP Address:** `{meta['ip']}`")
            st.markdown(f"💥 **نوع الهجوم:** `{cam_attack['threat_type']}`")
            st.markdown(f"🔺 **مستوى الخطورة:** :red[{cam_attack['severity']}]")
        else:
            # بطاقة الحالة الآمنة (خضراء)
            st.success(f"🟢 آمنة ومستقرة: {cam}")
            st.caption(f"🌐 IP: `{meta['ip']}` | الموقع: {meta['loc']}")
            st.markdown("🔒 **حالة حركة البيانات:** طبيعية (تدفق فيديو آمن)")

st.write("---")

# 📋 سجل الاستجابة للحوادث السيبرانية المحدث لحظياً (Incident Response Log)
st.subheader("📋 سجل الحوادث الرقمية والتهديدات المكتشفة (Incident Log)")
if not filtered_logs.empty:
    st.dataframe(
        filtered_logs.sort_values(by="Timestamp", ascending=False), 
        use_container_width=True
    )
else:
    st.info("لا توجد تهديدات نشطة تم رصدها بناءً على خيارات التصفية الحالية.")

# حلقة التحديث الزمني لإعادة تشغيل الفحص في الوقت الفعلي
if monitoring_active:
    time.sleep(scan_interval)
    st.rerun()