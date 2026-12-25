import json
import os

# Bật bộ nhớ hậu nghiệm cho app, giống `run_daily.py` (21/08/2026).
#
# VÌ SAO. Trước đây app KHÔNG bật, còn phiên quét sinh sổ lệnh thì có. Cùng
# một mã, cùng một ngày, app chấm cao hơn tới 12 điểm (PENALTY = -12,0) so
# với điểm đã ghi vào sổ — nên app có thể hiện MUA đúng mã mà phiên quét bỏ
# qua. Đo trên sổ thật: 437 quyết định trùng một ô bộ nhớ, trong đó 166 nằm
# trong vùng bị lật ở ngưỡng 58.
#
# PHẢI đặt TRƯỚC khi `post_mortem_learning` được nạp lần đầu, vì engine đọc
# biến này lúc khởi tạo.
#
# Lưu ý khi đọc số: bộ nhớ này đã BÃO HOÀ, không phải thiếu mẫu — 44 mẫu chỉ
# gồm 2 bộ ba khác nhau và phủ 3,2% số quyết định. Bật lên là để app KHỚP
# với sổ lệnh, không phải vì nó làm điểm tốt hơn; đo được là nó không.
# Xem docs/ket-qua-bo-nho-rieng-20260821.md.
os.environ.setdefault("POST_MORTEM_ENABLED", "1")

# Tắt telemetry vnstock/vnai TRƯỚC mọi import có thể kéo chúng (Q11, BƯỚC 172).
# Chỉ chặn việc gửi tên hàm/thời gian chạy lên hq.vnstocks.com/analytics; tải
# dữ liệu và kiểm hạng gói là đường khác. `setdefault`: biến đặt tường minh
# (secrets, môi trường) vẫn thắng.
os.environ.setdefault("VNSTOCK_TELEMETRY", "off")
import html as _html
import pathlib
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
from datetime import timedelta

from master_agent import run_full_analysis
from pha_wyckoff import doc_pha
from paper_trading import BUY_THRESHOLD
from data_quality import GIO_NEN_DA_DONG, nen_cuoi_dang_do, now_vn, price_multiplier
import khung_thoi_gian as _kt
import ke_hoach_vao_lenh as _kh
import san_giao_dich as _sgd
from data_collectors import VNStockCollectorAgent
import mau_bang_gia as _mbg
import do_tre_khop as _dtk
import cau_truc_gia as _ctg
from cau_truc_gia import NGAY_LICH_CUA_SO as _NGAY_LICH_DOW  # chỉ là SỐ NGÀY của cửa sổ Dow (BƯỚC 280: chung lượt tải với biểu đồ)
import chuoi_chi_so as _cc          # Dow phần 2 (BƯỚC 313): bốn alias dưới đây CHỈ dùng trong các khối DOW2-BAT-DAU … DOW2-KET-THUC
import dow_hai_chi_so as _d2
import lich_giao_dich as _lgd
import cau_truc_gia as _ctg2        # alias riêng: `_ctg` là của gác phần 1
import lich_su_kien as _lsk         # ngày GDKHQ và cổ phiếu mới về sàn của mã đang xem, CHỈ ĐỂ HIỆN (339, 342)

# ── Animated Brand Logo Generator ─────────────────────────────────
def get_animated_logo_html(size=44, uid="sb"):
    return (
        f'<div class="vibe-logo-wrap" style="width:{size}px;height:{size}px;">'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 184 184" width="{size}" height="{size}" class="vibe-animated-logo">'
        f'<defs><clipPath id="core_{uid}"><circle cx="92" cy="92" r="84"></circle></clipPath></defs>'
        f'<circle cx="92" cy="92" r="84" fill="#272729"></circle>'
        f'<g clip-path="url(#core_{uid})">'
        f'<rect class="vbar b1" x="33.5" y="86" width="17" height="58" fill="#64d2ff" rx="4"></rect>'
        f'<rect class="vbar b2" x="58.5" y="104" width="17" height="40" fill="#ff5a50" rx="4"></rect>'
        f'<rect class="vbar b3" x="83.5" y="62" width="17" height="82" fill="#ffd60a" rx="4"></rect>'
        f'<rect class="vbar b4" x="108.5" y="32" width="17" height="112" fill="#30d158" rx="4"></rect>'
        f'<rect class="vbar b5" x="133.5" y="78" width="17" height="66" fill="#c96cf6" rx="4"></rect>'
        f'</g>'
        f'<g class="orbit-group">'
        f'<path d="M 135.250 17.089 A 86.5 86.5 0 0 1 139.111 164.545" fill="none" stroke="#2997ff" stroke-width="6" stroke-linecap="round"></path>'
        f'<path d="M 131.270 169.072 A 86.5 86.5 0 0 1 5.619 96.527" fill="none" stroke="#64d2ff" stroke-width="6" stroke-linecap="round"></path>'
        f'<path d="M 5.619 87.473 A 86.5 86.5 0 0 1 131.270 14.928" fill="none" stroke="#c96cf6" stroke-width="6" stroke-linecap="round"></path>'
        f'</g>'
        f'</svg>'
        f'</div>'
    )

