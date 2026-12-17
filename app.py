
import streamlit as st
import sqlite3
import pandas as pd
from datetime import date

# ======================================
# SMART ACCOUNTANT AI
# Electrical Store Management System
# ======================================

st.set_page_config(
    page_title="Smart Accountant AI",
    page_icon="💡",
    layout="wide"
)

# ---------- LANGUAGE & THEME ----------

if "lang" not in st.session_state:
    st.session_state.lang = "AR"

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

with st.sidebar:
    st.title("💡 SMART ACCOUNTANT")
    language = st.selectbox(
        "Language / اللغة",
        ["العربية", "English"]
    )
    st.session_state.lang = (
        "AR" if language == "العربية" else "EN"
    )

    st.session_state.theme = st.selectbox(
        "Theme / المظهر",
        ["Light", "Dark"]
    )

AR = st.session_state.lang == "AR"
DARK = st.session_state.theme == "Dark"

def T(ar, en):
    return ar if AR else en


# ---------- DESIGN ----------

# ---------- DESIGN ----------

# ---------- DESIGN ----------

bg = "#F5F1FF" if not DARK else "#17152B"
panel = "#FFFFFF" if not DARK else "#24213D"
fg = "#30264D" if not DARK else "#F5F1FF"

st.markdown(f"""
<style>

/* Main Background */
.stApp {{
    background: {bg};
    color: {fg};
}}

/* Text */
.stApp p,
.stApp label,
.stApp span,
.stApp li {{
    color: {fg};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg,#30205F,#6246A8,#477BEB);
}}

section[data-testid="stSidebar"] * {{
    color: #FFFFFF !important;
}}

/* Headings */
h1, h2, h3 {{
    color: {fg} !important;
    font-weight: 900 !important;
}}


/* Dashboard Cards */
div[data-testid="stMetric"] {{
    background: #FFFFFF !important;
    padding: 25px 22px !important;
    border-radius: 22px !important;
    border: 1px solid #E9E1FA !important;
    box-shadow: 0 5px 18px rgba(110, 85, 170, 0.09) !important;
    min-height: 135px !important;
}}

/* Card Labels */
div[data-testid="stMetricLabel"] {
    color: #76658F !important;
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* Card Numbers */
div[data-testid="stMetricValue"] {
    color: #7654C8 !important;
    font-size: 30px !important;
    font-weight: 900 !important;
}

/* Card Icons and Text */
div[data-testid="stMetric"] label {
    color: #76658F !important;
}


/* Buttons */
.stButton button,
.stFormSubmitButton button {{
    background: linear-gradient(100deg,#7654D6,#477BEB) !important;
    color: white !important;
    border: none !important;
    border-radius: 13px !important;
    font-weight: 800 !important;
    padding: 10px 18px !important;
}}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"] {{
    background: {panel} !important;
    color: {fg} !important;
    border: 1px solid #BBA7EF !important;
    border-radius: 12px !important;
}}

/* Forms */
div[data-testid="stForm"] {{
    background: {panel};
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #BBA7EF;
}}

/* Alerts */
div[data-testid="stAlert"] {{
    background: #EEE8FF !important;
    border: 1px solid #BBA7EF !important;
    border-radius: 15px !important;
}}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {{
    color: #30205F !important;
    font-weight: 700 !important;
}}

/* Tables */
div[data-testid="stDataFrame"] {{
    background: {panel};
    border: 1px solid #BBA7EF;
    border-radius: 15px;
    overflow: hidden;
}}

/* Download Button */
.stDownloadButton button {{
    background: linear-gradient(100deg,#20A6A1,#477BEB) !important;
    color: white !important;
    border-radius: 12px !important;
}}

/* Links */
a {{
    color: #7654D6 !important;
}}

/* Dividers */
hr {{
    border-color: #CFC2EE !important;
}}

</style>
""", unsafe_allow_html=True)



# ---------- DATABASE ----------

def connect():
    return sqlite3.connect("smart_accountant.db")

def setup():
    with connect() as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            code TEXT UNIQUE,
            buy REAL NOT NULL,
            sell REAL NOT NULL,
            stock INTEGER NOT NULL,
            minimum INTEGER NOT NULL
        )
        """)

        con.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL,
            party TEXT,
            description TEXT,
            total REAL NOT NULL,
            paid REAL NOT NULL,
            day TEXT NOT NULL
        )
        """)

        con.execute("""
        CREATE TABLE IF NOT EXISTS sale_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price REAL,
            cost REAL
        )
        """)

setup()

def read(sql, params=()):
    with connect() as con:
        return pd.read_sql_query(sql, con, params=params)

def scalar(sql):
    with connect() as con:
        result = con.execute(sql).fetchone()
        return result[0] or 0

def money(x):
    return f"{float(x):,.2f} EGP"
    

