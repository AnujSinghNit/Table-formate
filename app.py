"""
╔══════════════════════════════════════════════════════╗
║   Anuj Singh — Portfolio Resume Web Application      ║
║   Built with Streamlit · SQLite · Pandas             ║
╚══════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import sqlite3
import os

# ─────────────────────────────────────────────
# PAGE CONFIGURATION
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Anuj Singh | Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CUSTOM CSS — Premium Gradient UI
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;500;600;700;800&display=swap');

/* ── Global Reset ── */
*, *::before, *::after { box-sizing: border-box; }

/* ── Main App Background ── */
.stApp {
    background: #0b1120;
    font-family: 'Inter', sans-serif;
    color: #ffffff;
}

/* ── Hide Streamlit Defaults ── */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

/* ── Hero Card ── */
.hero-card {
    background: #1e293b;
    border-radius: 12px;
    padding: 2.5rem;
    text-align: center;
    margin: 20px auto 30px auto;
    max-width: 1100px;
    position: relative;
}

.hero-name {
    font-family: 'Inter', sans-serif;
    font-size: 3.6rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
    letter-spacing: -0.5px;
}

.hero-tagline {
    font-size: 1.1rem;
    color: #94a3b8;
    font-weight: 500;
    text-transform: uppercase;
    margin-bottom: 28px;
}

/* ── Contact Pills ── */
.contact-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
    margin-top: 10px;
    position: relative;
    z-index: 1;
}

.contact-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    border-radius: 50px;
    font-size: 0.85rem;
    font-weight: 600;
    color: #38bdf8 !important;
    background: transparent;
    text-decoration: none;
    transition: all 0.2s ease;
    border: 1px solid #38bdf8;
}

.contact-pill:hover {
    background: rgba(56, 189, 248, 0.15);
    color: #38bdf8 !important;
    border-color: #38bdf8;
}

/* ── Section Header ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 14px;
    margin: 40px auto 24px auto;
    max-width: 1100px;
    padding: 0 10px;
}

.section-icon {
    width: 52px;
    height: 52px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.6rem;
    flex-shrink: 0;
}

.section-icon-edu {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.35);
}

.section-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.9rem;
    font-weight: 700;
    color: #f1f5f9;
    margin: 0;
}

.section-line {
    flex-grow: 1;
    height: 2px;
    background: linear-gradient(90deg, rgba(99, 102, 241, 0.5), transparent);
    border-radius: 2px;
}

/* ── Education Cards ── */
.edu-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 20px;
    max-width: 1100px;
    margin: 0 auto 30px auto;
    padding: 0 10px;
}

.edu-card {
    background: linear-gradient(145deg, rgba(30, 27, 75, 0.6), rgba(49, 46, 129, 0.3));
    backdrop-filter: blur(12px);
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 20px;
    padding: 28px 24px;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.edu-card::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    border-radius: 20px 20px 0 0;
}

.edu-card:nth-child(1)::after { background: linear-gradient(90deg, #6366f1, #a78bfa); }
.edu-card:nth-child(2)::after { background: linear-gradient(90deg, #ec4899, #f472b6); }
.edu-card:nth-child(3)::after { background: linear-gradient(90deg, #14b8a6, #34d399); }
.edu-card:nth-child(4)::after { background: linear-gradient(90deg, #f59e0b, #fbbf24); }

.edu-card:hover {
    transform: translateY(-6px);
    border-color: rgba(99, 102, 241, 0.35);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
}

.edu-inst {
    font-family: 'Outfit', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #e2e8f0;
    margin-bottom: 10px;
    line-height: 1.3;
}

.edu-degree {
    font-size: 0.92rem;
    color: #a78bfa;
    font-weight: 600;
    margin-bottom: 14px;
}

.edu-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.edu-year {
    font-size: 0.82rem;
    font-weight: 600;
    color: #22d3ee;
    background: rgba(34, 211, 238, 0.1);
    padding: 5px 14px;
    border-radius: 20px;
    border: 1px solid rgba(34, 211, 238, 0.2);
}

.edu-loc {
    font-size: 0.82rem;
    color: rgba(203, 213, 225, 0.7);
    display: flex;
    align-items: center;
    gap: 4px;
}

/* ── Table Section ── */
.table-container {
    max-width: 1100px;
    margin: 0 auto 40px auto;
    padding: 0 10px;
}

.table-glass {
    background: linear-gradient(145deg, rgba(30, 27, 75, 0.5), rgba(49, 46, 129, 0.25));
    backdrop-filter: blur(12px);
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.25);
}

/* ── Streamlit dataframe overrides ── */
.stDataFrame {
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stDataFrame"] > div {
    border-radius: 12px;
    overflow: hidden;
}

/* ── Stat Pills Row ── */
.stats-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 16px;
    max-width: 1100px;
    margin: 0 auto 35px auto;
    padding: 0 10px;
}

.stat-pill {
    background: linear-gradient(145deg, rgba(30, 27, 75, 0.6), rgba(49, 46, 129, 0.3));
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 20px 28px;
    text-align: center;
    min-width: 160px;
    transition: all 0.3s ease;
}

.stat-pill:hover {
    transform: translateY(-4px);
    border-color: rgba(99, 102, 241, 0.3);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.3);
}

.stat-number {
    font-family: 'Outfit', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.stat-label {
    font-size: 0.82rem;
    color: rgba(203, 213, 225, 0.6);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    font-weight: 500;
    margin-top: 4px;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 30px 20px;
    color: rgba(148, 163, 184, 0.4);
    font-size: 0.8rem;
    letter-spacing: 1px;
    max-width: 1100px;
    margin: 0 auto;
}

.footer a {
    color: rgba(129, 140, 248, 0.6);
    text-decoration: none;
}

/* ── DB Badge ── */
.db-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.25);
    color: #4ade80;
    padding: 6px 16px;
    border-radius: 50px;
    font-size: 0.78rem;
    font-weight: 500;
    margin-top: 8px;
}

/* ── Responsive ── */
@media (max-width: 768px) {
    .hero-name { font-size: 2.4rem; }
    .hero-card { padding: 32px 20px; }
    .contact-row { gap: 8px; }
    .contact-pill { padding: 8px 14px; font-size: 0.8rem; }
    .edu-grid { grid-template-columns: 1fr; }
    .stats-row { gap: 10px; }
    .stat-pill { min-width: 130px; padding: 16px 20px; }
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# DATABASE SETUP
# ─────────────────────────────────────────────
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")


def init_database():
    """Create SQLite database with personal_info and education tables.
    Auto-inserts default data if tables are empty."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # ── Personal Info Table ──
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personal_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            linkedin TEXT,
            github TEXT,
            location TEXT
        )
    """)

    # ── Education Table ──
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS education (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            institution TEXT NOT NULL,
            degree TEXT,
            start_year INTEGER,
            end_year INTEGER,
            location TEXT
        )
    """)

    # ── Seed Default Data (only if empty) ──
    cursor.execute("SELECT COUNT(*) FROM personal_info")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO personal_info (name, phone, email, linkedin, github, location)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "Anuj Singh",
            "+91-9935525093",
            "anujsingh122002@gmail.com",
            "linkedin.com/in/anujsingh122002",
            "github.com/AnujSinghNit",
            "New Delhi, India"
        ))

    cursor.execute("SELECT COUNT(*) FROM education")
    if cursor.fetchone()[0] == 0:
        education_data = [
            ("National Institute of Technology, Delhi",
             "M.Tech in Computer Science & Engineering", 2024, 2026, "New Delhi, India"),
            ("Veer Bahadur Singh Purvanchal University",
             "B.Tech in Information Technology", 2020, 2024, "Jaunpur, India"),
            ("Nav Jeevan Mission School",
             "Class 12", 2019, 2020, "Deoria, India"),
            ("Nav Jeevan Mission School",
             "Class 10", 2017, 2018, "Deoria, India"),
        ]
        cursor.executemany("""
            INSERT INTO education (institution, degree, start_year, end_year, location)
            VALUES (?, ?, ?, ?, ?)
        """, education_data)

    conn.commit()
    conn.close()