# ── Streamlit Page Config ─────────────────────────────────────────
st.set_page_config(
    page_title="Vibe Stock Terminal — Multi-Agent AI v5.0",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════════════════════
# EXACT PIXEL-PERFECT BLOOMBERG GLASSMORPHISM TERMINAL THEME
# ═══════════════════════════════════════════════════════════════════
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    :root {
        --c-bg: #000000;
        --c-s1: #272729;
        --c-s2: #2a2a2c;
        --c-s3: #333333;
        --c-border: #333333;
        --c-border-h: #7a7a7a;
        --c-g: #30d158;
        --c-g-dim: rgba(48, 209, 88, 0.12);
        --c-acc: #2997ff;
        --c-acc-dim: rgba(41, 151, 255, 0.12);
        --c-focus: #0071e3;
        --c-b: #2997ff;
        --c-b-dim: rgba(41, 151, 255, 0.12);
        --c-san: #64d2ff;
        --c-p: #c96cf6;
        --c-p-dim: rgba(201, 108, 246, 0.12);
        --c-r: #ff5a50;
        --c-r-dim: rgba(255, 90, 80, 0.12);
        --c-a: #ffd60a;
        --c-a-dim: rgba(255, 214, 10, 0.12);
        --c-o: #ff9f0a;
        --c-t1: #ffffff;
        --c-t2: #cccccc;
        --c-t3: #919191;
        --r-chip: 8px;
        --r-input: 11px;
        --r-card: 18px;
        --r-pill: 9999px;
        --ff: "SF Pro Text", "SF Pro Display", -apple-system, BlinkMacSystemFont, "Inter", system-ui, sans-serif;
        --fd: "SF Pro Display", "SF Pro Text", -apple-system, BlinkMacSystemFont, "Inter", system-ui, sans-serif;
        --fm: var(--ff);
    }

    /* Transparent Streamlit Header & Persistent Sidebar Reopen Button */
    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 0px !important;
        min-height: 0px !important;
        z-index: 99999 !important;
    }
    div[data-testid="stSidebarCollapsedControl"],
    button[data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarHeader"] button {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        background: #272729 !important;
        border: 1px solid #333333 !important;
        border-radius: var(--r-pill) !important;
        color: #2997ff !important;
        box-shadow: none !important;
        cursor: pointer !important;
        z-index: 100000 !important;
    }
    div[data-testid="stSidebarCollapsedControl"] svg,
    button[data-testid="stSidebarCollapseButton"] svg {
        fill: #2997ff !important;
        stroke: #2997ff !important;
    }
    div[data-testid="stSidebarCollapsedControl"]:hover,
    button[data-testid="stSidebarCollapseButton"]:hover {
        border-color: #2997ff !important;
        box-shadow: none !important;
    }
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 2rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
        max-width: 100% !important;
    }

    html, body, [class*="css"] {
        font-family: var(--ff) !important;
        background: var(--c-bg) !important;
        color: var(--c-t1) !important;
    }
    .stApp {
        background: var(--c-bg) !important;
    }

    /* ─── LIVE ANIMATED LOGO ─────────────────────────────────── */
    .vibe-logo-wrap {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        position: relative;
    }
    .vibe-animated-logo {
        display: block;
    }
    .orbit-group {
        transform-origin: 92px 92px;
        animation: orbitSpin 10s linear infinite;
    }
    @keyframes orbitSpin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .vbar {
        transform-origin: center bottom;
        animation: barBounce 1.8s ease-in-out infinite alternate;
    }
    .vbar.b1 { animation-delay: 0.1s; animation-duration: 2.1s; }
    .vbar.b2 { animation-delay: 0.4s; animation-duration: 1.7s; }
    .vbar.b3 { animation-delay: 0.2s; animation-duration: 2.4s; }
    .vbar.b4 { animation-delay: 0.5s; animation-duration: 1.9s; }
    .vbar.b5 { animation-delay: 0.3s; animation-duration: 2.2s; }

    @keyframes barBounce {
        0% { transform: scaleY(0.90); opacity: 0.8; }
        50% { transform: scaleY(1.10); opacity: 1.0; }
        100% { transform: scaleY(0.90); opacity: 0.8; }
    }

    /* ─── SIDEBAR BRAND HEADER ───────────────────────────────── */
    .sb-brand-header {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0 4px 12px 4px;
        margin-top: -32px !important;
        margin-bottom: 12px;
        border-bottom: 1px solid var(--c-border);
    }
    .sb-brand-info {
        display: flex;
        flex-direction: column;
        gap: 4px;
    }
    .sb-brand-name {
        font-size: 15px;
        font-weight: 600;
        letter-spacing: -0.3px;
        color: #ffffff;
        font-family: var(--fd);
    }
    .sb-brand-name span {
        color: var(--c-acc);
    }
    .sb-brand-tag {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.6px;
        text-transform: uppercase;
        color: var(--c-t2);
        font-family: var(--fm);
    }

    /* ─── SEARCH INPUT & PILLS THEME ─────────────────────────── */
    [data-testid="stSidebar"] div[data-baseweb="input"] {
        background: #272729 !important;
        border: 1px solid #333333 !important;
        border-radius: var(--r-input) !important;
        box-shadow: none !important;
        transition: all 0.25s ease !important;
    }
    [data-testid="stSidebar"] div[data-baseweb="input"]:focus-within {
        border-color: #2997ff !important;
        box-shadow: 0 0 0 2px #0071e3 !important;
        background: #272729 !important;
    }
    [data-testid="stSidebar"] div[data-baseweb="input"] input {
        color: #ffffff !important;
        font-family: var(--fm) !important;
        font-size: 14px !important;
        font-weight: 800 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
    }
    [data-testid="stSidebar"] div[data-testid="column"] button {
        background: #272729 !important;
        border: 1px solid #333333 !important;
        color: var(--c-t2) !important;
        font-family: var(--fm) !important;
        font-size: 11px !important;
        font-weight: 600 !important;
        padding: 4px 8px !important;
        border-radius: var(--r-pill) !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stSidebar"] div[data-testid="column"] button:hover {
        border-color: #2997ff !important;
        color: #2997ff !important;
        background: #2a2a2c !important;
        transform: translateY(-1px) !important;
    }

    /* ─── TOPBAR BANNER ──────────────────────────────────────── */
    .topbar {
        background: var(--c-s1);
        border: 1px solid var(--c-border);
        border-radius: var(--r-card);
        height: 52px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 20px;
        margin-bottom: 16px;
    }
    .tb-l { display: flex; align-items: center; gap: 12px; }
    .logo-t { font-family: var(--fd); font-size: 14px; font-weight: 600; letter-spacing: -0.3px; color: #fff; }
    .logo-t span { color: var(--c-acc); }
    .badge {
        font-size: 11px; font-weight: 700; color: var(--c-acc);
        background: var(--c-acc-dim); border: 1px solid rgba(41,151,255,0.25);
        padding: 4px 8px; border-radius: var(--r-chip); text-transform: uppercase;
    }
    .tb-r { display: flex; align-items: center; gap: 16px; font-family: var(--fm); font-size: 11.5px; }
    .ti-item { display: flex; flex-direction: column; align-items: flex-end; }
    .ti-l { color: var(--c-t3); font-size: 11px; text-transform: uppercase; }
    .ti-v { font-weight: 700; font-size: 12px; }
    .ti-n { color: var(--c-t3); font-size: 11px; max-width: 220px; text-align: right; }
    .ti-v.up { color: var(--c-g); }
    .ti-v.bl { color: var(--c-b); }
    .live-pill {
        display: flex; align-items: center; gap: 4px;
        background: var(--c-acc-dim); border: 1px solid rgba(41,151,255,0.25);
        padding: 4px 8px; border-radius: var(--r-chip); font-size: 11px; font-weight: 600; color: var(--c-acc);
    }
    .dot { width: 5px; height: 5px; background: var(--c-acc); border-radius: 50%; }

    /* ─── SIDEBAR GLASS & ZERO TOP PADDING ─────────────────────── */
    section[data-testid="stSidebar"] {
        background: var(--c-bg) !important;
        border-right: 1px solid var(--c-border) !important;
        padding-top: 0px !important;
    }
    div[data-testid="stSidebarHeader"] {
        padding: 8px 12px 0 12px !important;
        height: auto !important;
        min-height: 0px !important;
        background: transparent !important;
    }
    div[data-testid="stSidebarUserContent"] {
        padding-top: 0px !important;
        padding-left: 12px !important;
        padding-right: 12px !important;
    }
    .sb-card {
        background: var(--c-s2);
        border: 1px solid var(--c-border);
        border-radius: var(--r-card);
        padding: 12px 16px;
        margin-bottom: 12px;
        display: flex; flex-direction: column; gap: 8px;
    }
    .sb-card-title {
        font-size: 11px; font-weight: 700; letter-spacing: 0.8px;
        text-transform: uppercase; color: var(--c-t2);
        display: flex; align-items: center; gap: 8px;
    }

    /* ─── MARKET DATA STRIP ──────────────────────────────────── */
    .mds {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 12px;
        margin-bottom: 16px;
    }
    .md-cell {
        background: var(--c-s1);
        border: 1px solid var(--c-border);
        border-radius: var(--r-input);
        padding: 12px 16px;
        display: flex; flex-direction: column; gap: 4px;
        transition: all 0.2s;
    }
    .md-cell:hover {
        border-color: var(--c-border-h);
        background: var(--c-s2);
    }
    .md-label {
        font-size: 11px; font-weight: 700; letter-spacing: 0.8px;
        text-transform: uppercase; color: var(--c-t3);
    }
    .md-val {
        font-family: var(--fm); font-size: 20px; font-weight: 800; color: #fff;
    }
    .md-delta {
        font-family: var(--fm); font-size: 11px; font-weight: 600;
    }
    .md-delta.up { color: var(--c-g); }
    .md-delta.dn { color: var(--c-r); }
    .md-delta.nt { color: var(--c-t3); }

    /* ─── NĂM MÀU BẢNG GIÁ VIỆT NAM ──────────────────────────── */
    /* Lớp do `mau_bang_gia.MauGia.lop_css` chọn — đừng gán tay ở đây.
       Tím và xanh lam chỉ xuất hiện khi ĐỌC ĐƯỢC biên độ thật của đúng
       phiên đó từ bảng giá sở; không đọc được thì chỉ còn ba màu. Lý do
       đầy đủ nằm trong docstring của `mau_bang_gia.py`. */
    .bg-tran { color: var(--c-p) !important; }   /* tím      — giá TRẦN   */
    .bg-tang { color: var(--c-g) !important; }   /* xanh lá  — tăng       */
    .bg-tc   { color: var(--c-a) !important; }   /* vàng cam — tham chiếu */
    .bg-giam { color: var(--c-r) !important; }   /* đỏ       — giảm       */
    .bg-san  { color: var(--c-san) !important; }   /* xanh lam — giá SÀN    */
    .bg-kb   { color: var(--c-t3) !important; }  /* xám      — chưa biết  */

    /* ─── CARDS & HEADERS ────────────────────────────────────── */
    .card {
        background: var(--c-s1);
        border: 1px solid var(--c-border);
        border-radius: var(--r-card);
        overflow: hidden;
        margin-bottom: 12px;
    }
    .ch {
        display: flex; justify-content: space-between; align-items: center;
        padding: 12px 16px; border-bottom: 1px solid var(--c-border);
    }
    .cht { font-family: var(--fd); font-size: 12.5px; font-weight: 600; letter-spacing: -0.2px; color: var(--c-t1); display: flex; align-items: center; gap: 8px; }
    .chs { font-size: 11px; color: var(--c-t3); font-family: var(--fm); }
    .sym-r { display: flex; align-items: center; gap: 8px; padding: 12px 16px 0 16px; }
    .sym-n { font-family: var(--fm); font-size: 18px; font-weight: 800; color: var(--c-t1); }
    .ptag { font-size: 11px; font-weight: 700; background: var(--c-acc-dim); border: 1px solid rgba(41,151,255,0.3); color: var(--c-acc); padding: 4px 8px; border-radius: var(--r-chip); }
    .stag { font-size: 11px; font-weight: 600; background: var(--c-r-dim); border: 1px solid rgba(255,90,80,0.25); color: var(--c-r); padding: 4px 8px; border-radius: var(--r-chip); font-family: var(--fm); }
    .su-kien { font-size: 12px; line-height: 1.5; color: var(--c-t2); padding: 0 16px; margin-bottom: 8px; }

    /* ─── DEBATE STREAM ──────────────────────────────────────── */
    .debate {
        height: 385px; overflow-y: auto; padding: 12px 16px;
        display: flex; flex-direction: column; gap: 8px;
    }
    .mb {
        border-radius: var(--r-input); padding: 12px 12px; font-size: 12px; line-height: 1.5;
    }
    .mb.bull { background: rgba(48,209,88,0.06); border: 1px solid rgba(48,209,88,0.14); border-left: 3px solid var(--c-g); }
    .mb.bear { background: rgba(255,90,80,0.06); border: 1px solid rgba(255,90,80,0.14); border-left: 3px solid var(--c-r); }
    .mb.devil { background: rgba(255,159,10,0.06); border: 1px solid rgba(255,159,10,0.16); border-left: 3px solid var(--c-o); }
    .mb.mst { background: rgba(201,108,246,0.06); border: 1px solid rgba(201,108,246,0.18); border-left: 3px solid var(--c-p); }
    .mh { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }
    .mn { font-size: 11px; font-weight: 800; text-transform: uppercase; }
    .mn.bull { color: var(--c-g); } .mn.bear { color: var(--c-r); } .mn.mst { color: var(--c-p); } .mn.devil { color: var(--c-o); }
    .mt { font-size: 11px; color: var(--c-t3); font-family: var(--fm); }
    .mb-b { color: var(--c-t2); font-size: 11.5px; }

    /* ─── QUICK SIGNALS 2x2 ──────────────────────────────────── */
    .sig-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .sig-item { background: var(--c-s1); border: 1px solid var(--c-border); border-radius: var(--r-input); padding: 8px 8px; display: flex; flex-direction: column; gap: 4px; }
    .sig-lbl { font-size: 11px; color: var(--c-t3); text-transform: uppercase; font-weight: 700; }
    .sig-val { font-family: var(--fm); font-size: 11px; font-weight: 800; color: var(--c-t1); }
    .sig-val.pos { color: var(--c-g); } .sig-val.neu { color: var(--c-b); } .sig-val.neg { color: var(--c-r); }
    .sig-sub { font-size: 11px; color: var(--c-t2); line-height: 1.3; }

    /* ─── AGENT ROWS ─────────────────────────────────────────── */
    .a-row { display: flex; justify-content: space-between; align-items: center; padding: 4px 8px; background: var(--c-s1); border-radius: var(--r-input); border: 1px solid var(--c-border); font-size: 11px; }
    .a-lbl { color: var(--c-t2); font-weight: 500; }
    .a-st { font-weight: 700; font-size: 11px; }
    .a-st.ok { color: var(--c-g); } .a-st.ac { color: var(--c-p); } .a-st.wn { color: var(--c-o); }
    .a-st.xam { color: #919191; }

    /* ─── TABS ───────────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px; background: var(--c-s1); padding: 4px 8px;
        border-radius: var(--r-input); border: 1px solid var(--c-border);
    }
    .stTabs [data-baseweb="tab"] {
        height: 32px; border-radius: var(--r-chip); color: var(--c-t3);
        font-weight: 600; font-size: 0.78rem; padding: 0 12px;
    }
    .stTabs [aria-selected="true"] {
        background: transparent !important; color: var(--c-acc) !important;
        border-bottom: 2px solid var(--c-acc) !important; font-weight: 700 !important;
    }

    /* ─── ACTION BUTTON ──────────────────────────────────────── */
    .stButton > button[kind="primary"] {
        background: #2997ff !important;
        color: #000000 !important; font-weight: 800 !important; font-size: 0.85rem !important;
        border: none !important; border-radius: var(--r-pill) !important; padding: 12px !important;
        text-transform: uppercase; box-shadow: none !important;
    }

    /* ─── APPLE: CHỮ · BO GÓC · NÚT (BƯỚC 263) ───────────────── */
    /* Tiêu đề: weight 600, chữ hơi khít. Số: cùng bộ chữ, chữ số đều
       bề ngang (tabular-nums) để cột số thẳng hàng. */
    h1, h2, h3, h4, h5, h6, [data-testid="stHeading"] {
        font-family: var(--fd) !important;
        font-weight: 600 !important;
        letter-spacing: -0.28px !important;
    }
    .tb-r, .ti-v, .md-val, .md-delta, .chs, .sym-n, .stag, .mt, .sig-val,
    .sb-brand-tag, [style*="var(--fm)"], [data-testid="stMetricValue"],
    [data-testid="stTable"] td, [data-testid="stSidebar"] div[data-baseweb="input"] input {
        font-variant-numeric: tabular-nums;
    }
    div[data-baseweb="input"], div[data-baseweb="base-input"],
    div[data-baseweb="textarea"], div[data-baseweb="select"] > div {
        border-radius: var(--r-input) !important;
    }
    [data-testid="stExpander"], [data-testid="stExpander"] details {
        border-radius: var(--r-card) !important;
    }
    .stButton > button, .stDownloadButton > button, .stFormSubmitButton > button,
    [data-testid="stSidebar"] div[data-testid="column"] button {
        border-radius: var(--r-pill) !important;
        transition: transform 0.1s ease, border-color 0.2s ease, background 0.2s ease !important;
    }
    .stButton > button:active, .stDownloadButton > button:active, .stFormSubmitButton > button:active,
    [data-testid="stSidebar"] div[data-testid="column"] button:active {
        transform: scale(0.95) !important;
    }
    </style>
""", unsafe_allow_html=True)

# ── SỔ LỆNH GIẤY — nguồn DUY NHẤT cho mọi con số hiệu quả trên giao diện ──
# Bản cũ dựng bốn ô KPI và một vị thế ACB +7,77% bê từ ui_prototype.html (nhánh
# bịa LUÔN chạy trên cloud). Nay: không đọc được sổ thì nói "chưa có dữ liệu".
# Sổ THẬT là Google Sheets (BƯỚC 175, khối `so_lenh` bên dưới `_doc_so_ban_tin`).
# Ngưỡng mua của app = ngưỡng của đường giao dịch ảo, NHẬP từ `paper_trading`
# (`BUY_THRESHOLD`), chỉ đọc. Thanh trượt "Ngưỡng mua" (mặc định 50, đường thật
# 62) đã gỡ ở BƯỚC 172 theo Q12: người dùng 09/10/2026 xác nhận nó không có tác
# dụng, và phán quyết vào lệnh giao cho agent (lộ trình B6), không phải "cứ điểm
# cao là mua". Gác: tests/test_no_fabricated_data.py::
# test_app_nguong_mua_chi_doc_tu_paper_trading.


def _so(gia_tri, dinh_dang="{:,.2f}"):
    """Số thật, hoặc dấu gạch. KHÔNG BAO GIỜ là một con số thay thế."""
    return "—" if gia_tri is None else dinh_dang.format(gia_tri)


# BƯỚC 275: ba bộ đọc dưới đây dùng CHUNG một kết nối đã xác thực và mỗi tab MỘT lần đọc
# (`google_sheets_sync.backend_doc_chung`), hạn đệm 30 phút thay cho 5 phút, và nút "Đọc lại sổ" ở
# thanh bên (`_lam_moi_so`) bỏ qua hạn ấy. Chỉ ĐỌC: backend dùng chung nổ khi bị gọi ghi.
import google_sheets_sync as _gss_doc


@st.cache_data(ttl=_gss_doc.TTL_DOC_APP, show_spinner=False)
def _doc_nhat_ky():
    """Nhật ký "vì sao" từ Google Sheets — CHỈ ĐỌC (BƯỚC 141).

    Đọc thẳng hai tab (`nhat_ky` + trạng thái của `trades`), không kéo cả bảng
    quyết định. `None` = kho ngoài chưa cấu hình; `[]` = chưa có dòng nào.
    Sổ `.db` ở máy đứng yên từ 20/08 nên KHÔNG phải nguồn của nhật ký.
    """
    import google_sheets_sync as _gss
    return _gss.load_nhat_ky_from_google_sheets(_gss.backend_doc_chung())


@st.cache_data(ttl=_gss_doc.TTL_DOC_APP, show_spinner=False)
def _doc_so_ban_tin():
    """`decisions` + `trades` + `nhat_ky` (+ `hau_kiem`, BƯỚC 205) từ Google Sheets — CHỈ ĐỌC (BƯỚC 174).

    Cho tab "Bản tin". `None` = kho ngoài chưa cấu hình. Sổ `.db` ở máy đứng yên
    từ 20/08 nên KHÔNG phải nguồn của bản tin.
    """
    import google_sheets_sync as _gss
    return _gss.load_so_ban_tin_from_google_sheets(_gss.backend_doc_chung())


@st.cache_data(ttl=_gss_doc.TTL_DOC_APP, show_spinner=False)
def _doc_ke_hoach():
    """Kế hoạch vào lệnh agent ĐÃ GHI lúc quét, tab `ke_hoach` — CHỈ ĐỌC (BƯỚC 198).

    `None` = kho ngoài chưa cấu hình; `[]` = chưa có dòng nào. Bảng kế hoạch của
    mã đang xem (tab Vị thế) là bản tính TRỰC TIẾP; bảng này là bản GHI tại ngày nến.
    """
    import google_sheets_sync as _gss
    return _gss.load_ke_hoach_from_google_sheets(_gss.backend_doc_chung())


@st.cache_data(ttl=_gss_doc.TTL_DOC_APP, show_spinner=False)
def _doc_lua_chon():
    """Tab `lua_chon` — lệnh ảo CỦA NGƯỜI DÙNG (BƯỚC 343), CHỈ ĐỌC. `None` = kho ngoài chưa cấu hình."""
    import sheets_store as _ss
    b = _gss_doc.backend_doc_chung()
    return None if b is None else _ss.doc_lua_chon(b)


def _lam_moi_so():
    """Nút "Đọc lại sổ": xoá ba bản đệm của app VÀ bản đã đọc dùng chung, lượt vẽ kế đọc lại Sheets."""
    _gss_doc.lam_moi_doc()
    _doc_nhat_ky.clear()
    _doc_so_ban_tin.clear()
    _doc_ke_hoach.clear()
    _doc_lua_chon.clear()


# Sổ lệnh cho tab "Vị thế" và "Lịch sử giao dịch" (BƯỚC 175): CÙNG lần đọc (cùng
# bộ nhớ đệm) với tab Bản tin, KHÔNG đường đọc Sheets thứ hai, KHÔNG rơi về
# sổ ở máy. Kho chưa cấu hình -> `so_lenh_loi` nói thẳng, danh sách rỗng.
from so_lenh_app import SoLenhApp as _SoLenhApp, dung_so_lenh as _dung_so_lenh
import so_lenh_app as _sla
try:
    _so_lenh = _dung_so_lenh(_doc_so_ban_tin())
    so_lenh_loi = _so_lenh.loi
except Exception as _e:
    _so_lenh = _SoLenhApp((), (), (), None, None)
    so_lenh_loi = f"lỗi đọc sổ lệnh: {type(_e).__name__}: {_e}"
real_open_trades = list(_so_lenh.vi_the_mo)
so_lenh_perf = _so_lenh.hieu_qua
so_lenh_dong = len(_so_lenh.lenh_dong)
so_lenh_tat_ca = list(_so_lenh.tat_ca)


@st.cache_data(ttl=1800, show_spinner=False)
def _vni_cho_ban_tin():
    """Bảng VN-INDEX kèm MA50 của bộ lọc (`get_vni_df`: cache trên đĩa trước, mạng
    khi cache rỗng). Có thể đứng sau phiên mới nhất — khi đó bản tin tự nói "chưa
    có nến ngày D" thay vì dùng nến cũ."""
    import market_filter as _mf
    return _mf.get_vni_df()


def _bang_nhat_ky(dong_nk):
    """Dòng nhật ký -> bảng hiện, qua `nhat_ky_vi_sao.dong_hien_thi`.

    Không tính lại số nào: lãi ròng, R, alpha là số nhật ký ĐÃ GHI (gác AST
    cấm phép tính trong hàm này). Ô thiếu hiện dấu gạch.
    """
    import nhat_ky_vi_sao as _nkv
    hang = []
    for d in dong_nk:
        h = _nkv.dong_hien_thi(d, d.get("trang_thai_lenh"))
        hang.append({
            "Mã": h["Mã"], "Trạng thái": h["Trạng thái"],
            "Tín hiệu": h["Tín hiệu"] or "—", "Vào": h["Vào"] or "—",
            "Giá vào": _so(h["Giá vào"], "{:,.0f}"),
            "Cắt lỗ ban đầu": _so(h["Cắt lỗ ban đầu"], "{:,.0f}"),
            "Rủi ro": _so(h["Rủi ro %"], "{:.2f}%"),
            "Điểm": _so(h["Điểm"], "{:.0f}"),
            "VN-INDEX so MA50": _so(h["VN-INDEX so MA50 %"], "{:+.2f}%"),
            "Ra": h["Ra"] or "—", "Lý do ra": h["Lý do ra"] or "—",
            "Lãi ròng": _so(h["Lãi ròng %"], "{:+.2f}%"),
            "R": _so(h["R"], "{:+.2f}R"),
            "Alpha": _so(h["Alpha"], "{:+.2f}"),
            "Hậu kiểm máy": h["Hậu kiểm máy"] or "—",
        })
    return pd.DataFrame(hang)


def _mau_dau(o):
    """Xanh = dương, đỏ = âm, theo DẤU của chuỗi đã định dạng; 0 và gạch để trơn."""
    s = str(o)
    if s.startswith("+") and s.strip("+0.,%R"):
        return "color: #30d158; font-weight: 600"
    if s.startswith("-"):
        return "color: #ff5a50; font-weight: 600"
    return ""


@st.cache_data(ttl=3600, show_spinner=False)
def _gia_cho_so_bai_hoc(cac_ma, tu_ngay, den_ngay):
    """Giá đóng cửa (VNĐ) của các mã sổ bài học cần để xét ngành và cắt lỗ sát.

    CÓ ĐỆM và chỉ chạy khi người dùng bấm nút: mỗi mã một lần tải qua
    `load_stock_data` (cùng đường với phần còn lại của app, cũng có đệm), mốc
    đầu cố định cho cả danh sách nên khoá đệm không đổi theo từng lệnh. Không
    bao giờ gọi trong vòng lặp từng lệnh. Trả (giá, mã không tải được).
    """
    import san_giao_dich as _sg
    import so_bai_hoc as _sbh
    # Vòng gom giá dùng chung với phần chạy B1 (BƯỚC 204): app chỉ đưa bộ tải có đệm.
    return _sbh.gia_tu_bo_tai(
        cac_ma, lambda m: load_stock_data(m, tu_ngay, den_ngay, _sg.san_cua(m, den_ngay))[:2])


def _bang_bai_hoc(cac_bai_hoc):
    """Bài học -> bảng hiện, qua `so_bai_hoc.dong_bang`. Không tính lại số nào."""
    import so_bai_hoc as _sbh
    hang = []
    for b in cac_bai_hoc:
        h = _sbh.dong_bang(b)
        hang.append({
            "Mã": h["Mã"], "Ra": h["Ra"] or "—", "Kết quả": h["Kết quả"],
            "Lãi ròng": _so(h["Lãi ròng %"], "{:+.2f}%"),
            "Nguyên nhân chính": h["Nguyên nhân chính"],
            "Thị trường": _so(h["Thị trường %"], "{:+.2f}"),
            "Ngành": _so(h["Ngành %"], "{:+.2f}"),
            "Riêng mã/tín hiệu": _so(h["Riêng mã/tín hiệu %"], "{:+.2f}"),
            "Chi phí": _so(h["Chi phí %"], "{:+.2f}"),
            "Gap": h["Gap"] or "—", "Cắt lỗ sát": h["Cắt lỗ sát"],
            "Còn thiếu": h["Còn thiếu"] or "—",
        })
    return pd.DataFrame(hang)


def _bang_dong_gop(tong_hop):
    """Đóng góp trung bình mỗi phần -> bảng hiện, qua `so_bai_hoc.bang_dong_gop`."""
    import so_bai_hoc as _sbh
    hang = []
    for h in _sbh.bang_dong_gop(tong_hop):
        ktc = h["KTC 95%"]
        hang.append({
            "Phần": h["Phần"], "TB mọi lệnh": _so(h["TB mọi lệnh"], "{:+.2f}"),
            "KTC 95%": "—" if ktc is None else f"[{ktc[0]:+.2f} ; {ktc[1]:+.2f}]",
            "Số lệnh": _so(h["Số lệnh"], "{:.0f}"),
            "TB lệnh THUA": _so(h["TB lệnh THUA"], "{:+.2f}"),
            "Số lệnh THUA": _so(h["Số lệnh THUA"], "{:.0f}"),
        })
    return pd.DataFrame(hang)


@st.cache_data(show_spinner=False)
def _doc_kho_tien_le():
    """Phần MÔ PHỎNG của kho tiền lệ ý 5 — tệp JSON trong repo (BƯỚC 215), CHỈ ĐỌC."""
    import tien_le as _tl
    from pathlib import Path as _P
    return _tl.doc_kho(json.loads((_P(__file__).parent / _tl.DUONG_KHO).read_text(encoding="utf-8")))


def _khoi_tien_le(dong, nk):
    """Tiền lệ của MỘT lệnh nhật ký (ý 5, BƯỚC 216) — CHỈ ĐỂ HIỆN.

    Kho = phần mô phỏng (tệp trong repo) + lệnh THẬT đã đóng của chính nhật ký đang hiện
    (`nk`, không thêm đường đọc Sheets). Mọi phép tính ở `tien_le` (hàm thuần); hàng rào
    ngày ra < ngày vào nằm ở đó. Lỗi đọc → một dòng caption, không sập tab.
    """
    import tien_le as _tl
    st.markdown("**Tiền lệ**")
    if not dong.get("entry_date"):
        st.caption("Lệnh chưa khớp — chưa có ngày vào để tra tiền lệ.")
        return
    try:
        _kho = list(_doc_kho_tien_le()) + [t for t in (_tl.tu_dong_nhat_ky(d) for d in nk or []) if t]
        _kq = _tl.tom_tat(_kho, dong.get("entry_score"), _tl.vni_cua_dong(dong), dong["entry_date"])
    except Exception as _e:
        st.caption(f"⚠️ Chưa tra được tiền lệ — {type(_e).__name__}: {_e}")
        return
    for _d in _tl.dong_hien(_kq):
        st.markdown(f"- {_d}")
    st.caption(_tl.NHAN_HIEN)


def _khoi_so_bai_hoc(nk, nk_loi):
    """Khối "Sổ bài học" của tab Lịch sử giao dịch (BƯỚC 167) — CHỈ HIỆN.

    Dùng dòng nhật ký `_doc_nhat_ky()` đã đọc, không đọc Sheets lần hai. Giá
    (ngành, cắt lỗ sát) chỉ tải khi người dùng bấm nút, qua hàm có đệm
    `_gia_cho_so_bai_hoc`. Mọi lỗi hiện cảnh báo, không làm sập tab.
    """
    import so_bai_hoc as _sbh
    st.markdown("##### 📚 Sổ bài học — vì sao mỗi lệnh ảo thắng hoặc thua")
    st.caption(
        "Lãi ròng của mỗi lệnh đã đóng tách thành: **thị trường chung** (VN-INDEX cùng "
        "khoảng giữ lệnh) + **ngành** (các mã cùng ngành hơn/kém thị trường) + **riêng "
        "mã/tín hiệu** + **chi phí** (phí môi giới, Sở, thuế; cận dưới). Nguyên nhân "
        "chính = phần âm nhất của lệnh thua, phần dương nhất của lệnh thắng. "
        "**ĐỀ XUẤT, chưa đo** — xem `docs/STATE.md` BƯỚC 167. “Tín hiệu sai” chỉ là cách "
        "GỌI phần riêng mã/tín hiệu khi nó gây ra một lệnh thua; một lệnh không "
        "chứng minh được điều đó.")
    if nk_loi or not nk:
        st.info("Chưa có nhật ký để rút bài học (xem khối nhật ký ngay trên).")
        return
    if st.button("📥 Tải giá để xét ngành và cắt lỗ sát", key="bai_hoc_tai_gia"):
        st.session_state["bai_hoc_co_gia"] = True
    gia, gia_thieu = None, []
    if st.session_state.get("bai_hoc_co_gia"):
        _ma, _tu = _sbh.ma_can_gia(nk), _sbh.tu_ngay_tai_gia(nk, start_str_phan_tich)
        if _ma and _tu:
            try:
                with st.spinner(f"Tải giá {len(_ma)} mã…"):
                    gia, gia_thieu = _gia_cho_so_bai_hoc(tuple(_ma), _tu, end_str)
            except Exception as _e:
                gia = None
                st.warning(f"⚠️ Chưa tải được giá — {type(_e).__name__}: {_e}")
    nhan_quyen, nhan_quyen_loi = _nhan_quyen_cho_hien()
    if nhan_quyen_loi:
        st.warning(f"⚠️ Chưa đọc được nhãn sự kiện quyền — {nhan_quyen_loi}. Cờ Gap bên dưới CHƯA loại lệnh lệch thang giá.")
    elif nhan_quyen is None:
        st.caption("Cờ Gap chưa đọc nhãn sự kiện quyền: bấm “Tải giá để soát sự kiện quyền” ở khối soát bên dưới "
                   "để lệnh lệch thang giá (SU_KIEN_TRONG_LUC_GIU) không bị đếm là gap.")
    try:
        bh = _sbh.bai_hoc_cho_so(nk, gia, nhan_su_kien=nhan_quyen)
    except Exception as _e:
        st.warning(f"⚠️ Chưa dựng được sổ bài học — {type(_e).__name__}: {_e}")
        return
    try:
        # Tiêu chí ra khỏi giai đoạn B (BƯỚC 169): MỘT dòng, cùng hàm với chuông
        # `tools/chuong_bai_hoc.py`. App chỉ in, không tính.
        st.caption(_sbh.cau_tieu_chi_b(
            _sbh.do_phu_bai_hoc(_sbh.lenh_dong_tu_nhat_ky(nk), nk, end_str),
            chi_thay_dong_nhat_ky=True))
    except Exception as _e:
        st.warning(f"⚠️ Chưa đo được tiêu chí B — {type(_e).__name__}: {_e}")
    th = bh["tong_hop"]
    if gia is None:
        st.caption("Chưa tải giá: cột **Ngành** và **Cắt lỗ sát** nói “chưa đủ dữ liệu”. "
                   "Bấm nút trên để tải (mất vài chục giây).")
    elif gia_thieu:
        st.caption(f"Không tải được giá {len(gia_thieu)} mã: {', '.join(gia_thieu)}.")
    if bh["n_dong_cho_nua_dong"]:
        st.caption(f"{bh['n_dong_cho_nua_dong']} lệnh sổ đã đóng nhưng nhật ký chưa điền "
                   "nửa ĐÓNG — bài học có sau lượt quét kế tiếp.")
    if not bh["bai_hoc"]:
        st.info("Chưa có lệnh đóng nào có bài học.")
        return
    st.dataframe(_bang_bai_hoc(bh["bai_hoc"]).style.map(
                     _mau_dau, subset=["Lãi ròng", "Thị trường", "Ngành",
                                       "Riêng mã/tín hiệu", "Chi phí"]),
                 width="stretch", hide_index=True)
    st.caption(f"{th['n']} lệnh: {th['n_thang']} thắng · {th['n_thua']} thua · "
               f"{th['n_hoa']} hoà. Gap {th['n_gap']}/{th['n_gap_xet']} lệnh xét được · "
               f"cắt lỗ sát {th['n_cat_lo_sat']}/{th['n_cat_lo_sat_xet']} lệnh xét được "
               f"(cửa sổ {_sbh.N_PHIEN_SAU_THOAT} phiên sau ngày ra, ĐỀ XUẤT chưa đo).")
    if th["cau_luu_y"]:
        st.warning(th["cau_luu_y"])
    _c1, _c2 = st.columns(2)
    with _c1:
        st.markdown("**Nguyên nhân chính, tách thắng/thua**")
        st.dataframe(pd.DataFrame(_sbh.bang_nguyen_nhan(th)),
                     width="stretch", hide_index=True)
        if th["n_khong_phan_ra"]:
            st.caption(f"{th['n_khong_phan_ra']} lệnh chưa phân rã được (chưa có rổ chuẩn).")
    with _c2:
        st.markdown("**Đóng góp trung bình mỗi phần (điểm %/lệnh)**")
        st.dataframe(_bang_dong_gop(th), width="stretch", hide_index=True)
        st.caption(f"Cột Ngành và Riêng mã chỉ tính {th['n_co_nganh']} lệnh tách được ngành.")


@st.cache_data(ttl=3600, show_spinner=False)
def _nen_cho_su_kien_quyen(cac_ma, tu_ngay, den_ngay):
    """Nến (mở, thấp, cao; VNĐ) của nguồn giá HÔM NAY cho các mã có lệnh (BƯỚC 176).

    CÓ ĐỆM và chỉ chạy khi người dùng bấm nút: mỗi mã một lần qua `load_stock_data`
    (cùng đường với phần còn lại của app). Trả (nến theo mã, mã không tải được).
    """
    import san_giao_dich as _sg
    import su_kien_quyen as _skq
    nen, thieu = {}, []
    for m in cac_ma:
        _d, _tt, _ = load_stock_data(m, tu_ngay, den_ngay, _sg.san_cua(m, den_ngay))
        if _tt != "OK" or _d is None or _d.empty:
            thieu.append(m)
            continue
        nen[m] = _skq.dung_nen(_d["time"], _d["open"], _d["low"], _d["high"],
                               price_multiplier(_d))
    return nen, thieu


def _nhan_quyen_cho_hien():
    """({id: lý do} lệnh ĐÃ ĐÓNG mang nhãn `SU_KIEN_TRONG_LUC_GIU`, lỗi) cho lớp HIỆN (BƯỚC 276, C10(b)).

    CHỈ đọc nhãn khi người dùng ĐÃ bấm nút tải giá của khối soát sự kiện quyền (cùng đệm
    `_nen_cho_su_kien_quyen`, không tải thêm): chưa bấm thì (None, ""). Tải hỏng thì (None, lỗi) —
    không bao giờ đoán nhãn. Chỉ ĐỔI CÁCH HIỆN cờ Gap và dòng "gap/trượt giá"; sổ không bị chạm.
    """
    if not st.session_state.get("su_kien_quyen_co_gia"):
        return None, ""
    import su_kien_quyen as _skq
    try:
        _ma, _tu = _skq.pham_vi_tai(_so_lenh.vi_the_mo, _so_lenh.lenh_dong)
        if not _ma or _tu is None:
            return {}, ""
        _nen, _ = _nen_cho_su_kien_quyen(tuple(_ma), _tu, end_str)
        return _skq.id_su_kien_trong_luc_giu(_so_lenh.lenh_dong, _nen), ""
    except Exception as _e:
        return None, f"{type(_e).__name__}: {_e}"


def _khoi_su_kien_quyen():
    """Khối "Soát sự kiện quyền" của tab Lịch sử giao dịch (BƯỚC 176) — CHỈ GẮN NHÃN.

    Chạy `su_kien_quyen` cho lệnh của `_so_lenh`. Giá chỉ tải khi người dùng bấm
    nút. Không ghi sổ. Khối này chỉ HIỆN nhãn; việc LOẠI lệnh khỏi điều kiện dừng
    (BƯỚC 182, Q14) do `run_daily` và chuông C5 tự tính, không đi qua app.
    Mọi lỗi hiện cảnh báo.
    """
    import su_kien_quyen as _skq
    st.markdown("##### 🧮 Soát sự kiện quyền trong lúc giữ lệnh")
    st.caption("Lệnh có sự kiện quyền trong lúc giữ mang lãi/lỗ GIẢ (giá sổ chưa điều chỉnh). Từ BƯỚC 182, lệnh tiến-về-trước ĐÃ ĐÓNG mang nhãn SU_KIEN_TRONG_LUC_GIU bị LOẠI khỏi mẫu của điều kiện dừng cổng C5 (Q14); lệnh KHONG_KIEM_DUOC và LECH_KHAC ở lại. Bảng dưới chỉ HIỆN nhãn. Nhãn của lệnh MÔ PHỎNG không đọc được thành sự kiện trong lúc giữ: giá sổ của chúng đã điều chỉnh tới ngày ghi sổ (ĐO 26, BƯỚC 193); điều kiện dừng không dùng chúng.")
    if so_lenh_loi or not (_so_lenh.vi_the_mo or _so_lenh.lenh_dong):
        st.info(so_lenh_loi or "Sổ chưa có lệnh nào để soát.")
        return
    if st.button("📥 Tải giá để soát sự kiện quyền", key="su_kien_quyen_tai_gia"):
        st.session_state["su_kien_quyen_co_gia"] = True
    if not st.session_state.get("su_kien_quyen_co_gia"):
        st.caption("Chưa tải giá. Bấm nút trên để so giá vào/ra của sổ với nguồn giá "
                   "hôm nay (mất vài chục giây).")
        return
    try:
        _ma, _tu = _skq.pham_vi_tai(_so_lenh.vi_the_mo, _so_lenh.lenh_dong)
        if not _ma or _tu is None:
            st.info("Chưa có lệnh nào đã khớp để soát.")
            return
        with st.spinner(f"Tải giá {len(_ma)} mã…"):
            _nen, _thieu = _nen_cho_su_kien_quyen(tuple(_ma), _tu, end_str)
        _dong = _skq.soi_so(_so_lenh.vi_the_mo, _so_lenh.lenh_dong, _nen)
    except Exception as _e:
        st.warning(f"⚠️ Chưa soát được — {type(_e).__name__}: {_e}")
        return
    _dem = _skq.tom_tat(_dong)
    st.caption(" · ".join(f"{k}: {v}" for k, v in _dem.items()))
    if _thieu:
        st.caption(f"Không tải được giá {len(_thieu)} mã: {', '.join(_thieu)}.")
    _khac = [d for d in _dong if d.ket_qua.trang_thai != _skq.SACH]
    if not _khac:
        st.success("Không lệnh nào có dấu hiệu lệch cơ sở giá.")
        return
    st.dataframe(pd.DataFrame([{
        "Lệnh": d.id, "Mã": d.ma, "Vào": d.ngay_vao or "—", "Ra": d.ngay_ra or "—",
        "Trạng thái lệnh": "ĐÓNG" if d.da_dong else "MỞ",
        "f vào": _so(d.ket_qua.he_so_vao, "{:.3f}"),
        "f ra": _so(d.ket_qua.he_so_ra, "{:.3f}"),
        "Nhãn": d.ket_qua.trang_thai, "Lý do": d.ket_qua.ly_do} for d in _khac]),
        width="stretch", hide_index=True)


def _khoi_ke_hoach_da_ghi():
    """Khối "Kế hoạch vào lệnh đã ghi" của tab Lịch sử giao dịch (BƯỚC 198, B6 phần 2).

    CHỈ ĐỌC tab `ke_hoach` và sổ lệnh đã đọc (`_so_lenh`). Mọi số là số ĐÃ GHI lúc
    quét: khối này không lập lại kế hoạch nào (gác AST). Mọi lỗi hiện cảnh báo.
    """
    import so_ke_hoach as _skh
    st.markdown("##### 🗂️ Kế hoạch vào lệnh agent đã ghi lúc quét")
    st.caption(
        "Mỗi lượt quét, agent ghi MỘT kế hoạch cho mỗi mã có điểm ≥ ngưỡng mua (kể cả mã "
        "bị cổng của sổ chặn), khoá theo mã và ngày nến — có từ 15/10/2026 (BƯỚC 195). Đây "
        "là phán quyết TẠI ngày nến, không tính lại trên giá hôm nay; bảng kế hoạch của mã "
        "đang xem ở tab Vị thế thì tính trực tiếp. Phán quyết CHỈ ĐỂ HIỆN (ĐO 25): sổ lệnh "
        "ảo không làm theo nó. Cột “Sổ ảo” là lệnh sổ ảo mở cho cùng tín hiệu, hoặc lý do "
        "sổ KHÔNG mở lệnh (nguyên văn bảng quyết định); dấu gạch là không tìm thấy cả hai. "
        f"Đọc từ Google Sheets, làm mới mỗi {_gss_doc.TTL_DOC_APP // 60} phút.")
    try:
        _ds, _loi = _doc_ke_hoach(), None
    except Exception as _e:
        _ds, _loi = None, f"{type(_e).__name__}: {_e}"
    if _loi:
        st.warning(f"⚠️ Chưa đọc được kế hoạch đã ghi — {_loi}")
        return
    if _ds is None:
        st.info("Kho ngoài (Google Sheets) chưa cấu hình — kế hoạch chỉ ghi trên kho ấy.")
        return
    if not _ds:
        st.info("Chưa có kế hoạch nào được ghi.")
        return
    _ngay = sorted({_skh.khoa_tin_hieu("", d["signal_date"])[1] for d in _ds}, reverse=True)
    _chon = st.selectbox("Ngày nến", options=["Tất cả"] + _ngay, index=1,
                         key="ke_hoach_ngay")
    _lenh = {} if so_lenh_loi else _skh.noi_lenh(_so_lenh.tat_ca)
    try:
        _sbt_kh = _doc_so_ban_tin()
    except Exception:
        _sbt_kh = None
    _qd = {} if so_lenh_loi or _sbt_kh is None else _skh.noi_quyet_dinh(_sbt_kh["quyet_dinh"])
    _hang = []
    for d in _ds:
        _k = _skh.khoa_tin_hieu(d["symbol"], d["signal_date"])
        if _chon != "Tất cả" and _k[1] != _chon:
            continue
        h = _skh.dong_hien_thi(d, _lenh.get(_k), _qd.get(_k))
        _hang.append({
            "Ngày nến": h["Ngày nến"] or "—", "Mã": h["Mã"],
            "Điểm": _so(h["Điểm"], "{:.1f}"),
            "Phán quyết": _kh.HIEN_THI.get(h["Phán quyết"], (h["Phán quyết"] or "—",))[0],
            "Vùng chờ": ("—" if h["Vùng chờ"] is None
                         else f"{h['Vùng chờ'][0]:,.0f} – {h['Vùng chờ'][1]:,.0f}"),
            "Cắt lỗ cấu trúc": _so(h["Cắt lỗ cấu trúc"], "{:,.0f}"),
            "Rủi ro": _so(h["Rủi ro %"], "{:.1f}%"),
            "Kéo giãn": _so(h["Kéo giãn ATR"], "{:.1f} ATR"),
            "Giá đóng": _so(h["Giá đóng"], "{:,.0f}"),
            "Hiệu lực": _so(h["Hiệu lực (phiên)"], "{:.0f} phiên"),
            "Sổ ảo": "chưa đọc được" if so_lenh_loi else (h["Sổ ảo"] or "—"),
            "Ghi lúc": h["Ghi lúc"] or "—",
            "Lý do": " · ".join(h["Lý do"]) or "—",
        })
    st.dataframe(pd.DataFrame(_hang), width="stretch", hide_index=True)
    _pb = sorted({d["phien_ban"] for d in _ds if d.get("phien_ban")})
    st.caption(f"{len(_hang)} kế hoạch. Phiên bản bộ lập kế hoạch: {'; '.join(_pb) or '—'}."
               + (f" Cột “Sổ ảo” chưa đọc được — {so_lenh_loi}" if so_lenh_loi else ""))


def _nap_san_dau_cli():
    """Nạp `tools/san_dau.py` theo ĐƯỜNG DẪN (tên `san_dau` là của module gốc). Nó là bản chuẩn để tái lập;
    tab chỉ gọi `bang_cho_app` của nó, KHÔNG viết lại phép tính nào (BƯỚC 257, đặc tả mục 10.1 và quyết định 4d)."""
    import importlib.util
    duong = pathlib.Path(__file__).resolve().parent / "tools" / "san_dau.py"
    spec = importlib.util.spec_from_file_location("san_dau_cli", duong)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@st.cache_data(ttl=1800, show_spinner=False)
def _chay_san_dau():
    """Phát lại sân đấu TRONG BỘ NHỚ: sổ lệnh + kế hoạch + quyết định ĐỦ CỘT từ Google Sheets (chỉ đọc), giá tải
    thẳng (không ghi cache, không ghi file). Chỉ chạy khi người dùng bấm nút; có đệm để lần rerun sau không tải lại.
    Trả `{"loi": chữ}` khi thiếu đầu vào — nói thiếu gì, không hiện số."""
    import google_sheets_sync as _gss
    so = _doc_so_ban_tin()
    qd = _gss.load_quyet_dinh_san_dau_from_google_sheets()
    kh = _doc_ke_hoach()
    if so is None or qd is None or kh is None:
        return {"loi": "kho ngoài (Google Sheets) chưa cấu hình: không có sổ lệnh để phát lại"}
    cli = _nap_san_dau_cli()
    try:
        return cli.bang_cho_app(so["lenh"], qd, kh)
    except cli.KhongDocDuoc as e:
        return {"loi": f"chưa dựng được bảng — thiếu đầu vào: {e}"}


def _khoi_san_dau():
    """Tab "🏟️ Sân đấu" (BƯỚC 257, Lát 4 của C1; `docs/thiet-ke-c1-san-dau.md` mục 10.1) — CHỈ ĐỌC, CHỈ IN.

    Nhiều phương án bóng chạy song song, mỗi phương án một tài khoản ảo, so với rổ và với đường thật phát lại.
    Không nút ghi, không đẩy Sheets, không ghi file; KTC luôn kèm độ phủ đo được (chuỗi do `san_dau` ghép, tab
    không tự ghép). Không đọc sổ ứng viên của tầng 3: phương án bóng không có đường lên bản.
    """
    import san_dau as _sd
    st.markdown("##### 🏟️ Sân đấu — các phương án bóng chạy song song")
    st.warning(f"🏟️ {_sd.BIEU_NGU}")
    st.caption(
        "Mỗi phương án là một đường thật phát lại (bộ máy sổ lệnh THẬT trên các quyết định đã ghi) với ĐÚNG MỘT "
        "luật khác, có tài khoản ảo riêng. Phương án không bao giờ lên bản và không tính vào K của tab Kiểm định "
        "chiến lược. Bảng tính lại TRONG BỘ NHỚ khi bấm nút (đọc sổ lệnh, quyết định và kế hoạch từ Google Sheets, "
        "tải giá trực tiếp); bản chuẩn để tái lập là `tools/san_dau.py bang`. Đơn vị: điểm phần trăm vốn.")
    if st.button("📥 Tải giá và phát lại sân đấu", key="san_dau_chay"):
        st.session_state["san_dau_da_bam"] = True
    if not st.session_state.get("san_dau_da_bam"):
        st.info("Chưa phát lại. Bấm nút trên (mất khoảng 1–2 phút: tải giá của các mã có quyết định).")
        return
    try:
        with st.spinner("Phát lại các tài khoản…"):
            kq = _chay_san_dau()
    except Exception as _e:
        st.warning(f"⚠️ Chưa dựng được bảng sân đấu — {type(_e).__name__}: {_e}")
        return
    if "loi" in kq:
        st.warning(f"⚠️ {kq['loi']}")
        return
    b = kq["bang"]
    hien = _sd.bang_cho_tab(b)
    st.caption(f"Cửa sổ kế toán {b['tu_ngay']} → {b['ngay_cuoi']} ({len(b['phien'])} phiên); "
               f"{b['mang_sang']} vị thế mang sang chép từ sổ thật vào MỌI tài khoản. "
               + " · ".join(kq["ghi_chu"]))
    if kq["ma_thieu_gia"]:
        st.caption(f"Không tải được giá {len(kq['ma_thieu_gia'])} mã: {', '.join(kq['ma_thieu_gia'])}.")
    st.markdown("**Mỗi hàng một tài khoản**")
    st.dataframe(pd.DataFrame(hien["tai_khoan"]), width="stretch", hide_index=True)
    st.markdown("**Phương án so với đường thật phát lại (thước 2)**")
    st.dataframe(pd.DataFrame(hien["so_voi_duong_that"]), width="stretch", hide_index=True)
    st.markdown("**Hai khối nhãn dữ liệu — không cộng vào nhau**")
    st.dataframe(pd.DataFrame(hien["khoi"]), width="stretch", hide_index=True)
    for g in hien["ghi_chu"]:
        st.caption(g)
    st.markdown("**Đường vốn cộng dồn**")
    dv = _sd.duong_von(b)
    st.line_chart(dv, color=_sd.mau_duong_von(dv))
    cau = _sd.cau_trung_duong_that(_sd.ten_trung_duong_that(dv))
    if cau:
        st.caption(cau)


def _nen_lua_chon(ma, tu_ngay):
    """Nến ĐÃ ĐÓNG của `ma` cho tab lệnh ảo; None khi CHƯA bấm “Tải giá” hoặc lượt tải lỗi."""
    if not st.session_state.get("lua_chon_co_gia"):
        return None
    import lua_chon_nguoi_dung as _lc
    import san_giao_dich as _sg
    df, tt, _ = load_stock_data(ma, tu_ngay, end_str, _sg.san_cua(ma, end_str))
    if tt != "OK" or df is None or df.empty:
        return None
    return _lc.nen_da_dong(df, now_vn())


def _ghi_lua_chon(hanh_dong, ma):
    """Thêm MỘT dòng vào tab `lua_chon` của Sheets thật, đọc MỚI ngay trước khi ghi."""
    import lua_chon_nguoi_dung as _lc
    import sheets_store as _ss
    b = _gss_doc.get_backend()
    if b is None:
        raise _lc.TuChoi("Kho ngoài (Google Sheets) chưa cấu hình nên không ghi được.")
    return _lc.ghi(lambda: _ss.doc_lua_chon(b), lambda d: _ss.them_lua_chon(b, d),
                   hanh_dong, ma, now_vn, _nen_lua_chon)


def _khoi_ban_so_voi_agent():
    """Tab "🆚 Bạn so với agent" (D4): người dùng tự ghi lệnh ẢO và xem chúng (BƯỚC 343), rồi bảng so (BƯỚC 344).

    Nút ghi chỉ có khi máy này bật khoá ghi; giá chỉ tải sau khi bấm nút, danh sách và bảng so mỗi thứ một nút.
    """
    import lua_chon_nguoi_dung as _lc
    import sheets_store as _ss
    import so_voi_agent as _sv
    from vn100_symbols import CUSTOM_WATCHLIST_SYMBOLS as _MA_CHON
    st.markdown("##### 🆚 Bạn so với agent — lệnh ảo của bạn")
    st.caption(_lc.CAU_LENH_AO)
    st.caption(_lc.CAU_T2)
    # BƯỚC 345: agent có được mở lệnh mới không — đọc sổ quyết định; nến VN-Index là chuỗi trang đã tải sẵn.
    try:
        _so = _doc_so_ban_tin()
        _nen_vn = _nen_ba_khung("VNINDEX", "HOSE", end_date)[0]
        _cau_agent = _sv.cau_dung_ngoai(None if _so is None else _so["quyet_dinh"],
                                        None if _nen_vn is None else _nen_vn["D"])
    except Exception:
        _cau_agent = _sv.CAU_KHONG_DOC_SO
    st.info(_cau_agent)
    if st.button("📥 Tải giá", key="lua_chon_tai_gia"):
        st.session_state["lua_chon_co_gia"] = True
    if _ss.cho_phep_ghi_lua_chon():
        # BƯỚC 345: ô "Mã" theo mã đang xem; đã chọn mã khác thì giữ tới khi mã đang xem đổi. Lượt chạy không vẽ tới
        # ô (`st.stop` vì lỗi giá) làm Streamlit bỏ giá trị của nó, khi ấy đặt lại theo mã đang xem.
        if st.session_state.get("lua_chon_ma_theo") != symbol or "lua_chon_ma" not in st.session_state:
            st.session_state["lua_chon_ma_theo"] = symbol
            st.session_state["lua_chon_ma"] = symbol if symbol in _MA_CHON else None
        _ma = st.selectbox("Mã", _MA_CHON, index=None, placeholder="Chọn mã", key="lua_chon_ma")
        _hanh_dong = None
        for _cot, _nhan, _hd in zip(st.columns(3), ("Mua ảo", "Bán ảo", "Huỷ lệnh chờ"),
                                    (_lc.MUA, _lc.BAN, _lc.HUY)):
            if _cot.button(_nhan, key=f"lua_chon_{_hd}", width="stretch", disabled=_ma is None):
                _hanh_dong = _hd
        if _hanh_dong:
            try:
                st.success(_lc.cau_da_ghi(_ghi_lua_chon(_hanh_dong, _ma)))
            except _lc.TuChoi as _e:
                st.error(str(_e))
            except Exception as _e:
                st.error(f"⚠️ Chưa ghi được — {type(_e).__name__}: {_e}")
            _doc_lua_chon.clear()
    else:
        st.caption(_lc.CAU_CHI_XEM)
    try:
        _dong = _doc_lua_chon()
    except Exception as _e:
        st.warning(f"⚠️ Chưa đọc được sổ lệnh của bạn — {type(_e).__name__}: {_e}")
        return
    if _dong is None:
        st.info("Kho ngoài (Google Sheets) chưa cấu hình nên chưa có sổ lệnh của bạn.")
        return
    if not _dong:
        st.info("Chưa có lệnh ảo nào.")
        st.caption("Bảng so với agent hiện ra sau lệnh mua đầu tiên của bạn.")
        return
    if not st.session_state.get("lua_chon_co_gia"):
        st.info(_lc.CAU_CHUA_TAI_GIA)
        st.dataframe(pd.DataFrame(_lc.bang_dong_tho(_dong)), width="stretch", hide_index=True)
        _khoi_so_voi_agent(_dong)
        return
    _nen = {}
    with st.spinner("Tải giá…"):
        for _m in sorted({str(d["symbol"]) for d in _dong}):
            _tu = _lc.tu_ngay_tai_gia(_dong, _m)
            if _tu:
                _nen[_m] = _nen_lua_chon(_m, _tu)
    _ket = _lc.dien_bien(_dong, _nen)
    _bang = _lc.cac_bang(_ket, now_vn())
    _thieu = [_m for _m, _n in _nen.items() if not _n]
    if _thieu:
        st.warning(f"⚠️ Chưa tải được giá: {', '.join(_thieu)}. Lệnh của các mã này chưa biết đã khớp chưa.")
    for _ten, _khoa, _rong in (("Chờ khớp", "cho_khop", "Không có lệnh nào chờ khớp."),
                               ("Đang giữ", "dang_giu", "Không giữ mã nào."),
                               ("Đã bán", "da_ban", "Chưa có lệnh nào đã bán.")):
        st.markdown(f"**{_ten}**")
        if _bang[_khoa]:
            st.dataframe(pd.DataFrame(_bang[_khoa]), width="stretch", hide_index=True)
        else:
            st.caption(_rong)
    st.caption("Lệnh đang giữ chưa được tính vào kết quả nào.")
    if _bang["khong_khop"]:
        st.markdown("**Đã huỷ / không khớp**")
        st.dataframe(pd.DataFrame(_bang["khong_khop"]), width="stretch", hide_index=True)
    for _cau in _ket.bo_qua:
        st.warning(f"⚠️ Bỏ qua {_cau}.")
    _khoi_so_voi_agent(_dong)


#: Bảng so (BƯỚC 344): ít luồng và đệm lâu để nhẹ tay với điểm cuối công khai, không khoá; nến đã đóng đổi mỗi ngày
#: một lần.
_SO_LUONG_BANG_SO = 3


@st.cache_data(ttl=1800, show_spinner=False)
def _tai_gia_bang_so(cac_ma, tu_ngay, den_ngay):
    """(giờ bắt đầu tải, {mã: khung giá}) cho bảng so; mã tải hỏng thì VẮNG. Không gọi `st` trong luồng."""
    import concurrent.futures
    import san_giao_dich as _sg

    def _mot(ma):
        try:
            kq = VNStockCollectorAgent().collect(ma, tu_ngay, den_ngay, exchange=_sg.san_cua(ma, den_ngay))
        except Exception:
            return ma, None
        df = kq.get("df")
        return ma, df if kq.get("status") == "OK" and df is not None and len(df) else None

    gio = now_vn()
    with concurrent.futures.ThreadPoolExecutor(max_workers=_SO_LUONG_BANG_SO) as ho:
        ra = list(ho.map(_mot, cac_ma))
    return gio, {ma: df for ma, df in ra if df is not None}


@st.cache_data(ttl=1800, show_spinner=False)
def _su_kien_bang_so(cac_ma, sau_ngay, toi_ngay):
    """{mã: sự kiện quyền} có `sau_ngay` < ngày GDKHQ <= `toi_ngay`, đọc TỪNG mã (một lượt cho nhiều mã bị cắt ở
    100 dòng). Một mã hỏng thì NÉM: lỗi không được đệm, và không bao giờ thành "không có cổ tức"."""
    import concurrent.futures
    ra = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=_SO_LUONG_BANG_SO) as ho:
        for d in ho.map(lambda ma: _lsk.lay_nhieu([ma], sau_ngay, toi_ngay), cac_ma):
            ra.update(d)
    return ra


def _khoi_so_voi_agent(dong):
    """Khối "So với agent" (BƯỚC 344) — CHỈ HIỆN. Giá 71 mã và sự kiện quyền chỉ tải sau nút riêng.

    Bấm lại nút là tải mới. Phép so nằm ở `so_voi_agent` (hàm thuần); ở đây chỉ đọc và hiện.
    """
    import lua_chon_nguoi_dung as _lc
    import so_voi_agent as _sv
    import su_kien_quyen as _skq
    from vn100_symbols import CUSTOM_WATCHLIST_SYMBOLS as _MA_CHON
    st.markdown("##### So với agent")
    if st.button("📊 So với agent", key="so_agent_chay"):
        st.session_state["so_agent_da_bam"] = True
        _tai_gia_bang_so.clear()
        _su_kien_bang_so.clear()
    if not st.session_state.get("so_agent_da_bam"):
        st.caption(f"Chưa so. Bấm nút trên để tải giá {len(_MA_CHON)} mã và sự kiện quyền.")
        return
    if so_lenh_loi:
        st.warning(f"⚠️ Chưa so được — {so_lenh_loi}")
        return
    try:
        ngay_dau = _lc.ngay_mua_dau(dong)
        if ngay_dau is None:
            st.info("Chưa có lệnh mua nào còn hiệu lực, nên chưa có kỳ so.")
            return
        with st.spinner(f"Tải giá {len(_MA_CHON)} mã và sự kiện quyền…"):
            gio, khung = _tai_gia_bang_so(tuple(_MA_CHON), _sv.ngay_bat_dau_tai(ngay_dau), end_str)
            nen = {m: _lc.nen_da_dong(df, gio) for m, df in khung.items()}
            trong_ky = [t for t in _sv.lenh_agent_trong_ky(so_lenh_tat_ca, ngay_dau) if t.status == "CLOSED"]
            id_quyen = _skq.id_su_kien_trong_luc_giu(trong_ky, {
                m: _skq.dung_nen(df["time"], df["open"], df["low"], df["high"], price_multiplier(df))
                for m, df in khung.items()})
            try:
                su_kien = _su_kien_bang_so(tuple(sorted({t.symbol for t in trong_ky})), ngay_dau, end_str)
            except Exception:
                su_kien = None
        ket = _sv.so_sanh(lenh_nguoi_dung=_lc.dien_bien(dong, nen).lenh, lenh_agent=so_lenh_tat_ca,
                          nhat_ky=_doc_so_ban_tin()["nhat_ky"], nen=nen, su_kien=su_kien, id_quyen=id_quyen,
                          ngay_dau=ngay_dau, tong_ma=len(_MA_CHON))
    except Exception as _e:
        st.warning(f"⚠️ Chưa dựng được bảng so — {type(_e).__name__}: {_e}")
        return
    st.dataframe(pd.DataFrame(_sv.bang(ket)), width="stretch", hide_index=True)
    st.caption(_sv.cau_gio_tai(gio))
    st.markdown(_sv.cau_phan_quyet(ket))
    st.caption(_sv.cau_khong_tinh(ket))
    for _cau in _sv.canh_bao(ket):
        st.warning(f"⚠️ {_cau}")
    with st.expander("Cách tính và giới hạn", expanded=False):
        st.markdown("\n".join(f"- {_cau}" for _cau in _sv.ghi_chu(ket)))


def _tip(chuoi) -> str:
    """Chuỗi an toàn để nhét vào thuộc tính `title="..."`.

    Nội dung tooltip có phần bê nguyên thông báo lỗi từ thư viện ngoài, mà
    một dấu nháy kép trong đó là đủ để cắt đứt thẻ HTML và làm hỏng cả
    thanh tiêu đề.
    """
    return (str(chuoi).replace("&", "&amp;").replace('"', "&quot;")
            .replace("<", "&lt;").replace(">", "&gt;"))


# ── VN-INDEX cho topbar ────────────────────────────────────────────
# Ô này viết cứng dấu gạch "—" từ ngày dựng giao diện: nó không đọc gì nên
# không bao giờ có số. `market_filter.chi_so_moi_nhat()` ưu tiên MẠNG (khác
# `get_vni_df()` của bộ lọc, vốn ưu tiên cache trên đĩa) và luôn trả kèm
# NGÀY PHIÊN — nhãn hiện ngày cạnh con số để một phiên cũ không thể giả
# dạng phiên mới. TTL 5 phút: đủ tươi trong phiên, đủ thưa để Streamlit vẽ
# lại không kéo theo một cú gọi mạng.
@st.cache_data(ttl=300, show_spinner=False)
def _vnindex_topbar():
    try:
        from market_filter import chi_so_moi_nhat
        return chi_so_moi_nhat()
    except Exception as e:
        return {"dong_cua": None, "thay_doi": None, "phan_tram": None,
                "ngay": None, "nguon": None,
                "loi": f"{type(e).__name__}: {str(e)[:80]}"}


_vni = _vnindex_topbar()
if _vni.get("dong_cua") is None:
    _vni_nhan, _vni_val, _vni_lop = "VN-Index", "—", "bg-kb"
    _vni_tip = f"Không lấy được VN-INDEX — {_vni.get('loi') or 'không rõ lý do'}"
else:
    # Chỉ số không có trần/sàn, nên gọi không kèm bảng giá: hàm tự tụt
    # xuống ba màu. Dung sai theo ĐƠN VỊ CHỈ SỐ, không phải đơn vị giá.
    _vni_mau = _mbg.mau_cho_phien(
        _vni["dong_cua"],
        _vni["dong_cua"] - (_vni.get("thay_doi") or 0.0),
        dung_sai=_mbg.DUNG_SAI_CHI_SO)
    _vni_ngay = _vni["ngay"] or ""
    _vni_nhan = f"VN-Index · {_vni_ngay[8:10]}/{_vni_ngay[5:7]}" if _vni_ngay else "VN-Index"
    _vni_lop = _vni_mau.lop_css
    _vni_val = (f"{_vni['dong_cua']:,.2f} "
                f"<span style=\"font-size:11px;font-weight:600;\">"
                f"{_vni_mau.mui_ten} {_so(_vni.get('phan_tram'), '{:+.2f}%')}"
                f"</span>")
    _vni_tip = (f"VN-INDEX phiên {_vni_ngay} — nguồn: {_vni.get('nguon')}. "
                f"Đây là phiên GẦN NHẤT lấy được; nó không mặc định là "
                f"hôm nay.")

# ── 1. COMPACT TOPBAR ──────────────────────────────────────────────
# Chú thích cạnh ô "Sổ lệnh (net)" (BƯỚC 271): chỉ chữ, KHÔNG đổi số, KHÔNG in số "đã loại".
_chu_thich_so_lenh = _sla.chu_thich_o_so_lenh(_so_lenh.lenh_dong)
_chu_thich_so_lenh_html = (f'<span class="ti-n">{_chu_thich_so_lenh}</span>'
                           if _chu_thich_so_lenh else '')
topbar_logo_html = get_animated_logo_html(size=28, uid="tb")
st.markdown(
    f'<div class="topbar">'
    f'<div class="tb-l">'
    f'{topbar_logo_html}'
    f'<div class="logo-t">VIBE <span>STOCK</span> TERMINAL</div>'
    f'<span class="badge">Multi-Agent AI v5.0</span>'
    f'</div>'
    f'<div class="tb-r">'
    f'<div class="ti-item" title="{_tip(_vni_tip)}">'
    f'<span class="ti-l">{_vni_nhan}</span>'
    f'<span class="ti-v {_vni_lop}">{_vni_val}</span></div>'
    f'<div class="ti-item"><span class="ti-l">Sổ lệnh (net)</span>'
    f'<span class="ti-v">{_so(so_lenh_perf.total_net_pct if so_lenh_perf else None, "{:+.2f}%")}</span>'
    f'{_chu_thich_so_lenh_html}</div>'
    f'<div class="ti-item" title="Ngưỡng mua của đường giao dịch ảo '
    f'(paper_trading.BUY_THRESHOLD) — chỉ đọc, không chỉnh được trên app.">'
    f'<span class="ti-l">Ngưỡng mua (đường ảo)</span><span class="ti-v bl">'
    f'{BUY_THRESHOLD:.1f} pts</span></div>'
    # Truoc day pill nay noi "Sheets Synced" kem cham xanh, trong khi
    # app.py khong he import sheets_store va chua bao gio goi trang_thai().
    # Cung ho voi market_filter.status() bao active=True trong khi cong
    # dong cung. Kiem that can mot cu goi mang moi lan render, nen o day
    # chi noi dung thu minh biet: chua kiem.
    f'<div class="live-pill">Sheets: chưa kiểm</div>'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True
)

# ── Data Helper Functions ──────────────────────────────────────────
@st.cache_data(ttl=300)
def nen_noi_phien(ticker: str, ngay: str):
    """Nến 30 phút của ĐÚNG ngày `ngay`. Trả (DataFrame | None, lý do lỗi).

    Trả lý do thay vì nuốt lỗi: giao diện phải phân biệt được "hôm nay chưa
    có nến nào" với "không lấy được nến". Hai thứ đó nhìn giống nhau nếu chỉ
    trả None.

    Lọc lại theo ngày vì nguồn trả dư — xin một ngày mà nhận về 12 nến gồm
    cả phiên hôm trước, trong khi một phiên HOSE chỉ có 9 nến 30 phút.
    """
    try:
        import canh_bao_noi_phien as _cb
        import intraday_data as _idd
        d = _idd.tai(ticker, ngay, ngay, "30m", dung_cache=False)
        return _cb.loc_dung_ngay(d, ngay), None
    except Exception as e:
        return None, f"{type(e).__name__}: {str(e)[:90]}"


@st.cache_data(ttl=300)
def load_stock_data(ticker, start, end, exch="HOSE"):
    try:
        res = VNStockCollectorAgent().collect(ticker, start, end, exchange=exch)
        quality = res.get("quality")
        warns = [i.message for i in quality.warnings] if quality is not None else []
        # bia-ok: nhanh `except` ngay duoi tra "FAILED", nen thieu khoa
        # `status` ma tra "OK" la khong nhat quan. Thuoc Phase 2C: sua o
        # day truoc khi cong chat luong du lieu duoc bat se lam giao dien
        # va so lenh noi hai chuyen khac nhau ve cung mot phien.
        return res.get("df"), res.get("status", "OK"), warns
    except Exception:
        return None, "FAILED", []


# BƯỚC 280 (phần C): biểu đồ ngày (180 ngày) và ô cấu trúc Dow (1.095 ngày) từng là hai lượt tải riêng của
# CÙNG một mã. Nay tải MỘT lần cửa sổ rộng rồi cắt `n` nến cuối cho biểu đồ (`gia_mot_lan`, cùng phép đếm
# của `collect`), CHỈ khi lượt tải do nguồn đầu chuỗi phục vụ; không thì tải theo đường cũ.
# BƯỚC 288 (người dùng chọn *"C: một lượt Entrade (Recommended)"*): cửa sổ rộng là 1.583 ngày của nến tuần/tháng và
# đi chuỗi `chuoi_cho_app` — Entrade có KHỬ TRÙNG (hai nến một ngày ở lịch sử cũ, `nguon_gia_cong_khai`) — nên biểu
# đồ ngày, ô Dow VÀ nến tuần/tháng chung MỘT lượt tải. Nến ngày/Dow giữ y nguyên nến `run_daily` chấm (đo 71/71 mã
# giống từng byte); nến tuần/tháng của cổ phiếu chuyển từ VNDirect sang Entrade (chỉ để hiện). `collect` mặc định,
# `run_daily` và backtest không đổi.
@st.cache_data(ttl=300)
def load_stock_data_nguon(ticker, start, end, exch="HOSE"):
    """Như `load_stock_data` nhưng đi chuỗi `chuoi_cho_app` và trả thêm TÊN NGUỒN đã phục vụ (bộ thứ tư)."""
    try:
        import nguon_gia_cong_khai as _ngk_app
        res = VNStockCollectorAgent().collect(ticker, start, end, exchange=exch,
                                              chuoi=_ngk_app.chuoi_cho_app(ticker))
        quality = res.get("quality")
        warns = [i.message for i in quality.warnings] if quality is not None else []
        # bia-ok: bản sao NGUYÊN VĂN mặc định của `load_stock_data` ngay trên (cùng lý do, Phase 2C): hai hàm phải
        # nói cùng một chuyện về cùng một phiên, nên không đổi mặc định ở MỘT trong hai chỗ.
        return res.get("df"), res.get("status", "OK"), warns, res.get("source", "")
    except Exception:
        return None, "FAILED", [], ""


@st.cache_data(ttl=300)
def load_stock_data_cat(ticker, start, end, exch="HOSE"):
    """Như `load_stock_data(ticker, start, end, exch)` — cùng ba giá trị trả về — nhưng biểu đồ ngày, ô Dow và nến
    tuần/tháng chung MỘT lượt tải cửa sổ rộng nhất trong ba (BƯỚC 288; có đệm 300 giây)."""
    import gia_mot_lan as _g1l
    ngay_rong = max(days_back, _NGAY_LICH_DOW, _kt.NGAY_LICH_CHO_KHUNG_THANG)
    return _g1l.tai_mot_lan(load_stock_data_nguon, load_stock_data, ticker, start, end, exch, ngay_rong)

# Calculate RSI Helper
def calculate_rsi(series, period=14):
    # Thiếu dữ liệu thì trả None. Trả 50.0 là bịa một chỉ báo trung tính
    # rồi hiển thị nó như quan sát được.
    if len(series) < period + 1:
        return None
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    last_val = rsi.iloc[-1]
    return float(last_val) if not pd.isna(last_val) else None

# ── 2. SIDEBAR SETUP & CONTROLS ────────────────────────────────────
with st.sidebar:
    # Sidebar Brand Header with Live Animated Circular Logo
    sidebar_logo_html = get_animated_logo_html(size=44, uid="sb")
    st.markdown(
        f'<div class="sb-brand-header">'
        f'{sidebar_logo_html}'
        f'<div class="sb-brand-info"><div class="sb-brand-name">VIBE <span>STOCK</span></div><div class="sb-brand-tag">Terminal AI v5.0</div></div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="sb-card-title">🔍 Tìm kiếm mã CK</div>', unsafe_allow_html=True)
    target_sym = st.session_state.get("target_symbol", "ACB")
    c_s1, c_s2 = st.columns([2.2, 1.0])
    with c_s1:
        symbol = st.text_input("Mã CK", value=target_sym, label_visibility="collapsed").upper().strip()
    with c_s2:
        search_btn = st.button("Tìm", type="primary", width="stretch")

    st.caption("Mã theo dõi phổ biến:")
    quick_tickers = ["ACB", "SSI", "FPT", "HPG", "VNM", "BSR", "MWG", "DGC", "PNJ"]
    q_cols = st.columns(3)
    for idx, sym_pick in enumerate(quick_tickers):
        with q_cols[idx % 3]:
            btn_label = f"✓ {sym_pick}" if sym_pick == symbol else sym_pick
            if st.button(btn_label, key=f"q_{sym_pick}", width="stretch"):
                st.session_state["target_symbol"] = sym_pick
                st.rerun()

    if symbol != st.session_state.get("target_symbol"):
        st.session_state["target_symbol"] = symbol

    st.markdown('<div style="height: 6px;"></div>', unsafe_allow_html=True)

    st.markdown('<div class="sb-card-title">🎯 Tham số AI & Quản trị</div>', unsafe_allow_html=True)
    exchange = st.selectbox("Sàn giao dịch:", ["HOSE", "HNX", "UPCOM"], index=0)
    days_back = 180

    run_btn = st.button("⚡ KÍCH HOẠT MULTI-AGENT SCAN", type="primary", width="stretch")

    # Placeholders for Dynamic Quick Signals in Sidebar
    sig_container = st.container()

    # Trạng thái hệ thống — chỉ khẳng định thứ ĐO ĐƯỢC tại chỗ.
    # Bản cũ dán cứng "12ms · ONLINE · Q2/2026 · 3 Vòng · 39 Mẫu · SYNCED ·
    # Live · READY", không dòng nào đọc từ đâu. Riêng số mẫu post-mortem
    # lệch thực tế hơn 160 lần — file thật có 6.327 mẫu.
    _pm_path = pathlib.Path(__file__).parent / "sl_pattern_memory.json"
    _pm_n = None
    if _pm_path.exists():
        try:
            _pm_n = len(json.loads(_pm_path.read_text(encoding="utf-8")))
        except Exception:
            _pm_n = None
    _pm_bat = os.environ.get("POST_MORTEM_ENABLED") == "1"
    _pm_chi_tiet = "—" if _pm_n is None else f"{_pm_n:,} mẫu"
    _pm_trang_thai = "● BẬT" if _pm_bat else "● TẮT"

    def _hang(nhan, chi_tiet, trang_thai, lop="wn"):
        return (f'<div class="a-row"><span class="a-lbl">{nhan}</span>'
                f'<span style="font-size:11px;color:#919191;">{chi_tiet}</span>'
                f'<span class="a-st {lop}">{trang_thai}</span></div>')

    # MỌI dòng dưới đây ĐỌC trạng thái thật của lượt phân tích gần nhất.
    #
    # Bản cũ viết cứng "● chưa đo" cho bốn dòng — chúng không đọc gì cả, nên
    # nói sai ngay cả khi thành phần đó đang chạy tốt. Đo ngày 21/08/2026:
    # TradingView trả 15 chỉ báo, tin tức về 155 bài, Debate Council chạy đủ
    # vòng — cả ba đều bị bảng gắn nhãn "chưa đo".
    #
    # "Chưa chạy" khác "chưa đo": chưa chạy là chưa bấm nút, đọc được từ
    # session_state. Bảng không được nói gì hơn thế.

# ── 3. RUN ANALYSIS & FETCH REAL DATA ──────────────────────────────
end_date = now_vn()
start_date = end_date - timedelta(days=days_back)
start_str = start_date.strftime("%Y-%m-%d")
end_str = end_date.strftime("%Y-%m-%d")

# Cửa sổ dữ liệu cho PHÂN TÍCH tách khỏi cửa sổ cho BIỂU ĐỒ.
#
# `days_back = 180` (~124 phiên) là lựa chọn hiển thị, nhưng SMA200 cần 200
# phiên. Thiếu thì `_compute_local_indicators()` trả None cho SMA200, và
# trước 21/08/2026 giá trị VNĐ của TradingView nằm lại trong gói — agent xu
# hướng so 69,63 với 82.942 rồi trừ 2,0 điểm "Bear Market" cho MỌI mã.
#
# Nay `data_collectors` bỏ chỉ báo lệch đơn vị thay vì để lẫn, nên lỗi đó
# không còn. Nhưng bỏ đi cũng là mất một luật chấm điểm. Kéo dài cửa sổ
# phân tích để local tính nổi SMA200 thì luật đó sống lại, bằng đúng đơn vị
# của OHLCV. 420 ngày lịch ~ 285 phiên, dư so với 200.
NGAY_LICH_SU_PHAN_TICH = 420
start_str_phan_tich = (end_date - timedelta(days=NGAY_LICH_SU_PHAN_TICH)
                       ).strftime("%Y-%m-%d")

if run_btn or search_btn or "result" not in st.session_state or st.session_state.get("last_symbol") != symbol:
    with st.spinner(f"🤖 Đang quét dữ liệu Multi-Agent cho mã [{symbol}]..."):
        try:
            result = run_full_analysis(symbol, start_str_phan_tich, end_str, exchange)
            st.session_state["result"] = result
            st.session_state["last_symbol"] = symbol
        except Exception as e:
            st.error(f"❌ Lỗi khi chạy pipeline: {e}")
            st.stop()

result = st.session_state.get("result")

# ── Tuổi của sổ đọc từ Google Sheets + nút đọc lại (BƯỚC 275) ──────
# Giờ lấy từ lượt đọc thật gần nhất (`google_sheets_sync.doc_luc_gan_nhat`); hạn tự đọc lại là
# hằng số `TTL_DOC_APP` của cùng bộ đọc. Kho ngoài chưa cấu hình thì không vẽ gì (không có gì để đọc).
with st.sidebar:
    _gio_doc_so = _gss_doc.doc_luc_gan_nhat()
    if _gio_doc_so is not None:
        st.caption(f"📒 Sổ lệnh, nhật ký, kế hoạch và bản tin đọc từ Google Sheets lúc "
                   f"{_gio_doc_so:%H:%M} (giờ VN). Tự đọc lại sau {_gss_doc.TTL_DOC_APP // 60} phút; "
                   f"sổ chỉ đổi khi một lượt quét ghi vào.")
        if st.button("↻ Đọc lại sổ", key="doc_lai_so", width="stretch"):
            _lam_moi_so()
            st.rerun()

# ── Bảng trạng thái hệ thống: vẽ SAU khi đã có kết quả ────────────
#
# Streamlit chạy kịch bản từ trên xuống. Đặt bảng này trong khối
# `with st.sidebar:` ở đầu file thì nó vẽ TRƯỚC khi `run_full_analysis`
# chạy, nên ở đúng lượt vừa quét xong nó vẫn hiện "chưa chạy" — người
# dùng bấm quét, thấy kết quả hiện ra, mà bảng bên cạnh vẫn nói chưa
# chạy gì. `st.sidebar` dùng được ở bất cứ đâu, nên chỗ đúng của nó là
# sau khi `result` có giá trị.
with st.sidebar:
        _kq = st.session_state.get("result") or {}
        _nguon = " ".join(_kq.get("data_sources") or [])
        _bd = _kq.get("score_breakdown") or {}
        _da_chay = bool(_kq)

        def _chua_chay(dong):
            return _hang(dong, "—", "● chưa chạy", "wn")

        # ── Technical: sáu agent phân tích, đọc điểm thành phần thật ──
        if not _da_chay:
            _row_tech = _chua_chay("📈 Technical Agent")
        else:
            # Trừ "fundamental": nó có dòng riêng bên dưới, và đếm một
            # agent đọc báo cáo tài chính vào ô "Technical" là nói sai.
            _n_ind = len([k for k in (_kq.get("analyses") or {})
                          if k != "fundamental"])
            _row_tech = _hang(
                "📈 Technical Agent",
                f"trend {_bd.get('trend_score', '—')} · "
                f"vol {_bd.get('volume_score', '—')}",
                f"● {_n_ind} agent", "ac" if _n_ind else "wn")

        # ── Debate Council: đọc số vòng thật và mức điều chỉnh thật ──
        if not _da_chay:
            _row_debate = _chua_chay("⚔️ Debate Council")
        else:
            _dbt = _kq.get("debate") or {}
            _vong = len(_dbt.get("rounds") or [])
            _dc = _bd.get("debate_adjustment", 0) or 0
            _row_debate = _hang(
                "⚔️ Debate Council",
                f"{_vong} vòng · {_dc:+.1f} điểm" if _vong else "không chạy",
                "● BẬT" if _vong else "● TẮT", "ac" if _vong else "wn")

        # ── Agent Cơ Bản: đọc báo cáo tài chính thật ──
        #
        # Dòng này từng bị GỠ (21/08/2026) vì trong repo không có lớp nào
        # như vậy. Nay có `fundamental_agent.FundamentalAgent`, và mọi con
        # số dưới đây đọc từ kết quả chạy thật — kỳ báo cáo lấy từ nguồn
        # chứ không dán cứng "Q2/2026" như bản mockup.
        _fa = (_kq.get("analyses") or {}).get("fundamental") or {}
        if not _da_chay:
            _row_fa = _chua_chay("📑 Fundamental Agent")
        elif not _fa.get("available"):
            _row_fa = _hang(
                "📑 Fundamental Agent",
                (_fa.get("signals") or ["không đọc được"])[0]
                .lstrip("⚠️🟡 ")[:40],
                "● TẮT", "wn")
        else:
            _row_fa = _hang(
                "📑 Fundamental Agent",
                f"{_fa['xep_hang']} {_fa['diem']:.0f}/100 · BCTC {_fa['nam']}",
                "● BẬT", "ac")

        # ── Gói vnstock: hạng ĐANG CÓ HIỆU LỰC, không phải hạng đã mua ──
        #
        # Dòng này tồn tại vì ngày 22/08/2026 tài khoản đã lên Silver mà app
        # vẫn chạy như gói miễn phí: BCTC bị cắt còn 8/34 kỳ, hạn mức 60 thay
        # vì 300 req/phút. Không có lỗi nào, không cảnh báo nào — `vnai` nuốt
        # ImportError của package `vnii` rồi trả "free".
        #
        # Không dùng `_da_chay` làm điều kiện: hạng gói không phụ thuộc lượt
        # quét, và nó sai NGAY CẢ KHI chưa quét gì.
        try:
            import vnstock_goi as _vg
            _goi = _vg.kiem_goi()
            # BƯỚC 286: chữ, nhãn, MÀU và dòng cảnh báo cam do `vnstock_goi.hang_hop_app` quyết
            # định (test được không cần Streamlit). Gói vắng -> ô XÁM `xam`, không `?`, không cam.
            _goi_chu, _goi_nhan, _goi_lop, _goi_canh_bao = _vg.hang_hop_app(_goi)
            _row_goi = _hang("🎫 Gói vnstock", _goi_chu, _goi_nhan, _goi_lop)
        except Exception as _e:
            _goi = None
            _goi_canh_bao = ""
            _row_goi = _hang("🎫 Gói vnstock",
                             f"không kiểm được ({type(_e).__name__})",
                             "● ?", "wn")

        # ── TradingView: đọc từ ghi chú nguồn thật ──
        if not _da_chay:
            _row_tv = _chua_chay("📡 TradingView")
        else:
            _tv_ok = "[TradingView] Lấy dữ liệu" in _nguon
            _row_tv = _hang(
                "📡 TradingView",
                f"khuyến nghị {_kq.get('score_breakdown', {}).get('tv_bonus', 0):+d} đ"
                if _tv_ok else "không lấy được",
                "● BẬT" if _tv_ok else "● TẮT", "ac" if _tv_ok else "wn")

        st.markdown(
            '<div class="sb-card-title" style="margin-top: 12px;">'
            '🛰️ Trạng thái hệ thống AI</div>'
            '<div style="display:flex;flex-direction:column;gap:4px;">'
            + _hang("🧠 Post-Mortem Mem", _pm_chi_tiet, _pm_trang_thai,
                    "ac" if _pm_bat else "wn")
            + _row_tech
            + _row_fa
            + _row_debate
            + _row_tv
            + _row_goi
            + '</div>'
            + (f'<div style="font-size:11px;color:#ff9f0a;margin-top:8px;'
               f'line-height:1.45;">⚠️ {_goi_canh_bao}</div>'
               if _goi_canh_bao else '')
            # Ảnh hưởng bằng 0 phải được NÓI RA ngay cạnh dòng "● BẬT".
            # Một thành phần bật mà không tác động, nếu không ghi chú, đọc
            # y hệt một thành phần đang tham gia quyết định.
            + '<div style="font-size:11px;color:#919191;margin-top:8px;'
            'line-height:1.45;">Agent Cơ Bản đọc BCTC năm gần nhất khi có nguồn '
            '(hiện KHÔNG có: vnstock đã bị hãng gỡ 10/11/2026, chờ BƯỚC 265). '
            '<b>Ảnh hưởng lên điểm giao dịch: 0</b> — chưa CHẠY phép đo, '
            'không phải không đo được. Xem <code>fundamental_agent.py</code> '
            'và <code>experiment_fundamentals.py</code>.</div>',
            unsafe_allow_html=True)
if not result:
    st.info("👈 Nhấn nút **KÍCH HOẠT MULTI-AGENT SCAN** để bắt đầu.")
    st.stop()

df, _price_status, _quality_warnings = load_stock_data_cat(symbol, start_str, end_str, exchange)
if _price_status != "OK" or df is None or df.empty:
    st.error(f"⚠️ **Không thể kết nối dữ liệu giá cho mã {symbol}.** Vui lòng kiểm tra lại mã hoặc thử lại sau.")
    st.stop()

# ── 4. COMPUTE REAL DYNAMIC SIGNALS ────────────────────────────────
mult = price_multiplier(df)
latest_close = df['close'].iloc[-1]
prev_close = df['close'].iloc[-2] if len(df) > 1 else latest_close
change = latest_close - prev_close
pct_change = (change / prev_close) * 100 if prev_close else 0
high_p = df['high'].max()
low_p = df['low'].min()
avg_vol = int(df['volume'].mean())
# BƯỚC 284: ô "KL Trung Binh" ghi nhãn và tính giá trị theo CÙNG một cửa sổ; `avg_vol` (cả khung ~180
# phiên) vẫn là mẫu số của ô "Dòng tiền lớn" và không đổi.
SO_PHIEN_KL_TB = 20
avg_vol_20 = int(df['volume'].tail(SO_PHIEN_KL_TB).mean())

latest_close_fmt = latest_close * mult
change_fmt = change * mult
high_p_fmt = high_p * mult
low_p_fmt = low_p * mult
# ── NĂM MÀU BẢNG GIÁ ───────────────────────────────────────────────
#
# Bản cũ có hai màu và `is_up = change >= 0`, nên một phiên đứng giá được tô
# xanh và ghi "▲ +0 (+0.00%)" — đứng giá không phải tăng. Nó cũng không có
# cách nào nói TRẦN hay SÀN, hai trạng thái mà người xem bảng giá Việt Nam
# đọc trước tiên.
#
# Không tự suy ra trần bằng ngưỡng phần trăm. Đo 21/08/2026: SSI trần ở
# +6,96% còn SHS tăng +8,16% mà KHÔNG trần (HNX biên 10%, trần 16.100, đóng
# 15.900). Mọi ngưỡng cứng đều tô sai ít nhất một trong hai mã đó.
#
# Tham chiếu lấy từ bảng giá khi có, vì `close.iloc[-2]` KHÔNG phải giá
# tham chiếu vào ngày giao dịch không hưởng quyền.
@st.cache_data(ttl=180, show_spinner=False)
def _bang_gia(ma: str):
    return _mbg.doc_bang_gia(ma)


_ngay_nen = str(df["time"].iloc[-1])[:10] if "time" in df.columns else None
_mau = _mbg.mau_cho_phien(latest_close_fmt, prev_close * mult,
                          _ngay_nen, _bang_gia(symbol))
delta_cls = _mau.lop_css

# Từ đây trở đi phần trăm hiển thị là phần trăm SO VỚI THAM CHIẾU đang dùng,
# không phải so với `close.iloc[-2]`. Hai con số bằng nhau ở phiên thường và
# khác nhau ở phiên không hưởng quyền — dùng lẫn thì màu và số nói hai
# chuyện khác nhau về cùng một phiên.
if _mau.thay_doi is not None:
    change_fmt, pct_change = _mau.thay_doi, _mau.phan_tram

_hau_to = (f" · {_mau.nhan}"
           if _mau.ma in (_mbg.TRAN, _mbg.SAN, _mbg.THAM_CHIEU,
                          _mbg.KHONG_BIET) else "")
if _mau.thay_doi is None:
    delta_str = f"— chưa có tham chiếu{_hau_to}"
else:
    delta_str = (f"{_mau.mui_ten} {change_fmt:+,.0f} "
                 f"({pct_change:+.2f}%){_hau_to}")

# Tooltip là chỗ KIỂM lại màu. Một màu không nói được nó dựa trên số nào thì
# không ai bắt được lúc nó sai.
_mau_tip = f"Tham chiếu: {_so(_mau.tham_chieu, '{:,.0f}')} đ"
if _mau.biet_bien_do:
    _mau_tip += (f" · trần {_mau.tran:,.0f} · sàn {_mau.san:,.0f}")
else:
    _mau_tip += " · KHÔNG biết biên độ, nên không kết luận trần/sàn"
_mau_tip += f" · nguồn: {_mau.nguon}"
if _mau.ghi_chu:
    _mau_tip += f" · {_mau.ghi_chu}"

# Real RSI (14)
real_rsi = calculate_rsi(df['close'], period=14)
rsi_txt = _so(real_rsi, "{:.1f}")
rsi_cls = ("neu" if real_rsi is None
           else "neg" if real_rsi >= 70 else "pos" if real_rsi <= 40 else "neu")

# Real Smart Money Flow %
last_vol = df['volume'].iloc[-1]
vol_flow_ratio = (last_vol / avg_vol - 1.0) * 100 if avg_vol > 0 else 0.0
vol_flow_str = f"+{vol_flow_ratio:.1f}%" if vol_flow_ratio >= 0 else f"{vol_flow_ratio:.1f}%"
vol_flow_cls = "pos" if vol_flow_ratio >= 0 else "neg"

score = result["final_score"]

# ── PHA WYCKOFF — đọc cấu trúc giá thật ──────────────────────────────
#
# Ô này từng hiện "Pha C — Wyckoff Spring" cho MỌI mã có điểm ≥ 60; ngày
# 21/08/2026 nhãn bị gỡ vì không có phân tích nào đứng sau, và thay bằng
# "Vùng điểm ≥ 60 (điểm cuối, không phải pha Wyckoff)". Nay nó đọc từ
# `pha_wyckoff.doc_pha()`, tức là từ tương quan giá–khối lượng.
#
# `doc_pha` trả "Chưa đủ bằng chứng" khá thường xuyên, và đó KHÔNG phải
# lỗi: pha B của tích luỹ và pha B của phân phối trông giống hệt nhau,
# nên gán hướng ở đó là bịa. Đừng "sửa" bằng cách nới ngưỡng cho ra nhãn
# đẹp hơn — đó đúng là cách cái nhãn cũ ra đời.
wy = doc_pha(df, mult)
dyn_phase_short = wy.nhan_ngan
dyn_phase_full = wy.nhan_day
phase_cls = {"tang": "pos", "giam": "neg"}.get(wy.huong, "neu")

# KẾ HOẠCH VÀO LỆNH (BƯỚC 173, mốc B6) — CHỈ ĐỂ HIỆN. ĐO 25 (BƯỚC 179): kết cục B,
# chưa phân biệt được với mua mọi tín hiệu ở giá mở cửa phiên sau.
#
# Điểm CHỌN mã; module này phán quyết ĐIỂM VÀO (người dùng 09/10/2026, Q12:
# "không phải cứ điểm cao là mua"). Dưới ngưỡng mua thì THEO DÕI. Đủ ngưỡng thì
# MUA NGAY / CHỜ VÙNG / BỎ QUA / CHƯA LẬP ĐƯỢC kèm lý do. Bản cũ in "MUA 30%"
# cho mọi điểm qua ngưỡng, và nhánh "MUA THĂM DÒ" KHÔNG BAO GIỜ tới được
# (ngưỡng 62 > 60 nên mọi điểm qua ngưỡng đã rơi vào `score >= 60.0`).
#
# Sổ lệnh ảo KHÔNG làm theo phán quyết này: mã đạt ngưỡng chỉ còn qua các
# cổng riêng của sổ (`PaperTradingJournal.consider_entry`: VN-INDEX, chất
# lượng dữ liệu, mã đang giữ, trần vốn); qua đủ thì khớp ở giá mở cửa phiên
# sau.
#
# SÀN tra theo MÃ (`san_giao_dich`, BƯỚC 143), không theo ô chọn sàn ở thanh
# bên: ô ấy mặc định HOSE nhưng MSR là UPCoM (10/10/2026). Ô chọn chỉ là đường
# lui khi mã không có trong bảng. Sàn quyết định BƯỚC GIÁ dùng để làm tròn.
# Tra theo MÃ VÀ NGÀY CUỐI cửa sổ (`end_date`; BƯỚC 326: HUT · MBS · PVS · SHS sang HOSE từ 28/12/2026).
san_gd = _sgd.tra_san(symbol, end_date) or exchange
ke_hoach = _kh.lap_ke_hoach(df, mult, score, BUY_THRESHOLD, end_date, san_gd)
dyn_rec, dyn_rec_cls = _kh.HIEN_THI[ke_hoach.phan_quyet]

# DOW-BAT-DAU
# ── CẤU TRÚC GIÁ THEO LÝ THUYẾT DOW (BƯỚC 250, Dow Lát 3, mốc B5 mượn; mã riêng B7 từ BƯỚC 255) — CHỈ ĐỂ HIỆN ──
#
# Hai ô cạnh "Pha Wyckoff" + một khối mở ở cột biểu đồ. KHÔNG đổi điểm, `dyn_rec`,
# phán quyết kế hoạch hay `result`: biến `cau_truc` và `_ct_*` chỉ xuất hiện trong
# các khối DOW-BAT-DAU … DOW-KET-THUC (gác AST ở tests/test_cau_truc_gia_lat3.py,
# yếu hơn các gác nhập: nó không chứng minh được "không rò" mà chỉ bắt chỗ lộ).
#
# Cửa sổ ghim RIÊNG (đặc tả 7.3): biểu đồ chỉ có ~124 phiên, ở đó cấp swing đủ hai
# đỉnh + hai đáy ở 14,1% số mã (đo BƯỚC 250); `cau_truc_gia.CUA_SO_PHIEN` phiên
# nạp bằng CÙNG `load_stock_data` (có đệm 300 giây). Pha Wyckoff dùng đúng `wy`
# ở trên, nên hai ô chu kỳ và ô Pha Wyckoff đọc cùng một lần `doc_pha`.
#
# Dữ liệu không nạp được thì ô NÓI "Không đọc được", không đoán một nhãn.
_ct_df, _ct_tt, _ct_canh_bao = load_stock_data_cat(
    symbol, (end_date - timedelta(days=_ctg.NGAY_LICH_CUA_SO)).strftime("%Y-%m-%d"),
    end_str, exchange)
if _ct_tt != "OK" or _ct_df is None or _ct_df.empty:
    cau_truc = _ctg.khong_doc_duoc("không nạp được dữ liệu giá dài")
else:
    try:
        cau_truc = _ctg.doc_hien_thi(
            _ct_df, price_multiplier(_ct_df), san_gd, wy,
            nen_cuoi_dang_do=nen_cuoi_dang_do(_ct_df["time"].iloc[-1], now_vn()))
    except ValueError as _e_ct:
        cau_truc = _ctg.khong_doc_duoc(f"{type(_e_ct).__name__}: {str(_e_ct)[:90]}")


def _o_cau_truc_html(nhan_o, o):
    """Một ô `sig-item` MỘT dòng (không xuống dòng: khối Markdown thụt lề bốn khoảng trắng sẽ thành mã)."""
    lop = {"tang": "pos", "giam": "neg"}.get(o.sac_thai, "neu")
    phu = "".join(f'<span class="sig-sub">{_html.escape(d)}</span>' for d in o.phu)
    return (f'<div class="sig-item" title="{_html.escape(o.goi_y, quote=True)}">'
            f'<span class="sig-lbl">{_html.escape(nhan_o)}</span>'
            f'<span class="sig-val {lop}">{_html.escape(o.nhan)}</span>{phu}</div>')


o_thuy_trieu_html = _o_cau_truc_html(_ctg.TEN_O_THUY_TRIEU, cau_truc.o_thuy_trieu)
o_chu_ky_html = _o_cau_truc_html(_ctg.TEN_O_CHU_KY, cau_truc.o_chu_ky)
# DOW-KET-THUC

# DOW2-BAT-DAU
# ── Ô TRẠNG THÁI CẶP VN30 – VNMidcap (BƯỚC 313, Dow phần 2, Lát 4, mốc B7; ĐO 39) — CHỈ ĐỂ HIỆN ──
#
# Ô MÔ TẢ, không phải tín hiệu: không vào điểm, `dyn_rec`, kế hoạch, lệnh ảo hay bộ lọc. Biến và hàm của khối chỉ xuất hiện
# giữa DOW2-BAT-DAU … DOW2-KET-THUC (gác AST ở tests/test_dow_hai_chi_so_app.py; gác YẾU, nói thẳng như phần 1), trừ MỘT chỗ:
# `o_dow2_html` nằm trong f-string của lưới tín hiệu nhanh.
#
# Chỉ số là thị trường CHUNG, không theo mã đang xem: một hàm có đệm, không tham số, mười phút. Cửa sổ HIỂN THỊ w = 21 (người
# dùng duyệt 25/11/2026; cả năm ô w vẫn được ĐO ở Lát 3). Phần 1 chạy ở chế độ chỉ số, ATR (2, 4) mặc định, đúng như phép đo.
# Mạng: `http=None` rơi về đường thật của `nguon_gia_cong_khai`. Quy tắc dữ liệu 8a–8d của ĐO 39: một chuỗi không đọc được thì
# ô nói thẳng và KHÔNG suy trạng thái từ chuỗi còn lại; mỗi chuỗi được kiểm với lịch riêng (đứng ≥ 2 phiên thì không đọc);
# lịch tự mâu thuẫn với dữ liệu thì không đọc; nến cuối chưa đóng bị bỏ (khác phần 1, vì trạng thái cặp nhấp nháy theo giá).
_D2_W = 21
_D2_TTL_GIAY = 600
_D2_NGAY_CHAY = "02/12/2026"
_D2_DUOI_CHAN = "Chỉ mô tả quá khứ, không dự báo."
_D2_TEN = ("VN30", "VNMidcap")
_D2_TIEN_TO = "Không đọc được: "
_D2_CANH_BAO_LICH = "chưa đối chiếu được độ tươi: lịch giao dịch chưa phủ ngày này"
_D2_GOI_Y = "Hai chỉ số cùng đảo chiều swing hay không (xấp xỉ). Ô mô tả, không vào điểm, kế hoạch hay lệnh."


def _d2_ngay(chuoi):
    s = str(chuoi)[:10]
    return f"{s[8:10]}/{s[5:7]}/{s[:4]}"


def _d2_thang_nam(chuoi):
    s = str(chuoi)[:10]
    return f"{int(s[5:7])}/{s[:4]}"


def _d2_lop(gia_tri, chieu):
    """Màu theo TRẠNG THÁI, không theo chữ: chỉ 'Đã xác nhận' có màu (tăng xanh, giảm đỏ); mọi nhãn khác trung tính."""
    if gia_tri == _d2.XAC_NHAN and chieu == _ctg2.TANG:
        return "pos"
    if gia_tri == _d2.XAC_NHAN and chieu == _ctg2.GIAM:
        return "neg"
    return "neu"


def _d2_o_html(nhan, lop, phu):
    """Một ô `sig-item` MỘT dòng (khối Markdown thụt lề bốn khoảng trắng mà có dòng trống thì thành mã), chiếm cả hai cột."""
    phu_html = "".join(f'<span class="sig-sub">{_html.escape(d)}</span>' for d in phu)
    return (f'<div class="sig-item" style="grid-column: 1 / -1;" title="{_html.escape(_D2_GOI_Y, quote=True)}">'
            f'<span class="sig-lbl">{_html.escape(_D2_TEN[0])}–{_html.escape(_D2_TEN[1])} · toàn thị trường</span>'
            f'<span class="sig-val {lop}">{_html.escape(nhan)}</span>{phu_html}</div>')


def _d2_dong_lat(ten, lat):
    if not lat:
        return f"{ten}: chưa có đảo chiều swing nào"
    cuoi = lat[-1]
    huong = "lên" if cuoi.chieu == _ctg2.TANG else "xuống"
    return f"{ten}: đảo chiều swing gần nhất {huong}, biết ngày {_d2_ngay(cuoi.ngay)}"


def _d2_chan_tu(du_lieu):
    """Chân khối: số ĐỌC từ `docs/do39-ket-qua.json` (không gõ tay); thiếu một khoá thì không nêu số nào."""
    cap = f"{_D2_TEN[0]}-{_D2_TEN[1]}"
    try:
        m2 = du_lieu["da_khai"]["M2"][cap][str(_D2_W)]
        nguon = du_lieu["ban_dau"]["nguon"]
        dau = max(nguon[_D2_TEN[0]]["dau"], nguon[_D2_TEN[1]]["dau"])
        cuoi = du_lieu["ban_dau"]["cap"][cap]["ngay_cuoi_chung"]
        so = (int(m2["xac_nhan"]), int(m2["n_doan"]), int(m2["trung_vi_tre"]))
    except (KeyError, TypeError, ValueError):
        return f"ĐO 39: không đọc được số trong tệp kết quả, nên không nêu số. {_D2_DUOI_CHAN}"
    return (f"ĐO 39 ({_D2_NGAY_CHAY}, {_d2_thang_nam(dau)}–{_d2_thang_nam(cuoi)}): ở cửa sổ {_D2_W} phiên, "
            f"{so[0]}/{so[1]} lần một chỉ số lật được chỉ số kia xác nhận, trễ trung vị {so[2]} phiên. {_D2_DUOI_CHAN}")


def _d2_doc_chan():
    duong = pathlib.Path(__file__).resolve().parent / "docs" / "do39-ket-qua.json"
    try:
        du_lieu = json.loads(duong.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        du_lieu = None
    return _d2_chan_tu(du_lieu)


def _d2_khong_doc_duoc(ly_do):
    return {"ok": False, "tieu_de": "Không đọc được", "mo_ta": _D2_TIEN_TO + ly_do, "ly_do": ly_do, "lop": "neu",
            "phu": (ly_do,), "dong": (_D2_TIEN_TO + ly_do,), "lat": (), "den_ngay": None}


def _d2_lay_chuoi(bay_gio):
    """VN30 trước (chuỗi tham chiếu của cổng độ lớn), rồi VNMidcap. Không có VN30 thì VNMidcap cũng không kiểm được thang."""
    den = bay_gio.date()
    vn30 = _cc.lay_chuoi(_D2_TEN[0], den, bay_gio, http=None)
    if vn30.df is None:
        vnmid = _cc.KetQuaChuoi(chuoi=_D2_TEN[1], nguon=None, ma=None, df=None,
                                ly_do_chung=f"không đọc được {_D2_TEN[0]}, nên không kiểm được độ lớn")
    else:
        vnmid = _cc.lay_chuoi(_D2_TEN[1], den, bay_gio, tham_chieu=vn30.df.set_index("time")["close"], http=None)
    return vn30, vnmid


def _d2_doc(bay_gio):
    den = bay_gio.date()
    chuoi = _d2_lay_chuoi(bay_gio)
    hong = [r.thong_bao() for r in chuoi if r.df is None]
    if hong:                                                                     # 8a
        return _d2_khong_doc_duoc("; ".join(t.removeprefix(_D2_TIEN_TO) for t in hong))
    dung = []
    lich_chua_phu = False
    for r in chuoi:                                                              # 8c, TỪNG chuỗi; lịch sai thì thua mọi thứ
        cuoi = r.df["time"].iloc[-1]
        tt_lich, _ = _lgd.chan_doan(cuoi, den)
        lich_chua_phu = lich_chua_phu or tt_lich == _lgd.CHUA_BIET              # người dùng 02/12/2026: vẫn hiện, kèm một dòng
        if tt_lich == _lgd.BANG_SAI:
            return _d2_khong_doc_duoc(f"lịch giao dịch mâu thuẫn dữ liệu ở {_d2_ngay(cuoi)}")
        if tt_lich == _lgd.NGUON_DUNG:
            dung.append(f"{r.chuoi} dừng ở {_d2_ngay(cuoi)}, trễ {_lgd.so_phien_giua(cuoi, den)} phiên so với lịch")
    if dung:
        return _d2_khong_doc_duoc("nguồn đứng — " + "; ".join(dung))
    cap = _cc.can_theo_giao(*chuoi)                                              # 8b: đọc tới ngày chung muộn nhất
    ngay = [pd.Timestamp(x).strftime("%Y-%m-%d") for x in cap.df_a["time"]]
    lat_a = _d2.lat_tu_cau_truc(_ctg2.doc_cau_truc(cap.df_a, la_chi_so=True))
    lat_b = _d2.lat_tu_cau_truc(_ctg2.doc_cau_truc(cap.df_b, la_chi_so=True))
    doan = _d2.ghep_cap(lat_a, lat_b, _D2_W, ngay=ngay)
    tt = _d2.trang_thai_cap_tai(doan, len(ngay) - 1)
    ht = _d2.hien_thi(tt, _D2_TEN[0], _D2_TEN[1])
    lat = (_d2_dong_lat(_D2_TEN[0], lat_a), _d2_dong_lat(_D2_TEN[1], lat_b))
    canh_bao = (_D2_CANH_BAO_LICH,) if lich_chua_phu else ()
    phu = (ht.mo_ta,) + canh_bao + ((cap.ghi_chu,) if cap.ghi_chu else ())
    return {"ok": True, "tieu_de": ht.tieu_de, "mo_ta": ht.mo_ta, "ly_do": None, "lop": _d2_lop(tt.gia_tri, tt.chieu),
            "phu": phu, "dong": (f"{ht.tieu_de} — {ht.mo_ta}", f"đọc tới {_d2_ngay(ngay[-1])}") + canh_bao + lat, "lat": lat,
            "den_ngay": ngay[-1]}


@st.cache_data(ttl=_D2_TTL_GIAY, show_spinner=False)
def _d2_tinh():
    bay_gio = now_vn()
    try:
        return _d2_doc(bay_gio)
    except Exception as e:
        return _d2_khong_doc_duoc(f"{type(e).__name__}: {str(e)[:90]}")


_d2_kq = _d2_tinh()
_d2_chan = _d2_doc_chan()
o_dow2_html = _d2_o_html(_d2_kq["tieu_de"], _d2_kq["lop"], _d2_kq["phu"])
# DOW2-KET-THUC

# Dynamic Stop-Loss from risk agent recommendations
risk_data = result.get("analyses", {}).get("risk", {}).get("recommendations", {})
# Thiếu khuyến nghị của risk agent thì để TRỐNG. Bản cũ suy ra
# close×0,93 và close×1,15 rồi hiển thị như mức do agent tính.
est_stop_loss = risk_data.get("stop_loss_price")
if est_stop_loss is not None and est_stop_loss < 1000:
    est_stop_loss = round(est_stop_loss * mult, 0)
est_tp = risk_data.get("take_profit_price")
if est_tp is not None and est_tp < 1000:
    est_tp = round(est_tp * mult, 0)
# SL / TP của risk agent: HIỂN THỊ làm tròn theo bước giá của sàn (người dùng
# 10/10/2026: "cấu trúc giá không được làm tròn và không đúng với cấu trúc giá
# trên sàn"). SL XUỐNG, TP LÊN. Sổ vẫn lưu số chưa làm tròn (không sửa
# `analysis_agents.py` hay `paper_trading.py`). Hiển thị vẫn trung thực vì giá
# giao dịch chỉ nằm trên lưới bước giá: "low ≤ 63.486" tương đương
# "low ≤ 63.400" (SL), và "high ≥ 81.480" tương đương "high ≥ 81.500" (TP) —
# điểm kích hoạt không đổi.
if _kh.san_hop_le(san_gd):
    if est_stop_loss is not None:
        est_stop_loss = _kh.lam_tron_xuong(est_stop_loss, san_gd)
    if est_tp is not None:
        est_tp = _kh.lam_tron_len(est_tp, san_gd)

sl_txt = _so(est_stop_loss, "{:,.0f}")
tp_txt = _so(est_tp, "{:,.0f}")
_pct = lambda muc: (None if muc is None or not latest_close_fmt
                    else (muc / latest_close_fmt - 1.0) * 100.0)
sl_pct_txt = _so(_pct(est_stop_loss), "{:+.1f}%")
tp_pct_txt = _so(_pct(est_tp), "{:+.1f}%")

# Render DYNAMIC Quick Signals in Sidebar
with sig_container:
    st.markdown(f"""
    <div class="sb-card-title" style="margin-top: 12px;">📊 Tín hiệu nhanh [{_html.escape(symbol)}]</div>
    <div class="sig-grid">
        <div class="sig-item">
            <span class="sig-lbl">Pha Wyckoff</span>
            <span class="sig-val {phase_cls}">{dyn_phase_short}</span>
        </div>
        {o_thuy_trieu_html}
        {o_chu_ky_html}
        <div class="sig-item">
            <span class="sig-lbl">RSI (14)</span>
            <span class="sig-val {rsi_cls}">{rsi_txt}</span>
        </div>
        <div class="sig-item">
            <span class="sig-lbl">Dòng tiền lớn</span>
            <span class="sig-val {vol_flow_cls}">{vol_flow_str}</span>
        </div>
        <div class="sig-item">
            <span class="sig-lbl">Khuyến nghị AI</span>
            <span class="sig-val {dyn_rec_cls}">{dyn_rec}</span>
        </div>
        {o_dow2_html}
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════
# 5. TOP MARKET DATA STRIP (4 Thẻ)
# ═══════════════════════════════════════════════════════════════════
st.markdown(f"""
<div class="mds">
    <div class="md-cell" title="{_tip(_mau_tip)}">
        <span class="md-label">Gia Dong Cua ({_html.escape(symbol)})</span>
        <span class="md-val {delta_cls}">{latest_close_fmt:,.0f}</span>
        <span class="md-delta {delta_cls}">{delta_str}</span>
    </div>
    <div class="md-cell">
        <span class="md-label">Cao Nhat (Ky)</span>
        <span class="md-val">{high_p_fmt:,.0f}</span>
        <span class="md-delta nt">High 6 thang</span>
    </div>
    <div class="md-cell">
        <span class="md-label">Thap Nhat (Ky)</span>
        <span class="md-val">{low_p_fmt:,.0f}</span>
        <span class="md-delta nt">Low 6 thang</span>
    </div>
    <div class="md-cell">
        <span class="md-label">KL Trung Binh</span>
        <span class="md-val">{avg_vol_20:,.0f}</span>
        <span class="md-delta nt">{SO_PHIEN_KL_TB} phien gan nhat</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── KHOẢNG TRỐNG BÊN PHẢI BIỂU ĐỒ ─────────────────────────────────
#
# Cạnh phải của mọi biểu đồ đều mơ hồ. Sơ đồ Wyckoff chỉ hiển nhiên khi
# nhìn lại: cây nến cuối dán sát mép làm mắt đọc nó như hồi kết của câu
# chuyện, trong khi nó chỉ là chỗ dữ liệu DỪNG LẠI. Chừa trống một quãng
# là cách rẻ nhất để phần chưa biết trông đúng như chưa biết.
#
# Đơn vị là PHIÊN, nhưng trục hoành là trục THỜI GIAN — cuối tuần và ngày
# nghỉ vẫn chiếm chỗ trên đó. Nên bề rộng một phiên phải ĐO trên chính cửa
# sổ đang vẽ, không lấy cứng 1 ngày: cửa sổ 180 ngày chứa ~124 phiên, tức
# ~1,4 ngày lịch mỗi phiên. Đo thử: lấy cứng 1 ngày thì khoảng trống hụt
# 28%, và hụt nhiều hơn nữa nếu người dùng kéo cửa sổ dài ra.
#
# 15 phiên trên cửa sổ 180 ngày cho khoảng trống chiếm ~11% bề ngang.
PHIEN_TRONG_BEN_PHAI = 15

# ── BA KHUNG THỜI GIAN D-W-M (BƯỚC 171, mốc B5) — CHỈ ĐỂ HIỆN ────────
#
# Chu kỳ RSI lấy từ chính `calculate_rsi` (không viết lại công thức, không gõ
# lại con số 14): nhãn luôn nói đúng thứ hàm đang tính.
_CHU_KY_RSI = calculate_rsi.__defaults__[0]


def _nen_ba_khung(ma, san, bay_gio):
    """(nến D·W·M đã đóng, hệ số đơn vị giá, lỗi) của một mã hay VN-INDEX.

    Tải qua `load_stock_data_cat` (BƯỚC 288) — CÙNG cổng kiểm định với chart ngày, có đệm; cổ phiếu chung MỘT
    lượt tải với biểu đồ ngày và ô Dow (cửa sổ này là cửa sổ rộng nhất của ba). VN-INDEX: chuỗi cũ, cùng cửa sổ, nên
    `load_stock_data_cat` cho đúng thứ `load_stock_data` từng cho. Cửa sổ xin là `NGAY_LICH_CHO_KHUNG_THANG`, suy từ
    chu kỳ chỉ báo dài nhất (MA50) chứ không gõ số ngày. Nguồn có thể cắt
    ngắn hơn (hạn mức gói); `tu_ngay` lấy từ NGÀY ĐẦU THẬT CỦA BẢNG nhận về,
    không từ ngày đã xin, nên kỳ đầu bị cắt ngang luôn bị bỏ.
    """
    tu = (bay_gio - timedelta(days=_kt.NGAY_LICH_CHO_KHUNG_THANG)
          ).strftime("%Y-%m-%d")
    d, trang_thai, _ = load_stock_data_cat(
        ma, tu, bay_gio.strftime("%Y-%m-%d"), san)
    if trang_thai != "OK" or d is None or d.empty:
        return None, 1.0, f"không tải được nến cho {ma} (trạng thái {trang_thai})"
    dau = pd.to_datetime(d["time"]).min().strftime("%Y-%m-%d")
    return ({"D": _kt.nen_ngay_da_dong(d, bay_gio),
             "W": _kt.gop_nen(d, "W", bay_gio, tu_ngay=dau),
             "M": _kt.gop_nen(d, "M", bay_gio, tu_ngay=dau)},
            price_multiplier(d), None)


def _hien_dong_pha(nen_ck, loi, nhan):
    """Một dòng đồng pha D-W-M + RSI từng khung. Thiếu nến thì NÓI thiếu."""
    if nen_ck is None:
        st.caption(f"{nhan} — ba khung D-W-M: {loi}.")
        return
    dp = _kt.doc_dong_pha(nen_ck)
    rsi = " · ".join(
        f"{k} {_so(calculate_rsi(nen_ck[k]['close']), '{:.1f}')}"
        for k in _kt.KHUNG)
    st.caption(
        f"{nhan} — giá so với MA{_kt.CHU_KY_MA_NGAN} của chính từng khung: "
        f"{dp.dong}. RSI({_CHU_KY_RSI}): {rsi}. "
        f"*Chỉ để hiện — chưa đo, không vào điểm hay lệnh ảo.*")


def _ve_nen_khung(nen, he_so):
    """Nến + MA ngắn + MA dài + khối lượng — cùng khuôn chart ngày.

    MA chưa đủ nến thì KHÔNG vẽ (không đường cụt, không đoán).
    """
    d = nen.reset_index(drop=True)
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        vertical_spacing=0.03, row_heights=[0.75, 0.25])
    fig.add_trace(go.Candlestick(
        x=d['time'], open=d['open'] * he_so, high=d['high'] * he_so,
        low=d['low'] * he_so, close=d['close'] * he_so, name="Giá nến",
        increasing_line_color='#30d158', increasing_fillcolor='#30d158',
        decreasing_line_color='#ff5a50', decreasing_fillcolor='#ff5a50'
    ), row=1, col=1)
    for chu_ky, mau in ((_kt.CHU_KY_MA_NGAN, '#ff9f0a'),
                        (_kt.CHU_KY_MA_DAI, '#2997ff')):
        if len(d) >= chu_ky:
            fig.add_trace(go.Scatter(
                x=d['time'], y=d['close'].rolling(window=chu_ky).mean() * he_so,
                mode='lines', line=dict(color=mau, width=1.2),
                name=f"MA{chu_ky}"), row=1, col=1)
    mau_kl = ['#30d158' if c >= o else '#ff5a50'
              for o, c in zip(d['open'], d['close'])]
    fig.add_trace(go.Bar(x=d['time'], y=d['volume'], marker_color=mau_kl,
                         name="Khối lượng"), row=2, col=1)
    fig.update_layout(
        height=330, template="plotly_dark", paper_bgcolor='#000000',
        plot_bgcolor='#000000', xaxis_rangeslider_visible=False,
        showlegend=False, margin=dict(l=5, r=5, t=5, b=5),
        xaxis=dict(gridcolor='#272729'),
        yaxis=dict(gridcolor='#272729'))
    return fig


# BƯỚC 288: nến tuần/tháng của CỔ PHIẾU đổi nguồn từ VNDirect sang Entrade (một lượt tải chung với biểu đồ ngày) — nói
# thẳng dưới chart, không giấu (số 26% và 1.300 đồng: `docs/do-toc-do-app-288/`, 71 mã, 20/11/2026; người dùng đã
# đọc đúng các con số này khi chọn phương án).
_GHI_CHU_NGUON_KHUNG_GOP = (
    "Nến tuần/tháng của cổ phiếu từ BƯỚC 288 lấy từ nguồn Entrade (trước đó VNDirect): giá làm tròn khác, khoảng 26% "
    "số nến lệch giá đóng cửa trên 5 đồng, lớn nhất khoảng 1.300 đồng. Lịch sử trước 04/2023 có nến Entrade trùng "
    "ngày, đã khử bằng phép giữ nến khối lượng lớn hơn; ba cặp (AAA 10/04/2023, DHG và MSR 07/04/2023) bị khử "
    "sai nên nến tuần/tháng của ba mã ấy có thể lệch.")


def _chu_thich_khung(nen, ghi_chu_nguon=""):
    thieu = [f"MA{c} chưa đủ {c} nến (có {len(nen)})"
             for c in (_kt.CHU_KY_MA_NGAN, _kt.CHU_KY_MA_DAI) if len(nen) < c]
    return (
        "Chỉ nến ĐÃ ĐÓNG — kỳ đang dở không vẽ; mỗi nến mang ngày phiên cuối "
        "thật của nó. Nguồn giá điều chỉnh LÙI cả lịch sử theo sự kiện quyền "
        "tính tới lúc tải (BƯỚC 176, 193) — giá quá khứ trên chart có thể thấp "
        "hơn giá đã khớp lúc ấy và giá ghi trong sổ lệnh."
        + (" " + " · ".join(thieu) + "." if thieu else "")
        + (" " + ghi_chu_nguon if ghi_chu_nguon else ""))


def _ve_khung_gop(nen_ck, khung, he_so, loi, ghi_chu_nguon=""):
    """Chart nến tuần (W) hoặc tháng (M) của mã đang xem."""
    if nen_ck is None:
        st.warning(f"Không có nến khung {khung}: {loi}.")
        return
    nen = nen_ck[khung]
    if nen.empty:
        st.info(f"Chưa có nến {khung} nào đã đóng trong dữ liệu tải được.")
        return
    st.plotly_chart(_ve_nen_khung(nen, he_so), width="stretch")
    st.caption(_chu_thich_khung(nen, ghi_chu_nguon))


def _ve_vnindex_khung(khung, bay_gio):
    """VN-INDEX cùng khung với chart mã, kèm NGÀY PHIÊN cuối (luật topbar)."""
    with st.expander(f"📊 VN-INDEX · khung {khung}", expanded=False):
        nen_vn, he_vn, loi = _nen_ba_khung("VNINDEX", "HOSE", bay_gio)
        if nen_vn is None:
            st.caption(f"VN-INDEX — {loi}.")
            return
        _hien_dong_pha(nen_vn, None, "VN-INDEX")
        d = nen_vn["D"]
        st.caption(
            "VN-INDEX · phiên đã đóng gần nhất trong dữ liệu: "
            f"{d['time'].iloc[-1] if len(d) else 'không có'} "
            "— không mặc định là hôm nay.")
        _ve_khung_gop(nen_vn, khung, he_vn, None)


# ── LỊCH SỰ KIỆN QUYỀN (BƯỚC 339, mốc D1) — CHỈ ĐỂ HIỆN ──────────
#
# Hai lớp đệm. Lớp TRONG chỉ giữ kết quả đọc được (hàm ném thì Streamlit không
# đệm); lớp NGOÀI giữ trạng thái lỗi trong thời gian ngắn để mỗi lượt vẽ không
# chờ mạng lại. `hom_nay` nằm trong khoá nên "hôm nay" lật đúng lúc sang ngày.
@st.cache_data(ttl=_lsk.TTL_DUOC_GIAY, show_spinner=False)
def _su_kien_doc_duoc(ma: str, hom_nay: str):
    return _lsk.lay(ma, hom_nay)


@st.cache_data(ttl=_lsk.TTL_LOI_GIAY, show_spinner=False)
def _su_kien_cua_ma(ma: str, hom_nay: str):
    try:
        return _su_kien_doc_duoc(ma, hom_nay)
    except Exception as e:
        return _lsk.ket_qua_loi(e)


# Cổ phiếu mới về sàn (BƯỚC 342): yêu cầu RIÊNG, cùng hai lớp đệm, nên hỏng cái này không đụng cái kia.
@st.cache_data(ttl=_lsk.TTL_DUOC_GIAY, show_spinner=False)
def _cp_moi_doc_duoc(ma: str, hom_nay: str):
    return _lsk.lay_cp_moi(ma, hom_nay)


@st.cache_data(ttl=_lsk.TTL_LOI_GIAY, show_spinner=False)
def _cp_moi_cua_ma(ma: str, hom_nay: str):
    try:
        return _cp_moi_doc_duoc(ma, hom_nay)
    except Exception as e:
        return _lsk.ket_qua_loi(e)


# ═══════════════════════════════════════════════════════════════════
# 6. SPLIT DASHBOARD (Chart 65% | Debate Council 35%)
# ═══════════════════════════════════════════════════════════════════
col_chart, col_debate = st.columns([1.55, 1.0])

with col_chart:
    # BƯỚC 284: giờ chốt nến ngày suy từ hằng số thật (`data_quality.GIO_NEN_DA_DONG`, một QUY ƯỚC, không gõ tay).
    _gio_nen_dong = f"{GIO_NEN_DA_DONG[0]:02d}:{GIO_NEN_DA_DONG[1]:02d}"
    st.markdown(f"""
    <div class="card">
        <div class="ch">
            <div class="cht">📈 Bieu Do Gia — Phan Tich Ky Thuat</div>
            <span class="chs">Khung D1 — nến chốt từ {_gio_nen_dong} ICT</span>
        </div>
        <div class="sym-r">
            <span class="sym-n">{_html.escape(symbol)}.VN</span>
            <span class="ptag">{dyn_phase_full}</span>
            <span class="stag">SL: {sl_txt} VND</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Ngày GDKHQ sắp tới của mã đang xem (BƯỚC 339): không vào điểm, lệnh hay backtest.
    _hom_nay_sk = now_vn().date().isoformat()
    _chu_sk = _lsk.dong_chu(symbol, _su_kien_cua_ma(symbol, _hom_nay_sk), _hom_nay_sk)
    st.markdown(f'<div class="su-kien" title="Nguồn: {_lsk.NGUON}">'
                f'{_html.escape(_chu_sk)}</div>', unsafe_allow_html=True)
    # Cổ phiếu mới về sàn trong 20 phiên tới (BƯỚC 342): không có đợt nào thì không có dòng.
    _chu_cp_moi = _lsk.dong_cp_moi(symbol, _cp_moi_cua_ma(symbol, _hom_nay_sk), _hom_nay_sk)
    if _chu_cp_moi:
        st.markdown(f'<div class="su-kien" title="Nguồn: {_lsk.NGUON}">'
                    f'{_html.escape(_chu_cp_moi)}</div>', unsafe_allow_html=True)

    # ── BA KHUNG THỜI GIAN D-W-M — CHỈ ĐỂ HIỆN (BƯỚC 171, mốc B5) ─────
    #
    # Nến tuần/tháng gộp từ CHÍNH chuỗi giá ngày nên không phải dữ liệu độc
    # lập; chúng KHÔNG vào điểm, lệnh ảo hay backtest. Chỉ nến ĐÃ ĐÓNG.
    _nen_ck, _he_so_ck, _loi_ck = _nen_ba_khung(symbol, exchange, end_date)
    _khung_chon = st.radio(
        "Khung thời gian", list(_kt.KHUNG), horizontal=True,
        format_func=lambda k: {"D": "D · Ngày", "W": "W · Tuần",
                               "M": "M · Tháng"}[k],
        key="khung_thoi_gian_chon", label_visibility="collapsed")
    _hien_dong_pha(_nen_ck, _loi_ck, f"{symbol}.VN")

    if _khung_chon == "D":
        df['ma20'] = df['close'].rolling(window=_kt.CHU_KY_MA_NGAN).mean()
        df['ma50'] = df['close'].rolling(window=_kt.CHU_KY_MA_DAI).mean()

        fig_candlestick = make_subplots(
            rows=2, cols=1, shared_xaxes=True,
            vertical_spacing=0.03, row_heights=[0.75, 0.25]
        )
        fig_candlestick.add_trace(go.Candlestick(
            x=df['time'],
            open=df['open'] * mult,
            high=df['high'] * mult,
            low=df['low'] * mult,
            close=df['close'] * mult,
            name="Giá nến",
            increasing_line_color='#30d158',
            increasing_fillcolor='#30d158',
            decreasing_line_color='#ff5a50',
            decreasing_fillcolor='#ff5a50'
        ), row=1, col=1)

        fig_candlestick.add_trace(go.Scatter(
            x=df['time'], y=df['ma20'] * mult,
            mode='lines', line=dict(color='#ff9f0a', width=1.2), name='MA20'
        ), row=1, col=1)

        fig_candlestick.add_trace(go.Scatter(
            x=df['time'], y=df['ma50'] * mult,
            mode='lines', line=dict(color='#2997ff', width=1.2), name='MA50'
        ), row=1, col=1)

        if est_stop_loss is not None:
            fig_candlestick.add_hline(
                y=est_stop_loss, line_dash="dash", line_color="#ff5a50",
                annotation_text=f"SL: {est_stop_loss:,.0f}",
                annotation_position="top left", row=1, col=1
            )

        vol_colors = ['#30d158' if df['close'].iloc[i] >= df['open'].iloc[i] else '#ff5a50' for i in range(len(df))]
        fig_candlestick.add_trace(go.Bar(
            x=df['time'], y=df['volume'],
            marker_color=vol_colors, name="Khối lượng"
        ), row=2, col=1)

        fig_candlestick.update_layout(
            height=330,
            template="plotly_dark",
            paper_bgcolor='#000000',
            plot_bgcolor='#000000',
            xaxis_rangeslider_visible=False,
            showlegend=False,
            margin=dict(l=5, r=5, t=5, b=5),
            xaxis=dict(gridcolor='#272729'),
            yaxis=dict(gridcolor='#272729')
        )

        # Đẩy nến sang trái, chừa trống bên phải. `update_xaxes` chứ không phải
        # `update_layout(xaxis=...)`: hai hàng dùng hai trục (`xaxis`,`xaxis2`),
        # đặt qua layout chỉ trúng hàng trên và cột khối lượng sẽ lệch pha với
        # nến — hai hàng nói về hai khoảng thời gian khác nhau là lỗi tệ hơn
        # hẳn so với việc không có khoảng trống.
        _tg = pd.to_datetime(df['time'])
        _rong_phien = ((_tg.iloc[-1] - _tg.iloc[0]) / (len(_tg) - 1)
                       if len(_tg) > 1 else pd.Timedelta(days=1))
        _mep_phai = _tg.iloc[-1] + _rong_phien * PHIEN_TRONG_BEN_PHAI
        fig_candlestick.update_xaxes(range=[_tg.iloc[0], _mep_phai])

        # Vạch ranh giới giữa ĐÃ QUAN SÁT và CHƯA QUAN SÁT.
        #
        # Khoảng trống không kèm vạch thì mơ hồ đúng theo kiểu khác: nó trông
        # như dữ liệu bị mất chứ không như tương lai chưa tới. Vạch mảnh, không
        # nhãn — nó là mốc đọc, không phải một kết luận.
        fig_candlestick.add_vline(
            x=_tg.iloc[-1], line_width=1, line_dash="dot",
            line_color="#7a7a7a")

        st.plotly_chart(fig_candlestick, width="stretch")
    else:
        _ve_khung_gop(_nen_ck, _khung_chon, _he_so_ck, _loi_ck, _GHI_CHU_NGUON_KHUNG_GOP)

    _ve_vnindex_khung(_khung_chon, end_date)


    # ── Bằng chứng của phép đọc Wyckoff ──────────────────────────────
    #
    # Một nhãn pha không kèm bằng chứng thì không ai kiểm được, và thứ
    # không kiểm được thì không đo được. Ba mục dưới đây là bắt buộc theo
    # đúng phương pháp: bằng chứng ủng hộ, bằng chứng PHẢN BIỆN, và điều
    # kiện phủ định — "cần nhìn thấy gì để biết mình đã đọc sai".
    with st.expander(f"🔍 Bằng chứng Wyckoff — {wy.nhan_ngan} "
                     f"({wy.do_tin})", expanded=False):
        if wy.san is not None:
            st.markdown(
                f"**Hai biên vùng:** sàn `{wy.san:,.0f}` — trần "
                f"`{wy.tran:,.0f}` · nền `{wy.so_phien_nen}` phiên")
        if wy.bang_chung:
            st.markdown("**Bằng chứng ủng hộ**")
            st.markdown("\n".join(f"- {b}" for b in wy.bang_chung))
        st.markdown("**Bằng chứng phản biện**")
        st.markdown("\n".join(f"- {p}" for p in wy.phan_bien))
        st.markdown(f"**Điều kiện phủ định** — {wy.phu_dinh}")
        st.caption("Phân tích cấu trúc phục vụ việc đọc bối cảnh, không "
                   "phải khuyến nghị mua bán. Chỉ đọc khung ngày và không "
                   "đối chiếu VN-INDEX; cổ phiếu Việt Nam đồng pha với chỉ "
                   "số rất cao nên phần lớn mã chỉ đang phản chiếu thị "
                   "trường. Kết quả này KHÔNG tham gia chấm điểm.")

    # DOW-BAT-DAU
    # Chi tiết cấu trúc giá (đặc tả 7.1): pivot hai cấp kèm ngày xảy ra / ngày biết, mốc
    # phủ định, cảnh báo cấu trúc, con sóng, nguồn của chu kỳ. Dòng cuối là chân khối cố định.
    with st.expander(f"📐 Cấu trúc giá (Dow, xấp xỉ) — thủy triều: "
                     f"{cau_truc.o_thuy_trieu.nhan} · chu kỳ: {cau_truc.o_chu_ky.nhan}",
                     expanded=False):
        st.markdown("\n".join(f"- {d}" for d in cau_truc.chi_tiet[:-1]))
        st.caption(cau_truc.chan)
    # DOW-KET-THUC

    # DOW2-BAT-DAU
    # Ô cặp VN30 – VNMidcap (BƯỚC 313): trạng thái ở w = 21, ngày lật gần nhất của từng chỉ số, rồi chân khối khớp ĐO 39.
    with st.expander(f"🔀 VN30–VNMidcap (toàn thị trường) — {_d2_kq['tieu_de']}", expanded=False):
        st.markdown("\n".join(f"- {d}" for d in _d2_kq["dong"]))
        st.caption(_d2_chan)
    # DOW2-KET-THUC

with col_debate:
    debate = result.get("debate") or {}
    rounds = debate.get("rounds", [])

    # GIÁ TRỊ DỰ PHÒNG KHI TẦNG TRANH LUẬN KHÔNG TRẢ VỀ GÌ.
    #
    # Bản cũ đặt sẵn bốn câu như "Khuyến nghị giải ngân thăm dò" và "Đồng
    # thuận mở vị thế" rồi mới ghi đè bằng phát biểu thật. Bình thường thì
    # debate có vòng nên chúng bị thay — nhưng đúng lúc tầng đó hỏng, giao
    # diện lại hiện một khuyến nghị MUA tự tin mà không agent nào nói ra.
    # Chỗ dự phòng là chỗ dễ bịa nhất, vì nó chỉ lộ ra khi có sự cố.
    _chua = "— tầng tranh luận không trả về phát biểu nào cho lượt này."
    master_msg = _chua

    # BƯỚC 285: MỘT ô cho MỖI phát biểu của Bull và Bear, đúng vòng của nó. Bản cũ gom vào ba biến
    # (`bull_msg`, `bear_msg`, `bull2_msg`) nên vòng 3 ghi đè vòng 2 và ô "Bull — Vòng 2" hiện lời vòng cuối,
    # còn ô Bear hiện lời vòng cuối dưới nhãn không số vòng. Số vòng là chỉ số trong `rounds` (kết quả không
    # mang trường `round_num`), không gõ tay.
    # BƯỚC 297: phát biểu của Devil's Advocate (`DevilsAdvocateAgent`, stance NEUTRAL, thách thức cả hai phe; chỉ có ở vòng 2)
    # có ô riêng, đúng vòng của nó, sau ô Bull và Bear của vòng ấy (thứ tự trong `rounds` do `DebateModerator` quyết định).
    # Chỉ HIỂN THỊ: điểm và logic tranh luận không đổi. Quyết định của leader dưới lời người dùng 22/11/2026, không phải lựa chọn riêng của người dùng.
    # BƯỚC 287: phát biểu qua `html.escape` trước khi dán vào HTML (`unsafe_allow_html`). Đo 20/11/2026: chữ ngoài
    # (tiêu đề tin) KHÔNG tới được phát biểu hôm nay, nhưng 40/560 phát biểu đã mang `&` từ chuỗi viết cứng
    # ("macro & ngành"), và đường dán thô sẽ phát hành bất kỳ `<` nào mà một trường tương lai đưa vào.
    _PHE_TRANH_LUAN = {"BULL": ("bull", "🐂 Bull Agent"), "BEAR": ("bear", "🐻 Bear Agent (Phản biện)"),
                       "NEUTRAL": ("devil", "😈 Devil's Advocate Agent (Thách thức)")}
    o_vong_tranh_luan = "".join(
        f'''<div class="mb {_PHE_TRANH_LUAN[arg["stance"]][0]}">
                <div class="mh"><span class="mn {_PHE_TRANH_LUAN[arg["stance"]][0]}">{_PHE_TRANH_LUAN[arg["stance"]][1]} — Vòng {so_vong}</span></div>
                <div class="mb-b">{_html.escape(arg.get("statement") or "")}</div>
            </div>'''
        for so_vong, rnd in enumerate(rounds, start=1)
        for arg in rnd
        if arg.get("stance") in _PHE_TRANH_LUAN
    ) or f'''<div class="mb bull">
                <div class="mh"><span class="mn bull">🐂 Bull Agent ({_html.escape(symbol)})</span></div>
                <div class="mb-b">{_chua}</div>
            </div>'''

    if result.get("key_reasons"):
        master_msg = f"Đồng thuận: {result['key_reasons'][0]}. Điểm AI: {score:.1f}/100."

    # BƯỚC 284: số vòng là số vòng THẬT của kết quả tranh luận; không có vòng nào thì không hiện số.
    # Kết quả tranh luận không mang giờ phát biểu nên các ô giờ gõ tay (10:45 · 10:46 · 10:47 · 14:05) đã bỏ.
    _tieu_de_tranh_luan = f"Bull vs Bear · {len(rounds)} vòng" if rounds else "Bull vs Bear"
    st.markdown(f"""
    <div class="card">
        <div class="ch">
            <div class="cht">💬 Debate Council ({_html.escape(symbol)})</div>
            <span class="chs">{_tieu_de_tranh_luan}</span>
        </div>
        <div class="debate">
            {o_vong_tranh_luan}
            <div class="mb mst">
                <div class="mh"><span class="mn mst">🏆 Master Strategy</span></div>
                <div class="mb-b">{master_msg} Trạng thái: <strong style="color:var(--c-acc)">{dyn_rec}</strong>.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════
# 7. TAB BOX (Bên dưới)
# ═══════════════════════════════════════════════════════════════════
num_open_positions = len(real_open_trades)
t_pos, t_hist, t_tin, t_rep, t_fund, t_pipe, t_acct, t_bong, t_san_dau, t_suc_khoe, t_ban_so = st.tabs([
    f"📌 Vị thế Danh mục ({num_open_positions})",
    f"📜 Lịch sử giao dịch ({so_lenh_dong:,})" if so_lenh_perf else "📜 Lịch sử giao dịch",
    "📰 Bản tin",
    # Đổi tên 21/08/2026: ba thẻ bên trong không còn là ba phiên trong ngày.
    # Hai trong ba từng là chuỗi viết cứng ("Hold {mã}", "Doi SL Breakeven")
    # nên cái tên "3 phiên" mô tả một kế hoạch không tồn tại. Nay chúng đọc
    # thật: phân tích hôm nay · diễn biến trong phiên · vị thế trong sổ.
    "📊 Hôm nay",
    "📑 Cơ bản",
    "🛠️ Pipeline v2",
    "💰 Tài khoản Giả lập",
    "🔬 Kiểm định chiến lược",
    "🏟️ Sân đấu",
    "🩺 Sức khoẻ",
    "🆚 Bạn so với agent",
])

with t_pos:
    st.markdown(f"##### 💼 Danh mục Vị thế đang nắm giữ ({num_open_positions} mã)")
    if real_open_trades:
        open_rows = []
        for t in real_open_trades:
            # Thiếu trường nào thì để trống trường đó. Bản cũ thay bằng
            # 22.750đ, ngày 2026-05-29, điểm 60.0 và vốn 30 triệu/vị thế —
            # bốn con số không đọc từ đâu cả.
            ent_p = t.entry_price
            curr_p = latest_close_fmt if t.symbol == symbol else None
            pnl_pct = (None if not ent_p or curr_p is None
                       else (curr_p - ent_p) / ent_p * 100.0)
            # Ngày tín hiệu đứng CẠNH ngày vào, không thay cho nó. Thiếu
            # cột tín hiệu thì một lệnh khớp muộn 5 phiên trông hệt một
            # lệnh khớp đúng T+1 — xem `do_tre_khop.py`.
            _tre = _dtk.do_mot_lenh(t)
            open_rows.append({
                "Mã CK": t.symbol,
                "Trạng thái": t.status,
                "Ngày tín hiệu": _tre["signal_date"] or "—",
                "Ngày vào": t.entry_date or "—",
                "Trễ": _tre["nhan"],
                "Giá vào": _so(ent_p, "{:,.0f}"),
                "Giá HT": _so(curr_p, "{:,.0f}"),
                "PnL %": _so(pnl_pct, "{:+.2f}%"),
                "Stop-Loss": _so(t.stop_loss, "{:,.0f}"),
                "Take-Profit": _so(t.take_profit, "{:,.0f}"),
                "% Vốn": _so(t.size_pct, "{:.0f}%"),
                "Điểm AI": _so(t.entry_score, "{:.1f}"),
            })
        st.dataframe(pd.DataFrame(open_rows), width="stretch", hide_index=True)
    elif so_lenh_loi:
        st.warning(f"⚠️ Chưa đọc được sổ lệnh — {so_lenh_loi}")
    else:
        st.info("Sổ lệnh không có vị thế nào đang mở.")

    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
    
    # Kế hoạch vào lệnh cho mã đang xem
    #
    # `muc_fibonacci.doc_muc` là HÀM THUẦN và uỷ thác biên vùng cho
    # `pha_wyckoff.doc_pha` — không tự dò đỉnh–đáy, không gọi mạng. Thiếu
    # bằng chứng thì nó trả về một lời từ chối kèm lý do, không trả về vùng
    # trung tính.
    import muc_fibonacci
    fib = muc_fibonacci.doc_muc(df, mult)

    st.markdown(f"##### 🎯 Kế hoạch vào lệnh đề xuất cho mã [{symbol}]")
    if score >= BUY_THRESHOLD:
        # Phán quyết ĐIỂM VÀO (BƯỚC 173, mốc B6) thay cho cột "Khuyến nghị" và
        # ô "SẴN SÀNG GIẢI NGÂN" — bản cũ in nhãn ấy cho MỌI mã đủ điểm.
        # TRƯỚC 15/09/2026 ô vùng giá in thẳng GIÁ ĐÓNG CỬA; nay vùng chờ do
        # `ke_hoach_vao_lenh` dựng (hoặc "giá mở cửa phiên sau" khi MUA NGAY,
        # hoặc một dấu gạch kèm lý do bên dưới).
        # NGÀY phán quyết = ngày nến ĐÃ ĐÓNG mà kế hoạch dựa vào (người dùng
        # 10/10/2026: "thiếu ngày đưa ra phán quyết"). Dạng dd/mm/yyyy.
        _kh_ngay = (pd.to_datetime(ke_hoach.ngay).strftime("%d/%m/%Y")
                    if ke_hoach.ngay else "—")
        _kh_ngay_ngan = (pd.to_datetime(ke_hoach.ngay).strftime("%d/%m")
                         if ke_hoach.ngay else "—")
        _kh_cat_lo = (
            f"{ke_hoach.cat_lo_cau_truc:,.0f} VNĐ "
            f"(-{ke_hoach.rui_ro_pct:.1f}% so với giá đóng) · dưới đáy xoay "
            f"{ke_hoach.day_xoay_gia:,.0f} ngày "
            f"{pd.to_datetime(ke_hoach.day_xoay_ngay).strftime('%d/%m')}"
            if ke_hoach.cat_lo_cau_truc is not None else "—")
        if ke_hoach.vung is not None:
            # Khoảng cách từ TRẦN vùng (giá lệnh giới hạn) tới giá đóng: vùng có
            # thể xa tới mức không chạm nổi trong số phiên hiệu lực, và người
            # đọc phải thấy điều đó ngay trên bảng (leader soát PR #219).
            _kh_vung = (
                f"{ke_hoach.vung[0]:,.0f} – {ke_hoach.vung[1]:,.0f} VNĐ "
                f"(trần vùng {ke_hoach.vung[1] / ke_hoach.gia_dong * 100 - 100:+.1f}% "
                f"so với giá đóng)")
        elif ke_hoach.phan_quyet == _kh.MUA_NGAY:
            _kh_vung = "giá mở cửa phiên sau"
        else:
            _kh_vung = "—"
        plan_table = pd.DataFrame([{
            "Mã CK": symbol,
            "Ngày phán quyết": _kh_ngay,
            "Phán quyết": dyn_rec,
            "Vùng chờ / giá vào": _kh_vung,
            "Cắt lỗ cấu trúc": _kh_cat_lo,
            "Kéo giãn so MA": (f"{ke_hoach.keo_gian_atr:.1f} ATR"
                               if ke_hoach.keo_gian_atr is not None else "—"),
            "Hiệu lực": (f"{ke_hoach.so_phien_cho} phiên, từ phiên sau "
                         f"{_kh_ngay_ngan}"
                         if ke_hoach.so_phien_cho is not None else "—"),
            "Cắt lỗ (SL)": f"{sl_txt} VNĐ ({sl_pct_txt})",
            "Chốt lời (TP)": f"{tp_txt} VNĐ ({tp_pct_txt})",
            "Tỷ trọng vốn": _so(
                result.get("safety", {}).get("safe_position_size"), "{:.0f}%"),
            "Điểm AI": f"{score:.1f} / 100",
        }])
        st.dataframe(plan_table, width="stretch", hide_index=True)
        st.markdown("**Lý do:**\n\n" + "\n".join(
            f"- {ly}" for ly in ke_hoach.ly_do))
        st.caption(
            "Phán quyết này CHỈ ĐỂ HIỆN — đã đo (ĐO 25), chưa phân biệt được "
            "với việc mua mọi tín hiệu ở giá mở cửa phiên sau (BƯỚC 179, "
            "12/10/2026). Sổ lệnh ảo KHÔNG làm theo "
            "nó: mã đạt ngưỡng chỉ còn qua các cổng riêng của sổ (VN-INDEX "
            "trên MA50, chất lượng dữ liệu, mã đang giữ, trần vốn), qua đủ thì "
            "khớp ở giá mở cửa phiên sau — kể cả khi ở đây ghi CHỜ hay BỎ QUA. "
            "“Cắt lỗ cấu trúc” (dưới đáy xoay gần nhất trong "
            f"{_kh.CUA_SO_DAY} phiên, trừ {_kh.HE_SO_DEM_ATR:g} ATR) và “Cắt "
            "lỗ (SL)” (theo ATR, của risk agent) là hai mức KHÁC nhau; sổ lệnh "
            "dùng mức theo ATR. Vùng chờ là lệnh giới hạn ở trần vùng, hiệu "
            f"lực {_kh.SO_PHIEN_CHO} phiên; hết hạn mà không khớp là lỡ.")

        # ── Mức Fibonacci, và RANH GIỚI của nó ──────────────────────
        st.markdown("###### 📐 Mức Fibonacci — suy từ nền giá Wyckoff")
        if not fib.ket_luan_duoc:
            st.info(f"Chưa dựng được mức Fibonacci — {fib.ly_do}")
        else:
            c1, c2, c3 = st.columns(3)
            c1.metric("Vùng mua · 0,5–0,618",
                      f"{fib.vung_mua[0]:,.0f} – {fib.vung_mua[1]:,.0f}",
                      fib.vi_tri_gia)
            c2.metric("Cắt lỗ · dưới nền", f"{fib.sl:,.0f}",
                      f"-{fib.sl_pct}% (từ đỉnh vùng)", delta_color="inverse")
            c3.metric("Mục tiêu · 1,272 / 1,618",
                      f"{fib.tp1:,.0f} / {fib.tp2:,.0f}")
            st.caption(fib.nhan)
            if not fib.vua_ngan_sach:
                st.warning(
                    f"⚠️ Nền quá rộng: đặt cắt lỗ dưới cấu trúc thì rủi ro mỗi "
                    f"lệnh là **{fib.sl_pct}%**, vượt biên {muc_fibonacci.SL_RONG_NHAT * 100:.1f}% "
                    f"mà hệ thống đang dùng. Setup này KHÔNG vừa ngân sách rủi ro — "
                    f"hoặc chờ nền hẹp lại, hoặc giảm tỷ trọng tương ứng.")

        # Ranh giới, nói thẳng: ô này KHÔNG điều khiển sổ lệnh.
        st.caption(
            "Các mức trên **chỉ để đọc**. Sổ lệnh giấy không dùng chúng: cắt lỗ "
            "trong sổ tính theo ATR (hàng “Cắt lỗ (SL)” ở bảng trên; khối này "
            "có mức cắt lỗ dưới nền Wyckoff, thứ ba), và nhánh "
            "chốt lời cứng đang TẮT. Fibonacci tính từ chính chuỗi giá mà các "
            "agent đã dùng, nên nó **không thêm thông tin dự báo** — xem "
            "`MO-XE-KIEN-TRUC.md`."
        )
    else:
        st.warning(f"⚠️ Mã **{symbol}** hiện có Điểm AI **{score:.1f}/100** (thấp hơn ngưỡng mua **{BUY_THRESHOLD:.1f} pts** của đường giao dịch ảo). Hệ thống khuyến nghị tiếp tục **THEO DÕI** và chưa kích hoạt mở vị thế mua.")

with t_hist:
    if so_lenh_perf:
        st.info(f"📜 {so_lenh_dong:,} lệnh đã đóng trong sổ lệnh giấy "
                f"(Google Sheets). Đây là sổ ghi tiến về phía trước, "
                f"không phải kết quả backtest.")
    elif so_lenh_loi:
        st.warning(f"⚠️ Chưa đọc được sổ lệnh — {so_lenh_loi}")
    else:
        st.info(f"📜 {_so_lenh.ly_do_khong_co_thong_ke.capitalize()} (Google Sheets).")

    # ── NHẬT KÝ "VÌ SAO" (BƯỚC 141) ────────────────────────────────────
    st.markdown("##### 📓 Nhật ký \"vì sao\" của lệnh ảo")
    st.caption(
        "Mỗi lệnh ảo một dòng: mở lúc có tín hiệu, điền phần VÀO lúc khớp, phần "
        "ĐÓNG khi lệnh đóng. **R** tính trên cắt lỗ BAN ĐẦU; **Alpha** = lãi ròng "
        "trừ % đổi của VN-INDEX trong cùng khoảng giữ lệnh. Đọc từ Google Sheets, "
        f"làm mới mỗi {_gss_doc.TTL_DOC_APP // 60} phút.")
    try:
        _nk, _nk_loi = _doc_nhat_ky(), None
    except Exception as _e:
        _nk, _nk_loi = None, f"{type(_e).__name__}: {_e}"
    if _nk_loi:
        st.warning(f"⚠️ Chưa đọc được nhật ký — {_nk_loi}")
    elif _nk is None:
        st.info("Kho ngoài (Google Sheets) chưa cấu hình — nhật ký chỉ nằm trên kho ấy.")
    elif not _nk:
        st.info("Nhật ký chưa có dòng nào.")
    else:
        import nhat_ky_vi_sao as _nkv
        st.dataframe(_bang_nhat_ky(_nk).style.map(
                         _mau_dau, subset=["VN-INDEX so MA50", "Lãi ròng", "R", "Alpha"]),
                     width="stretch", hide_index=True)
        st.caption(f"{len(_nk)} lệnh. Một lệnh không phải bằng chứng — đọc R "
                   f"và Alpha trên nhiều lệnh (bất biến 5).")
        _chon = st.selectbox(
            "Xem chi tiết một lệnh", options=list(range(len(_nk))),
            format_func=lambda i: (f"#{_nk[i]['trade_id']} · {_nk[i]['symbol']}"
                                   f" · tín hiệu {_nk[i]['signal_date']}"),
            key="nhat_ky_chon")
        _ct = _nkv.chi_tiet(_nk[_chon])
        if not _nk[_chon].get("entry_date"):
            st.caption("Lệnh này chưa khớp: điểm từng agent và lý do vào ghi lúc "
                       "khớp; bối cảnh bên dưới chụp lúc có tín hiệu.")
        _c1, _c2, _c3 = st.columns(3)
        with _c1:
            st.markdown("**Điểm từng agent lúc vào**")
            if not _ct["diem_agent"]:
                st.caption("—")
            else:
                st.dataframe(pd.DataFrame(
                    [{"Agent": k.replace("_score", ""), "Điểm": _so(v, "{:.1f}")}
                     for k, v in sorted(_ct["diem_agent"].items(), key=lambda kv: -kv[1])]),
                    width="stretch", hide_index=True)
        with _c2:
            st.markdown("**Bối cảnh lúc tín hiệu**")
            if _ct["boi_canh"]:
                st.dataframe(pd.DataFrame(
                    [{"Mục": _nkv.NHAN_BOI_CANH.get(k, k),
                      "Giá trị": "—" if v is None else (
                          _so(v, "{:,.2f}") if isinstance(v, (int, float)) else str(v))}
                     for k, v in _ct["boi_canh"].items()]),
                    width="stretch", hide_index=True)
            else:
                st.caption("Không chụp được bối cảnh lúc tín hiệu (lệnh chờ có từ trước nhật ký).")
        with _c3:
            st.markdown("**Lý do vào**")
            for _ld in _ct["ly_do"] or ["—"]:
                st.markdown(f"- {_ld}")
            _hk = _nk[_chon].get("hau_kiem_may")
            if _hk:
                st.markdown("**Hậu kiểm máy**")
                _nhan_q, _ = _nhan_quyen_cho_hien()
                _co_nhan = bool(_nhan_q) and str(_nk[_chon].get("trade_id")) in {str(k) for k in _nhan_q}
                for _n in _nkv.hau_kiem_may_hien(_hk, _co_nhan):
                    st.markdown(f"- {_n}")
        # ── HẬU KIỂM BẰNG LỜI (B1, BƯỚC 205) — CHỈ ĐỌC tab `hau_kiem` ─────────
        # Đọc khoá `hau_kiem` của `_doc_so_ban_tin()`, không thêm loader thứ hai: app giữ MỘT
        # đường đọc Sheets. Chỉ hiện bản `DAT` mới nhất của lệnh; app không bao giờ gọi API.
        # Chú thích lỗ GIẢ do sự kiện quyền (BƯỚC 271): chỉ chữ, cho #122 và #128 — đặt TRƯỚC
        # lời B1 để người dùng đọc nó trước khi đọc lời "gap".
        _ct_lo_gia = _sla.chu_thich_hau_kiem(_nk[_chon].get("trade_id"), _so_lenh.lenh_dong)
        if _ct_lo_gia:
            st.warning(_ct_lo_gia)
        import hau_kiem_loi as _hkl_mod
        try:
            _hk_tab = (_doc_so_ban_tin() or {}).get("hau_kiem") or []
            _hkl = _hkl_mod.ban_moi_nhat(_hk_tab, _nk[_chon].get("trade_id"))
        except Exception as _e:
            _hkl = None
            st.caption(f"⚠️ Chưa đọc được hậu kiểm bằng lời — {type(_e).__name__}: {_e}")
        if _hkl:
            st.markdown("**Hậu kiểm bằng lời**")
            st.caption(_hkl_mod.NHAN_HIEN + " — đối chiếu với phân rã của máy ở sổ bài học bên dưới.")
            for _t in _hkl_mod.TRUONG:
                st.markdown(f"**{_hkl_mod.NHAN_TRUONG[_t]}:** {_hkl.get(_t)}")
        # ── TIỀN LỆ (ý 5, BƯỚC 216) — CHỈ ĐỂ HIỆN ─────────────────────────────
        _khoi_tien_le(_nk[_chon], _nk)

    # ── KẾ HOẠCH VÀO LỆNH ĐÃ GHI (BƯỚC 198, B6 phần 2) ───────────────────
    _khoi_ke_hoach_da_ghi()

    # ── SỔ BÀI HỌC (BƯỚC 167) ──────────────────────────────────────────
    _khoi_so_bai_hoc(_nk, _nk_loi)

    # ── SOÁT SỰ KIỆN QUYỀN (BƯỚC 176) ─────────────────────────────────────
    _khoi_su_kien_quyen()

with t_tin:
    # BƯỚC 174 (B2). CHỈ ĐỌC: gom thị trường · việc agent đã làm · vì sao · học được
    # gì của MỘT ngày phiên vào một trang. Dữ liệu từ Google Sheets, không từ
    # paper_trades.db ở máy; mọi phép tính nằm ở `ban_tin` (hàm thuần).
    st.markdown("##### 📰 Bản tin cuối ngày")
    st.caption("Thị trường, việc agent đã làm trong ngày, vì sao, và bài học từ lệnh vừa "
               f"đóng — đọc từ sổ lệnh ẢO trên Google Sheets, làm mới mỗi {_gss_doc.TTL_DOC_APP // 60} phút.")
    try:
        _sbt, _sbt_loi = _doc_so_ban_tin(), None
    except Exception as _e:
        _sbt, _sbt_loi = None, f"{type(_e).__name__}: {_e}"
    if _sbt_loi:
        st.warning(f"⚠️ Chưa đọc được sổ — {_sbt_loi}")
    elif _sbt is None:
        st.info("Kho ngoài (Google Sheets) chưa cấu hình — bản tin chỉ đọc từ kho ấy, "
                "không có bản tin để hiện.")
    else:
        import datetime as _dtm
        import ban_tin as _bantin
        _ngay_gn = _bantin.ngay_gan_nhat(_sbt["quyet_dinh"])
        if _ngay_gn is None:
            st.info("Sổ chưa có quyết định nào — chưa có ngày để lập bản tin.")
        else:
            _ngay_bt = st.date_input("Ngày", value=_dtm.date.fromisoformat(_ngay_gn),
                                     key="ban_tin_ngay")
            try:
                _bt = _bantin.lap_ban_tin(_sbt["quyet_dinh"], _sbt["lenh"], _sbt["nhat_ky"],
                                          _vni_cho_ban_tin(), _ngay_bt.isoformat(),
                                          BUY_THRESHOLD, hau_kiem=_sbt.get("hau_kiem"))
            except Exception as _e:
                _bt = None
                st.warning(f"⚠️ Chưa lập được bản tin — {type(_e).__name__}: {_e}")
            if _bt is not None:
                st.markdown(_bantin.ban_tin_markdown(_bt))

with t_rep:
    # BA THẺ NÀY TỪNG LÀ HAI CHUỖI VIẾT CỨNG (21/08/2026).
    #
    # Thẻ giữa in "Hold {symbol}", thẻ phải in "Doi SL Breakeven" — không
    # phụ thuộc mã, không phụ thuộc điểm, không phụ thuộc gì cả. Chúng hiện
    # ra như kế hoạch giao dịch theo phiên do hệ thống sinh ra, trong khi
    # không thành phần nào sinh ra chúng.
    #
    # Nay cả ba đọc dữ liệu thật, và quan trọng hơn: chúng nói SỰ KIỆN chứ
    # không nói LỜI KHUYÊN. Hệ thống chấm trên nến ngày và không đặt lệnh —
    # nó biết "giá đang ở đâu" và "vị thế đã chạm mốc chưa", nó không biết
    # "nên Hold" hay "nên dời stop-loss".
    _ngay_nay = end_date.strftime("%Y-%m-%d")
    _nen_np, _loi_np = nen_noi_phien(symbol, _ngay_nay)

    # ── Thẻ 2: trong phiên hôm nay ──
    if _nen_np is not None and len(_nen_np):
        _gia_cuoi = float(_nen_np["close"].iloc[-1])
        _mo = float(_nen_np["open"].iloc[0])
        _bien = (_gia_cuoi - _mo) / _mo * 100 if _mo else 0.0
        _np_chinh = f"{_gia_cuoi:,.0f} VNĐ"
        _np_phu = (f"{len(_nen_np)} nến 30' · thấp {_nen_np['low'].min():,.0f}"
                   f" · cao {_nen_np['high'].max():,.0f} · {_bien:+.2f}% từ mở cửa")
        _np_mau = "var(--c-g)" if _bien >= 0 else "var(--c-r)"
    elif _loi_np:
        _np_chinh = "chưa lấy được"
        _np_phu = f"nến nội phiên: {_html.escape(str(_loi_np))}"
        _np_mau = "var(--c-t3)"
    else:
        _np_chinh = "chưa có nến"
        _np_phu = f"phiên {_ngay_nay} chưa có nến 30 phút nào"
        _np_mau = "var(--c-t3)"

    # ── Thẻ 3: vị thế THẬT của mã này trong sổ lệnh ──
    _vt = next((t for t in real_open_trades if t.symbol == symbol), None)
    if _vt is None:
        _vt_chinh = "không có vị thế"
        _vt_phu = f"{_html.escape(symbol)} không nằm trong sổ lệnh đang mở"
        _vt_mau = "var(--c-t3)"
    else:
        _cham = None
        if _nen_np is not None and len(_nen_np):
            try:
                import canh_bao_noi_phien as _cbm
                _cham = _cbm.kiem_mot(
                    {"symbol": symbol, "stop_loss": _vt.stop_loss,
                     "take_profit": _vt.take_profit},
                    _nen_np, end_date if end_date.tzinfo else
                    end_date.replace(tzinfo=_cbm.MUI_GIO_VN))
            except Exception:
                _cham = None
        if _cham is not None:
            _vt_chinh = f"chạm {_cham.loai} lúc {_cham.luc_nen[11:]}"
            _vt_phu = (f"mức {_cham.muc:,.0f} · giá {_cham.gia_cham:,.0f}"
                       f" — sổ lệnh vẫn chấm theo nến NGÀY")
            _vt_mau = "var(--c-r)" if _cham.loai == "SL" else "var(--c-g)"
        else:
            _vt_chinh = "đang mở, chưa chạm mốc"
            _vt_phu = (f"SL {_vt.stop_loss:,.0f} · TP {_vt.take_profit:,.0f}"
                       f" · vào {_vt.entry_date or '—'}")
            _vt_mau = "var(--c-b)"

    _o = ('background:var(--c-s2);border:1px solid var(--c-border);'
          'border-radius:var(--r-card);padding:16px;')
    _nhan = ('font-size:11px;color:var(--c-t3);text-transform:uppercase;'
             'margin-bottom:4px;')
    _phu = 'font-size:11px;color:var(--c-t3);margin-top:4px;'

    st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;">
        <div style="{_o}">
            <div style="{_nhan}">Phân tích hôm nay</div>
            <div style="font-family:var(--fm);font-size:15px;color:var(--c-acc);font-weight:800;">{dyn_rec} {_html.escape(symbol)}</div>
            <div style="{_phu}">Điểm {score:.1f} · {dyn_phase_short}</div>
        </div>
        <div style="{_o}">
            <div style="{_nhan}">Trong phiên {_ngay_nay}</div>
            <div style="font-family:var(--fm);font-size:15px;color:{_np_mau};font-weight:800;">{_np_chinh}</div>
            <div style="{_phu}">{_np_phu}</div>
        </div>
        <div style="{_o}">
            <div style="{_nhan}">Vị thế {_html.escape(symbol)}</div>
            <div style="font-family:var(--fm);font-size:15px;color:{_vt_mau};font-weight:800;">{_vt_chinh}</div>
            <div style="{_phu}">{_vt_phu}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with t_fund:
    # Mọi con số ở tab này đọc từ `fundamental_agent.FundamentalAgent`.
    # Không đọc được thì hiện lý do và DỪNG — không có nhánh nào điền số
    # thay thế. Bản cũ của `financial_collector.py` từng sinh P/E từ
    # `hash(symbol)`, và vì hash chuỗi được ngẫu nhiên hoá theo tiến
    # trình, cùng một mã cho ra P/E khác nhau sau mỗi lần khởi động.
    _fu = (result.get("analyses") or {}).get("fundamental") or {}
    st.markdown(f"##### 📑 Sức khoẻ tài chính — {symbol}")

    if not _fu.get("available"):
        st.warning((_fu.get("signals") or ["Không đọc được báo cáo tài chính."])[0])
    else:
        _cs = _fu["chi_so"]
        _c1, _c2, _c3, _c4 = st.columns(4)
        _c1.metric("Xếp hạng", _fu["xep_hang"], f"{_fu['diem']:.0f}/100")
        _c2.metric("ROE", "—" if _cs.roe_pct is None else f"{_cs.roe_pct:.1f}%")
        _c3.metric("P/E", "—" if _cs.pe is None else f"{_cs.pe:.1f}")
        _c4.metric("P/B", "—" if _cs.pb is None else f"{_cs.pb:.2f}")

        # Hai nhóm ngành, hai bộ chỉ tiêu. Ngân hàng vay tiền là nghiệp vụ
        # chứ không phải rủi ro, nên chấm họ bằng Nợ vay/VCSH là chấm sai
        # bản chất — xem `fundamental_agent._cham_an_toan`.
        _rieng = ([("NIM", _cs.nim_pct, "{:.2f}%"),
                   ("Vốn chủ / Tổng tài sản", _cs.vcsh_tren_tts_pct, "{:.1f}%")]
                  if _cs.nhom == "ngân hàng" else
                  [("Biên lợi nhuận", _cs.bien_ln_pct, "{:.1f}%"),
                   ("Nợ vay / Vốn chủ", _cs.no_vay_tren_vcsh_pct, "{:.0f}%"),
                   ("Khả năng trả lãi", _cs.kha_nang_tra_lai, "{:.1f} lần")])
        _bang = [{"Chỉ tiêu": t,
                  "Giá trị": "—" if v is None else f.format(v)}
                 for t, v, f in _rieng + [
                     ("ROA", _cs.roa_pct, "{:.2f}%"),
                     ("EPS", _cs.eps, "{:,.0f} đ"),
                     ("Tỷ suất cổ tức", _cs.co_tuc_pct, "{:.2f}%"),
                     # Hậu tố "tăng trưởng" trong nhãn là bắt buộc: nguồn
                     # đặt tên ba dòng này y hệt số dư (`total_assets`,
                     # `owners_equity`), mà giá trị lại là phần trăm.
                     ("Tăng trưởng LNST", _cs.ln_tang_pct, "{:+.1f}%"),
                     ("Tăng trưởng vốn chủ", _cs.vcsh_tang_pct, "{:+.1f}%"),
                     ("Tăng trưởng tổng tài sản", _cs.tts_tang_pct, "{:+.1f}%")]]
        st.dataframe(pd.DataFrame(_bang), width="stretch",
                     hide_index=True)

        if _fu.get("canh_bao"):
            st.error("🔴 Cảnh báo: " + " · ".join(_fu["canh_bao"]))
        st.markdown("**Diễn giải**")
        st.markdown("\n".join(f"- {s}" for s in _fu["signals"]))
        st.caption(f"Nhóm: {_cs.nhom} · kỳ báo cáo: năm {_fu['nam']} · "
                   f"nguồn: {_fu['nguon']}")

    st.info(
        "**Ảnh hưởng lên điểm giao dịch: 0.** Agent này chạy đủ và trả số "
        "thật, nhưng `master_agent.TRONG_SO_CO_BAN = 0.0` nên nó không làm "
        "dịch điểm một ly nào.\n\n"
        "Cho tới 22/08/2026 lý do là **không đo được**: gói cộng đồng chỉ "
        "trả 8 quý, mà yếu tố cơ bản có IC ≈ 0,03–0,05 nên lực phát hiện "
        "chỉ ~10%. Gói tài trợ đã mở giới hạn đó — nay lấy được ~34 quý, "
        "lực phát hiện lên khoảng 46% ở IC 0,05. Lý do nay là **chưa chạy "
        "phép đo**, một chuyện khác hẳn.\n\n"
        "Ba thiên lệch còn nguyên: số liệu đã điều chỉnh hồi tố, rổ chỉ "
        "gồm mã còn sống, cửa sổ nằm trong vùng đã tối ưu — cả ba đều đẩy "
        "kết quả ĐẸP lên. Bật trọng số vẫn là một quyết định ĐO LƯỜNG; "
        "xem `experiment_fundamentals.py`.")

with t_pipe:
    # Sơ đồ này VẼ LUỒNG PHÂN TÍCH MỘT MÃ trên app (có TradingView), nên mỗi ô phải là một chặng
    # có thật VÀ chú thích bên dưới phải nói nó KHÔNG phải luồng quét hằng ngày: tranh luận bị vứt
    # (`master_agent`: `post_debate_score = pre_debate_score`), app không ghi Google Sheets
    # (BƯỚC 255, soát pipeline 05/11/2026). Luồng cron thật: README, mục "Một ngày của agent".
    #
    # Ô "Fundamental Agent" bị gỡ ngày 21/08/2026 vì lúc đó không lớp nào
    # như vậy tồn tại. Nay `fundamental_agent.FundamentalAgent` có thật và
    # `master_agent` gọi nó, nên ô được vẽ lại — kèm nhãn nói rõ nó KHÔNG
    # nằm trên đường chấm điểm (trọng số 0), vì vẽ nó vào giữa luồng mà
    # không ghi chú sẽ khẳng định điểm số chảy qua đó.
    #
    # Hai ô ghi "chưa đo" cũng đã thay bằng nhãn thật: TradingView đang trả
    # 15 chỉ báo mỗi lượt, Google Sheets đang là kho sổ lệnh. "Chưa đo" ở
    # đây không phải khiêm tốn mà là sai.
    st.markdown("""
    <div style="padding:16px;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:12px;">
        <div style="background:var(--c-s2);border:1px solid var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;">
            <span style="font-size:18px;">📡</span><br><b style="font-size:11px;">TradingView</b><br><small style="color:var(--c-t3);font-size:11px;">RSI·MACD·ADX</small>
        </div>
        <span>→</span>
        <div style="background:var(--c-s2);border:1px solid var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;">
            <span style="font-size:18px;">📊</span><br><b style="font-size:11px;">Technical Agent</b><br><small style="color:var(--c-t3);font-size:11px;">RSI · MACD</small>
        </div>
        <span>→</span>
        <div style="background:var(--c-s2);border:1px dashed var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;opacity:.75;">
            <span style="font-size:18px;">📑</span><br><b style="font-size:11px;">Fundamental Agent</b><br><small style="color:var(--c-t3);font-size:11px;">BCTC năm · trọng số 0</small>
        </div>
        <span>→</span>
        <div style="background:var(--c-s2);border:1px solid var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;">
            <span style="font-size:18px;">⚔️</span><br><b style="font-size:11px;">Debate Council</b><br><small style="color:var(--c-p);font-size:11px;">Bull vs Bear</small>
        </div>
        <span>→</span>
        <div style="background:var(--c-s2);border:1px solid var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;">
            <span style="font-size:18px;">🏆</span><br><b style="font-size:11px;">Master Strategy</b><br><small style="color:var(--c-t3);font-size:11px;">Final Decision</small>
        </div>
        <span>→</span>
        <div style="background:var(--c-s2);border:1px solid var(--c-border);border-radius:var(--r-input);padding:12px 16px;text-align:center;">
            <span style="font-size:18px;">☁️</span><br><b style="font-size:11px;">Google Sheets</b><br><small style="color:var(--c-t3);font-size:11px;">kho sổ lệnh · app chỉ ĐỌC</small>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.caption(
        "Đây là luồng phân tích MỘT mã khi bạn xem trên app (có TradingView), không phải luồng quét hằng "
        "ngày. Điểm tranh luận của Debate Council KHÔNG vào điểm cuối (`master_agent` gán "
        "`post_debate_score = pre_debate_score`). Lượt quét hằng ngày chạy ở GitHub Actions và đi đường "
        "khác: giá ngày công khai (Entrade → VNDirect → VPS) → chấm điểm (không có TradingView) → "
        "7 cổng → ghi sổ lên Google Sheets; app chỉ "
        "ĐỌC sổ ấy, không ghi. Xem README, mục \"Một ngày của agent\".")

with t_acct:
    # Mọi con số ở đây đi qua paper_metrics.compute(). Bản cũ là HTML tĩnh
    # bê từ ui_prototype.html: 7.361 Tỷ · +636,11% · 1.787 lệnh · PF 1,43 ·
    # WR 61,2% · DD 19,4% — không con số nào tồn tại trong sổ lệnh.
    if so_lenh_perf is None:
        st.warning(f"⚠️ Chưa có số liệu hiệu quả — {_so_lenh.ly_do_khong_co_thong_ke}. "
                   f"Không hiển thị số liệu hiệu quả.")
    else:
        _p = so_lenh_perf
        try:
            # BƯỚC 275: bootstrap 5.000 lượt chỉ tính lại khi chuỗi lợi nhuận của sổ ĐỔI (bộ nhớ khoá
            # theo nội dung); cùng kết quả từng chữ số với `paper_metrics.expectancy_significant`.
            from bo_nho_do_app import expectancy_significant_nho
            _sig = expectancy_significant_nho(list(_so_lenh.lenh_dong))
        except Exception:
            _sig = None

        _o = ('<div style="background:var(--c-s2);border:1px solid var(--c-border);'
              'border-radius:var(--r-input);padding:12px 16px;">')
        _nhan = ('<div style="font-size:11px;color:var(--c-t3);'
                 'text-transform:uppercase;font-weight:700;">')
        _to = '<div style="font-family:var(--fm);font-size:18px;font-weight:800;color:'
        _nho = '<div style="font-size:11px;color:'

        st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:16px;">
        {_o}{_nhan}Loi nhuan cong don (net)</div>
            {_to}var(--c-t1);">{_p.total_net_pct:+.2f}%</div>
            {_nho}var(--c-t3);">{_p.n_trades} lenh da dong</div></div>
        {_o}{_nhan}Ty le thang · Profit factor</div>
            {_to}var(--c-t1);">{_p.win_rate * 100:.1f}%</div>
            {_nho}var(--c-t3);">PF {_p.profit_factor:.2f} · lai TB {_p.avg_win:+.2f}% · lo TB {_p.avg_loss:+.2f}%</div></div>
        {_o}{_nhan}Ky vong moi lenh</div>
            {_to}var(--c-t1);">{_p.expectancy:+.2f}%</div>
            {_nho}var(--c-a);">{(f"KTC 95%: {_sig['ci'][0]:+.2f}% .. {_sig['ci'][1]:+.2f}%" if _sig else "chua co KTC")}</div></div>
        {_o}{_nhan}Sut giam toi da</div>
            {_to}var(--c-t1);">{_p.max_drawdown_pct:.2f}%</div>
            {_nho}var(--c-t3);">Von trien khai: {_p.avg_capital_deployed_pct:.0f}% TB · {_p.peak_capital_deployed_pct:.0f}% dinh</div></div>
    </div>
    """, unsafe_allow_html=True)

        # Nguồn gốc của sổ nói TRƯỚC mọi con số đo trên nó. Một sổ sinh ra
        # từ một lượt mô phỏng và một sổ tích luỹ qua hàng trăm phiên cho
        # ra cùng loại thống kê, nhưng chúng KHÔNG nói cùng một điều — và
        # cách gọi "sổ lệnh thật" đẩy người đọc về phía hiểu sai.
        try:
            from paper_metrics import tom_tat_lo_ghi
            _lo = tom_tat_lo_ghi(so_lenh_tat_ca)
        except Exception:
            _lo = None
        if _lo and _lo["so_lo"]:
            _x = _lo["lo"][0]
            st.warning(
                f"⚠️ SỔ NÀY KHÔNG PHẢI BẢN GHI TÍCH LUỸ — "
                f"{_x['so_lenh']} lệnh được ghi vào đĩa trong "
                f"{_x['giay']:.0f} giây, trong khi tín hiệu của chúng trải "
                f"{_x['tin_hieu_tu']} → {_x['tin_hieu_den']} "
                f"({_x['ngay_trai']} ngày). Đó là dấu vết của MỘT lượt mô "
                f"phỏng. Các con số trên vẫn đúng như phép tính, nhưng "
                f"chúng nói về lượt mô phỏng ấy, không phải về kết quả "
                f"tích luỹ qua từng phiên quét.")

        if _sig and not _sig["significant"]:
            st.warning(f"⚠️ {_sig['verdict']} — kỳ vọng {_p.expectancy:+.2f}% "
                       f"trên {_p.n_trades} lệnh chưa loại được số 0.")
        from paper_metrics import vuot_tran_von as _vuot_tran
        if _vuot_tran(_p.peak_capital_deployed_pct):
            st.error(
                f"🔴 ĐÒN BẨY ẨN: vốn cam kết cùng lúc chạm "
                f"{_p.peak_capital_deployed_pct:.2f}% (trung bình "
                f"{_p.avg_capital_deployed_pct:.0f}%). Lợi nhuận cộng dồn ở "
                f"trên là của một tài khoản vay được, không phải tài khoản "
                f"thật — xem NGUYEN-TAC-DO-LUONG.md, bất biến 7b.")
        st.caption("Nguồn: Google Sheets (tab trades) qua paper_metrics.compute(). "
                   "Sổ lệnh giấy — không phải giao dịch thật.")

with t_bong:
    # BƯỚC 148 (P3b-2). CHỈ ĐỌC sổ đăng ký trong repo — không đọc tab
    # `decisions`, không tính IC nào: tính trên dữ liệu tiến-về-trước trước khi
    # có ứng viên là tiêu mất phần "chưa nhìn" mà vòng xác nhận cần (BƯỚC 144).
    # BƯỚC 157: tên HIỂN THỊ là "Kiểm định chiến lược"; "chấm bóng" là tên nội
    # bộ (module `cham_bong`, sổ `ung-vien.json`) và không được hiện ra đây.
    # BƯỚC 162: phán quyết chỉ đọc ở MỘT mốc (`MOC_DOC` phiên có nhãn). App hiện TIẾN ĐỘ
    # ƯỚC theo lịch (`cham_xac_nhan.bang_tien_do`, không giá, không Sheets) và ẨN Δ/p —
    # chúng không tồn tại trước mốc, và app không có đường nào tính chúng.
    st.markdown("##### 🔬 Kiểm định chiến lược trên phiên mới (forward test)")
    st.caption(
        "Mỗi phương án là một cách chấm điểm cổ phiếu khác. Nó được so với cách đang dùng "
        "trên các phiên SAU ngày đăng ký; dữ liệu để so là điểm và quyết định đã ghi ở tab "
        "`decisions` mỗi lượt quét. Việc chấm chỉ làm MỘT lần, ở mốc đọc, và hiện chưa có "
        "workflow nào chạy lệnh chấm (chạy tay); tab này không tính gì, chỉ hiện sổ đăng ký "
        "và tiến độ ước. Phương án chỉ thay cách đang dùng khi tốt hơn rõ rệt về thống kê — "
        "việc này hiếm.")
    try:
        import cham_bong as _cb
        _so_uv = _cb.doc_so_ung_vien()
        _tt_uv = _cb.tom_tat_so(_so_uv, now_vn().date().isoformat())
        _bang_uv, _uv_loi = _cb.bang_hien_thi(_cb.bang_cong_khai(_so_uv)), None
        import cham_xac_nhan as _cx
        _td_uv = _cx.bang_tien_do(_so_uv, now_vn().date().isoformat())
        _moc_uv = _cb.MOC_DOC
    except Exception as _e:
        _uv_loi = f"{type(_e).__name__}: {_e}"
    if _uv_loi:
        st.warning(f"⚠️ Sổ phương án sai khuôn — {_uv_loi}")
    else:
        _m1, _m2, _m3 = st.columns(3)
        _m1.metric("Số phương án đã đăng ký (K)", _tt_uv["K"])
        _m2.metric("Ngưỡng thống kê để đạt", f"{_tt_uv['nguong']:.4f}")
        _m3.metric("Đăng ký trong tháng", f"{_tt_uv['thang_nay']}/{_tt_uv['tran_thang']}")
        if _bang_uv.empty:
            st.info("Chưa có phương án nào được đăng ký. Phương án đầu tiên được đăng "
                    "ký thẳng, tối đa 1 mỗi tháng.")
        else:
            _bang_uv["Tiến độ tới mốc đọc"] = [_td_uv[_m] for _m in _bang_uv["Phương án"]]
            st.dataframe(_bang_uv, width="stretch", hide_index=True)
            st.caption(f"Kết luận của mỗi phương án chỉ được đọc MỘT lần, khi đủ {_moc_uv} "
                       f"phiên có nhãn đầu tiên (khoảng một năm). Trước mốc đó chỉ hiện tiến "
                       f"độ — chênh lệch và độ tin cậy chưa được tính. Tiến độ là con số ƯỚC "
                       f"theo lịch giao dịch công bố (cận trên); con số thật chỉ có khi chạy "
                       f"lệnh chấm trên máy, và ngoài phạm vi lịch công bố thì chưa tính được.")
            st.caption("“Chưa đủ dữ liệu”: phương án mới đăng ký, chưa có đủ phiên mới "
                       "để so sánh. Mọi phương án đều hiện, kể cả phương án cũ đã rớt "
                       "sàng, vì ngưỡng thống kê tính trên TỔNG số phương án đã đăng ký. "
                       "Nguồn dữ liệu: `docs/ung-vien.json`.")

with t_san_dau:
    _khoi_san_dau()

with t_suc_khoe:
    # BƯỚC 177 (B4). CHỈ ĐỌC: gom mười phép kiểm rời rạc (chuông quét, nguồn đứng,
    # cổng C5, bài học, lệch bản gói, hạng gói, bộ lọc VN-INDEX, cửa tự động, đường
    # ngoài repo, soát tuần) thành một bảng. KHÔNG chạy lúc tải trang: có phép đi mạng
    # và kéo sổ Sheets, nên chỉ chạy khi bấm nút. Trên Streamlit Cloud các phép
    # chỉ-có-nghĩa-ở-máy hiện CHƯA KIỂM ĐƯỢC kèm lý do — không ẩn, không tô xanh.
    import html as _html
    import suc_khoe as _sk
    st.markdown("##### 🩺 Sức khoẻ hệ thống")
    st.caption(
        "Mỗi dòng là một công cụ kiểm đã có sẵn, chạy lần lượt và chỉ đọc. “Chưa kiểm "
        "được” (xám) KHÔNG phải “ổn”: nó nghĩa là phép kiểm không chạy được ở nơi này "
        "(thiếu mạng, thiếu khoá, hoặc chỉ có nghĩa trên máy của người dùng). Vàng là "
        "cảnh báo do chính công cụ khai; đỏ là công cụ nói có việc phải làm.")
    if st.button("Chạy kiểm", key="suc_khoe_chay"):
        _sk_ds = []
        _sk_tong = len(_sk.DANH_MUC)
        _sk_tien = st.progress(0.0, text="Đang kiểm…")
        for _sk_i, _sk_k in enumerate(_sk.kiem_lan_luot(), 1):
            _sk_ds.append(_sk_k)
            _sk_tien.progress(_sk_i / _sk_tong, text=f"{_sk_i}/{_sk_tong} · {_sk_k.ten}")
        _sk_tien.empty()
        st.session_state["suc_khoe_ket_qua"] = _sk_ds
        st.session_state["suc_khoe_luc"] = now_vn().strftime("%d/%m/%Y %H:%M:%S")
    _sk_kq = st.session_state.get("suc_khoe_ket_qua")
    if not _sk_kq:
        st.info("Chưa chạy kiểm. Bấm “Chạy kiểm” — có phép đi mạng và kéo sổ Sheets nên "
                "có thể mất vài phút.")
    else:
        _SK_MAU = {_sk.XANH: ("#30d158", "XANH"), _sk.VANG: ("#ffd60a", "VÀNG"),
                   _sk.DO: ("#ff5a50", "ĐỎ"), _sk.CHUA_KIEM_DUOC: ("#919191", "CHƯA KIỂM ĐƯỢC")}
        _sk_dong = []
        for _r in _sk.dong_hien_thi(_sk_kq):
            _mau, _nhan = _SK_MAU[_r["trang_thai"]]
            _ct = "<br>".join(_html.escape(_d) for _d in _r["chi_tiet"]) or "—"
            _sk_dong.append(
                f"<tr><td style='color:{_mau};font-weight:700;white-space:nowrap;'>● {_nhan}</td>"
                f"<td><b>{_html.escape(_r['ten'])}</b><br><span style='opacity:.7'>"
                f"{_html.escape(_sk.THEO_TEN[_r['ten']].mo_ta)}</span></td>"
                f"<td>{_ct}</td>"
                f"<td><code>{_html.escape(_r['lenh_tai_lap'])}</code></td>"
                f"<td style='white-space:nowrap;'>{_r['thoi_gian_giay']:g}s</td></tr>")
        st.markdown(
            "<table style='width:100%;font-size:12px;'><thead><tr><th>Trạng thái</th>"
            "<th>Phép kiểm</th><th>Chi tiết</th><th>Lệnh tái lập</th><th>Thời gian</th>"
            "</tr></thead><tbody>" + "".join(_sk_dong) + "</tbody></table>",
            unsafe_allow_html=True)
        _sk_dem = {_t: sum(1 for _k in _sk_kq if _k.trang_thai == _t) for _t in _sk.TRANG_THAI}
        st.caption(
            f"Chạy lúc {st.session_state.get('suc_khoe_luc', '?')} (giờ ICT) · "
            f"xanh {_sk_dem[_sk.XANH]} · vàng {_sk_dem[_sk.VANG]} · đỏ {_sk_dem[_sk.DO]} · "
            f"chưa kiểm được {_sk_dem[_sk.CHUA_KIEM_DUOC]}. Cùng bảng này ở dòng lệnh: "
            "`python tools/suc_khoe.py`.")

with t_ban_so:
    _khoi_ban_so_voi_agent()

# ── 8. FOOTER BAR ──────────────────────────────────────────────────
# Đã bỏ "Gemini" (21/08/2026): chữ đó xuất hiện ĐÚNG MỘT LẦN trong
# toàn bộ app, và là ở chính dòng chân trang này. `chatbot_agent.py` không được
# app import lần nào. Ghi tên một thành phần vào chân trang là khẳng
# định nó đang chạy. Giá ngày công khai (`nguon_gia_cong_khai`, từ BƯỚC 267; trước đó vnstock)
# và TradingView thì có thật — đã kiểm,
# TradingView trả 15 chỉ báo mỗi lượt phân tích.
# (BƯỚC 284: đây từng là chú thích HTML `<!-- -->` trong chuỗi gửi ra trình duyệt; nay là chú thích Python.)
st.markdown(f"""
<div style="
    display: flex; justify-content: space-between; align-items: center;
    border-top: 1px solid var(--c-border); padding: 12px 0 8px 0; margin-top: 16px;
    font-size: 11px; color: var(--c-t3); font-family: var(--fm);
">
    <div style="display: flex; gap: 16px;">
        <span>Cap nhat: <b style="color:var(--c-t1);">{now_vn().strftime('%H:%M:%S')} ICT</b></span>
        <span>Nguong: <b style="color:var(--c-acc);">{BUY_THRESHOLD:.1f} pts</b></span>
        <span>Ma dang chon: <b style="color:var(--c-acc);">{_html.escape(symbol)} ({exchange})</b></span>
    </div>
    <div>Vibe Stock Terminal · Multi-Agent AI · Giá ngày công khai + TradingView</div>
</div>
""", unsafe_allow_html=True)