# ---------- DATABASE ----------

def connect():
    return sqlite3.connect("smart_accountant.db")

def setup():
    with connect() as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            code TEXT UNIQUE,
            buy REAL NOT NULL,
            sell REAL NOT NULL,
            stock INTEGER NOT NULL,
            minimum INTEGER NOT NULL
        )
        """)

        con.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL,
            party TEXT,
            description TEXT,
            total REAL NOT NULL,
            paid REAL NOT NULL,
            day TEXT NOT NULL
        )
        """)

        con.execute("""
        CREATE TABLE IF NOT EXISTS sale_items(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price REAL,
            cost REAL
        )
        """)

setup()

def read(sql, params=()):
    with connect() as con:
        return pd.read_sql_query(sql, con, params=params)

def scalar(sql):
    with connect() as con:
        result = con.execute(sql).fetchone()
        return result[0] or 0

def money(x):
    return f"{float(x):,.2f} EGP"

# ---------- MENU ----------

pages = [
    T("لوحة التحكم", "Dashboard"),
    T("المنتجات والمخزون", "Products & Inventory"),
    T("المبيعات", "Sales"),
    T("المشتريات", "Purchases"),
    T("المصروفات", "Expenses"),
    T("العملاء والموردون", "Customers & Suppliers"),
    T("التقارير", "Reports"),
    T("المساعد الذكي", "AI Assistant")
]

with st.sidebar:
    st.divider()
    page = st.radio(
        T("القائمة الرئيسية", "MAIN MENU"),
        pages
    )
    st.divider()
    st.caption("Smart Accountant AI | Version 1.0")

# ---------- DASHBOARD ----------


# ---------- DASHBOARD ----------