def get_personal_info():
    """Fetch personal info from SQLite."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name, phone, email, linkedin, github, location FROM personal_info LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            "name": row[0],
            "phone": row[1],
            "email": row[2],
            "linkedin": row[3],
            "github": row[4],
            "location": row[5],
        }
    return None


def get_education_df():
    """Fetch education records as a styled Pandas DataFrame."""
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT institution, degree, start_year, end_year, location FROM education ORDER BY start_year DESC",
        conn,
    )
    conn.close()

    # Format year
    df['Year'] = df['start_year'].astype(str) + " – " + df['end_year'].astype(str)
    df = df[['institution', 'degree', 'Year', 'location']]

    # Rename columns for display
    df.columns = ["❖ Institution", "✦ Degree", "◷ Year", "⌖ Location"]
    return df


def get_personal_info_table_df():
    """Fetch personal info as a DataFrame for table view."""
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT name, email, phone, github FROM personal_info LIMIT 1",
        conn,
    )
    conn.close()
    df.columns = ["✦ Name", "✉ Email", "✆ Phone", "❖ GitHub"]
    return df


# ─────────────────────────────────────────────
# INITIALIZE DB
# ─────────────────────────────────────────────
init_database()
info = get_personal_info()
edu_df = get_education_df()
info_table_df = get_personal_info_table_df()


# ─────────────────────────────────────────────
# HERO SECTION
# ─────────────────────────────────────────────
if info:
    st.markdown(f"""
    <div class="hero-card">
        <div class="hero-name">{info['name']}</div>
        <div class="hero-tagline">Software Engineer · Researcher · Developer</div>
        <div class="contact-row">
            <div class="contact-pill">📞 {info['phone']}</div>
            <a href="mailto:{info['email']}" class="contact-pill" style="text-decoration:none;">📧 {info['email']}</a>
            <a href="https://{info['linkedin']}" target="_blank" class="contact-pill" style="text-decoration:none;">🔗 LinkedIn</a>
            <a href="https://{info['github']}" target="_blank" class="contact-pill" style="text-decoration:none;">💻 GitHub</a>
            <div class="contact-pill">📍 {info['location']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# ─────────────────────────────────────────────
# EDUCATION
# ─────────────────────────────────────────────

styled_html = info_table_df.style.set_table_styles([
    {'selector': 'th', 'props': [('background-color', '#1e293b'), ('color', '#ffffff'), ('padding', '16px 20px'), ('text-align', 'left'), ('font-weight', '600'), ('border', '1px solid #334155'), ('font-size', '17px')]},
    {'selector': 'td', 'props': [('background-color', '#1e293b'), ('color', '#ffffff'), ('padding', '16px 20px'), ('border', '1px solid #334155'), ('font-size', '17px')]}
]).hide(axis="index").to_html()

# Force the table to take 100% width natively in HTML
styled_html = styled_html.replace('<table', '<table style="width: 100%; table-layout: fixed; border-collapse: collapse; border-radius: 8px; overflow: hidden; border: 1px solid #38bdf8;" ')

st.markdown(styled_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True) # Adding a bit of space between tables

styled_edu_html = edu_df.style.set_table_styles([
    {'selector': 'th', 'props': [('background-color', '#1e293b'), ('color', '#ffffff'), ('padding', '16px 20px'), ('text-align', 'left'), ('font-weight', '600'), ('border', '1px solid #334155'), ('font-size', '17px')]},
    {'selector': 'td', 'props': [('background-color', '#1e293b'), ('color', '#ffffff'), ('padding', '16px 20px'), ('border', '1px solid #334155'), ('font-size', '17px')]}
]).hide(axis="index").to_html()

# Force the table to take 100% width natively in HTML
styled_edu_html = styled_edu_html.replace('<table', '<table style="width: 100%; table-layout: fixed; border-collapse: collapse; border-radius: 8px; overflow: hidden; border: 1px solid #38bdf8;" ')

st.markdown(styled_edu_html, unsafe_allow_html=True)

