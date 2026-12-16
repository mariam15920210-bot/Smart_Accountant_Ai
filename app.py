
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

bg = "#F7F5FF" if not DARK else "#101827"
panel = "#FFFFFF" if not DARK else "#1B2940"
fg = "#29264A" if not DARK else "#F8FAFC"

st.markdown(f"""
<style>

/* Main background */
.stApp {{
    background: {bg};
    color: {fg};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #30246B, #5141A5);
}}

section[data-testid="stSidebar"] * {{
    color: white !important;
}}

/* Main headings */
h1 {{
    color: #7654D6 !important;
    font-weight: 900 !important;
}}

h2, h3 {{
    color: {fg} !important;
    font-weight: 800 !important;
}}

/* Metric cards */
div[data-testid="stMetric"] {{
    background: {panel};
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #B9A5F5;
    box-shadow: 0 5px 18px #6B55A51A;
}}

/* Metric values */
div[data-testid="stMetricValue"] {{
    color: #7654D6;
    font-weight: 900;
}}

/* Buttons */
.stButton button {{
    background: linear-gradient(90deg, #7654D6, #477BEB);
    color: white;
    border: none;
    border-radius: 13px;
    padding: 10px 22px;
    font-weight: 800;
    transition: 0.3s;
}}

.stButton button:hover {{
    background: linear-gradient(90deg, #E45CA8, #7654D6);
    color: white;
    border: none;
    transform: translateY(-2px);
}}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"] {{
    border-radius: 12px;
}}

/* Form containers */
div[data-testid="stForm"] {{
    background: {panel};
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #B9A5F555;
}}

/* Data tables */
div[data-testid="stDataFrame"] {{
    border-radius: 15px;
    overflow: hidden;
}}

/* Alerts */
div[data-testid="stAlert"] {{
    border-radius: 14px;
}}

/* Dividers */
hr {{
    border-color: #B9A5F555;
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

if page == pages[0]:

    st.title("💡 Smart Accountant AI")
    st.subheader(T(
        "مرحباً بك في نظام الحسابات الذكي",
        "Welcome to your smart accounting system"
    ))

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

    c1, c2, c3 = st.columns(3)
    c1.metric(T("إجمالي المبيعات", "Total Sales"), money(sales))
    c2.metric(T("إجمالي المشتريات", "Purchases"), money(purchases))
    c3.metric(T("عدد المنتجات", "Products"), int(products_count))

    c4, c5, c6 = st.columns(3)
    c4.metric(T("مجمل الربح", "Gross Profit"), money(gross))
    c5.metric(T("المصروفات", "Expenses"), money(expenses))
    c6.metric(T("الديون المتبقية", "Outstanding Debts"), money(debts))

    st.divider()
    st.subheader(T("حركة المبيعات", "Sales Overview"))

    chart = read("""
    SELECT day, SUM(total) AS sales
    FROM transactions
    WHERE kind='sale'
    GROUP BY day ORDER BY day
    """)

    if not chart.empty:
        st.line_chart(chart.set_index("day"))
    else:
        st.info(T("لا توجد مبيعات مسجلة بعد", "No sales recorded yet"))

    st.subheader(T("تنبيهات المخزون", "Stock Alerts"))

    low = read("""
    SELECT name, stock, minimum
    FROM products WHERE stock<=minimum
    """)

    if not low.empty:
        st.warning(T("منتجات تحتاج إلى إعادة طلب", "Products need restocking"))
        st.dataframe(low, use_container_width=True, hide_index=True)
    else:
        st.success(T("المخزون جيد", "Inventory looks good"))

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