if page == pages[0]:

    st.markdown("""
    <div style="
        background: linear-gradient(120deg,#5941A9,#477BEB,#27B9C5);
        padding: 30px;
        border-radius: 22px;
        margin-bottom: 25px;
        box-shadow: 0 8px 25px #5941A933;
    ">
        <h1 style="color:white;font-size:32px;margin:0;">
            💡 Smart Accountant AI
        </h1>
        <p style="color:white;font-size:18px;margin-top:10px;">
            Your Business, Smarter Every Day ✨
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader(T(
        "مرحباً بك في نظام الحسابات الذكي 👋",
        "Welcome to your Smart Accounting System 👋"
    ))

    # Financial calculations
    sales = scalar("""
    SELECT SUM(total) FROM transactions
    WHERE kind='sale'
    """)

    purchases = scalar("""
    SELECT SUM(total) FROM transactions
    WHERE kind='purchase'
    """)

    expenses = scalar("""
    SELECT SUM(total) FROM transactions
    WHERE kind='expense'
    """)

    gross = scalar("""
    SELECT SUM(quantity*(price-cost)) FROM sale_items
    """)

    debts = scalar("""
    SELECT SUM(total-paid) FROM transactions
    """)

    products_count = scalar("""
    SELECT COUNT(*) FROM products
    """)

    low_count = scalar("""
    SELECT COUNT(*) FROM products
    WHERE stock<=minimum
    """)
    st.markdown("### 📊 " + T("الملخص المالي", "Financial Overview"))

    c1, c2, c3 = st.columns(3)

    c1.metric("💰 " + T("إجمالي المبيعات", "Total Sales"), money(sales))
    c2.metric("🛒 " + T("إجمالي المشتريات", "Purchases"), money(purchases))
    c3.metric("📦 " + T("عدد المنتجات", "Products"), int(products_count))

    c4, c5, c6 = st.columns(3)

    c4.metric("📈 " + T("مجمل الربح", "Gross Profit"), money(gross))
    c5.metric("💸 " + T("المصروفات", "Expenses"), money(expenses))
    c6.metric("🤝 " + T("الديون المتبقية", "Outstanding Debts"), money(debts))

    # Dashboard cards


    



    # Sales chart
    st.markdown("### 📈 " + T("تحليل المبيعات", "Sales Analytics"))

    chart = read("""
    SELECT day, SUM(total) AS sales
    FROM transactions
    WHERE kind='sale'
    GROUP BY day
    ORDER BY day
    """)

    if not chart.empty:
        st.area_chart(
            chart.set_index("day"),
            color="#7654D6"
        )
    else:
        st.info(
            T("لا توجد مبيعات مسجلة حتى الآن",
              "No sales recorded yet")
        )

    st.divider()

    # Inventory alerts
    st.markdown("### 📦 " + T("حالة المخزون", "Inventory Status"))

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "⚠️ " + T("منتجات منخفضة المخزون", "Low Stock Products"),
            int(low_count)
        )

    with col2:
        st.metric(
            "✅ " + T("إجمالي المنتجات", "Total Products"),
            int(products_count)
        )

    low = read("""
    SELECT name, stock, minimum
    FROM products
    WHERE stock<=minimum
    """)

    if not low.empty:
        st.warning(
            T("بعض المنتجات تحتاج إلى إعادة طلب",
              "Some products need restocking")
        )
        st.dataframe(
            low,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success(
            T("ممتاز! المخزون في حالة جيدة 🎉",
              "Great! Inventory looks good 🎉")
        )

# ---------- PRODUCTS ----------


# ---------- PRODUCTS ----------

elif page == pages[1]:

    st.title("📦 " + T("المنتجات والمخزون", "Products & Inventory"))

    with st.form("product_form"):
        st.subheader(T("إضافة منتج جديد", "Add New Product"))

        name = st.text_input(T("اسم المنتج", "Product Name"))
        code = st.text_input(T("كود المنتج", "Product Code"))

        c1, c2 = st.columns(2)
        buy = c1.number_input(T("سعر الشراء", "Buying Price"), min_value=0.0)
        sell = c2.number_input(T("سعر البيع", "Selling Price"), min_value=0.0)

        c3, c4 = st.columns(2)
        stock = c3.number_input(T("الكمية", "Quantity"), min_value=0, step=1)
        minimum = c4.number_input(T("حد التنبيه", "Minimum Stock"), min_value=0, value=5)

        save = st.form_submit_button(T("حفظ المنتج", "Save Product"))

        if save:
            if not name.strip() or buy <= 0 or sell <= 0:
                st.error(T("راجعي البيانات المدخلة", "Please check the entered data"))
            else:
                try:
                    with connect() as con:
                        con.execute("""
                        INSERT INTO products(name,code,buy,sell,stock,minimum)
                        VALUES(?,?,?,?,?,?)
                        """, (name.strip(), code.strip() or None, buy, sell, stock, minimum))
                    st.success(T("تم حفظ المنتج بنجاح", "Product saved successfully"))
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error(T("كود المنتج مستخدم بالفعل", "Product code already exists"))

    st.divider()
    st.subheader(T("قائمة المنتجات", "Product List"))

    products = read("SELECT * FROM products ORDER BY id DESC")

    if not products.empty:
        st.dataframe(
            products.drop(columns=["id"]),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(T("لم تتم إضافة منتجات بعد", "No products added yet"))

# ---------- SALES & PURCHASES ----------

elif page in [pages[2], pages[3]]:

    is_sale = page == pages[2]

    st.title("🛒 " + T("المبيعات", "Sales") if is_sale
             else "📥 " + T("المشتريات", "Purchases"))

    products = read("SELECT * FROM products ORDER BY name")

    if products.empty:
        st.warning(T("أضيفي المنتجات أولاً", "Add products first"))
    else:
        names = products["name"].tolist()
        selected = st.selectbox(T("اختاري المنتج", "Select Product"), names)
        p = products[products["name"] == selected].iloc[0]

        st.info(
            f"{T('المخزون المتاح', 'Available Stock')}: {int(p['stock'])}"
        )

        with st.form("transaction_form"):
            party = st.text_input(T("اسم العميل أو المورد", "Customer or Supplier"))
            qty = st.number_input(T("الكمية", "Quantity"), min_value=1, value=1)

            default_price = float(p["sell"] if is_sale else p["buy"])

            price = st.number_input(
                T("سعر الوحدة", "Unit Price"),
                min_value=0.01,
                value=max(default_price, 0.01)
            )

            paid = st.number_input(T("المبلغ المدفوع", "Amount Paid"), min_value=0.0)
            day = st.date_input(T("التاريخ", "Date"), value=date.today())

            total = qty * price
            st.write(f"**{T('الإجمالي', 'Total')}: {money(total)}**")
            st.write(f"**{T('المتبقي', 'Remaining')}: {money(total-paid)}**")

            submit = st.form_submit_button(T("تسجيل العملية", "Save Transaction"))

            if submit:
                if paid > total:
                    st.error(T("المدفوع أكبر من الإجمالي", "Payment exceeds total"))
                elif is_sale and qty > p["stock"]:
                    st.error(T("الكمية غير متوفرة", "Insufficient stock"))
                elif not is_sale and not party.strip():
                    st.error(T("أدخلي اسم المورد", "Enter supplier name"))
                else:
                    with connect() as con:
                        kind = "sale" if is_sale else "purchase"
                        cursor = con.execute("""
                        INSERT INTO transactions(kind,party,description,total,paid,day)
                        VALUES(?,?,?,?,?,?)
                        """, (kind, party, selected, total, paid, str(day)))

                        transaction_id = cursor.lastrowid

                        if is_sale:
                            con.execute("""
                            INSERT INTO sale_items
                            (transaction_id,product_id,quantity,price,cost)
                            VALUES(?,?,?,?,?)
                            """, (transaction_id, int(p["id"]), qty, price, float(p["buy"])))

                            con.execute(
                                "UPDATE products SET stock=stock-? WHERE id=?",
                                (qty, int(p["id"]))
                            )
                        else:
                            con.execute(
                                "UPDATE products SET stock=stock+?, buy=? WHERE id=?",
                                (qty, price, int(p["id"]))
                            )

                    st.success(T("تم تسجيل العملية بنجاح", "Transaction saved successfully"))
                    st.rerun()

# ---------- EXPENSES ----------

elif page == pages[4]:

    st.title("💳 " + T("المصروفات", "Expenses"))

    with st.form("expense_form"):
        description = st.text_input(T("اسم المصروف", "Expense Description"))
        amount = st.number_input(T("المبلغ", "Amount"), min_value=0.01)
        paid = st.number_input(T("المبلغ المدفوع", "Amount Paid"), min_value=0.0)
        day = st.date_input(T("التاريخ", "Date"), value=date.today())

        submit = st.form_submit_button(T("حفظ المصروف", "Save Expense"))

        if submit:
            if not description.strip() or paid > amount:
                st.error(T("راجعي البيانات", "Check the entered data"))
            else:
                with connect() as con:
                    con.execute("""
                    INSERT INTO transactions(kind,party,description,total,paid,day)
                    VALUES('expense','',?,?,?,?,?)
                    """.replace("?,?,?,?,?", "?,?,?,?"),
                    (description, amount, paid, str(day)))

                st.success(T("تم حفظ المصروف", "Expense saved"))
                st.rerun()

    expense_data = read("""
    SELECT description,total,paid,day
    FROM transactions WHERE kind='expense'
    ORDER BY id DESC
    """)

    st.dataframe(expense_data, use_container_width=True, hide_index=True)

# ---------- CUSTOMERS & SUPPLIERS ----------

elif page == pages[5]:

    st.title("👥 " + T("العملاء والموردون", "Customers & Suppliers"))

    records = read("""
    SELECT party,
    SUM(total) AS total,
    SUM(paid) AS paid,
    SUM(total-paid) AS remaining
    FROM transactions
    WHERE kind IN ('sale','purchase')
    AND party IS NOT NULL AND party!=''
    GROUP BY party
    ORDER BY party
    """)

    if not records.empty:
        st.dataframe(records, use_container_width=True, hide_index=True)
    else:
        st.info(T("لا توجد بيانات بعد", "No records yet"))

# ---------- REPORTS ----------

elif page == pages[6]:

    st.title("📊 " + T("التقارير المالية", "Financial Reports"))

    report = read("""
    SELECT id,kind,party,description,total,paid,
    total-paid AS remaining,day
    FROM transactions ORDER BY id DESC
    """)

    if not report.empty:
        st.dataframe(report, use_container_width=True, hide_index=True)

        st.download_button(
            T("تحميل التقرير CSV", "Download CSV Report"),
            data=report.to_csv(index=False).encode("utf-8-sig"),
            file_name="smart_accountant_report.csv",
            mime="text/csv"
        )
    else:
        st.info(T("لا توجد عمليات مسجلة", "No transactions recorded"))

# ---------- AI ASSISTANT ----------

elif page == pages[7]:

    st.title("🤖 " + T("المساعد الذكي", "AI Assistant"))

    gross = scalar("""
    SELECT SUM(quantity*(price-cost)) FROM sale_items
    """)

    expenses = scalar("""
    SELECT SUM(total) FROM transactions WHERE kind='expense'
    """)

    net = gross - expenses

    st.subheader(T("تحليل النشاط التجاري", "Business Analysis"))

    c1, c2 = st.columns(2)
    c1.metric(T("مجمل الربح", "Gross Profit"), money(gross))
    c2.metric(T("صافي الربح", "Net Profit"), money(net))

    if net < 0:
        st.warning(T(
            "المصروفات أكبر من مجمل الربح. راجعي المصروفات والمبيعات.",
            "Expenses exceed gross profit. Review expenses and sales."
        ))
    else:
        st.success(T(
            "صافي الربح موجب وفق البيانات المسجلة.",
            "Net profit is positive based on recorded data."
        ))

    low = read("""
    SELECT name,stock,minimum FROM products
    WHERE stock<=minimum
    """)

    if not low.empty:
        st.warning(T("منتجات تحتاج إلى إعادة طلب", "Products need restocking"))
        st.dataframe(low, use_container_width=True, hide_index=True)

    st.caption(T(
        "هذه نسخة تحليلية أولية تعتمد على قواعد حسابية، وليست نموذج تعلم آلي مدربًا بعد.",
        "This is an initial rule-based assistant, not a trained machine learning model yet."
    ))

# ---------- FOOTER ----------

st.divider()
st.caption("💡 SMART ACCOUNTANT AI | 2026")
