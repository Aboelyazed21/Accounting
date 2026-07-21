import sqlite3
import webview
import csv
import hashlib
import shutil
import os
import json
import urllib.request
import urllib.parse
import urllib.error
import ssl

# Full Bilingual RTL/LTR UI Template with Free Zero-Key AI Engine (No 402 Errors)
HTML_UI = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise Accounting System</title>
    <!-- Chart.js CDN -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {
            --bg-color: #0f172a;
            --card-bg: #1e293b;
            --card-border: #334155;
            --accent-blue: #38bdf8;
            --primary-blue: #2563eb;
            --primary-hover: #1d4ed8;
            --income-green: #34d399;
            --expense-red: #f87171;
            --warning-yellow: #fbbf24;
            --purple-gradient: linear-gradient(135deg, #a855f7, #d946ef);
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --input-bg: #0f172a;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-primary);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            transition: all 0.3s ease;
        }

        /* AUTHENTICATION SCREEN */
        .auth-wrapper {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            width: 100%;
        }

        .auth-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 40px 32px;
            width: 380px;
            box-shadow: 0 12px 30px rgba(0,0,0,0.6);
            text-align: center;
        }

        .auth-card h2 { font-size: 22px; margin-bottom: 6px; }

        .auth-card p {
            font-size: 13px;
            color: var(--text-secondary);
            margin-bottom: 24px;
        }

        .input-field { margin-bottom: 16px; }

        .input-field label {
            font-size: 12px;
            color: var(--text-secondary);
            display: block;
            margin-bottom: 6px;
            font-weight: 600;
        }

        .input-field input {
            width: 100%;
            height: 42px;
            padding: 0 12px;
            background-color: var(--input-bg);
            border: 1px solid var(--card-border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 14px;
            outline: none;
        }

        .input-field input:focus { border-color: var(--accent-blue); }

        .btn-primary {
            width: 100%;
            height: 42px;
            background-color: var(--primary-blue);
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            margin-top: 8px;
        }

        .btn-primary:hover { background-color: var(--primary-hover); }

        .status-msg { font-size: 13px; margin-top: 14px; display: none; }
        .status-error { color: var(--expense-red); }
        .status-success { color: var(--income-green); }

        /* DASHBOARD SCREEN */
        .dashboard-wrapper {
            display: none;
            padding: 24px;
            flex-direction: column;
            min-height: 100vh;
        }

        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }

        .header h1 { font-size: 22px; font-weight: 700; }

        .header-actions { display: flex; gap: 10px; align-items: center; }

        .btn-lang {
            background: var(--purple-gradient);
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 12px;
            font-weight: 700;
        }

        .btn-action {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            color: var(--text-primary);
            padding: 8px 14px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 12px;
            font-weight: 600;
        }

        .btn-action:hover { border-color: var(--accent-blue); }

        .btn-logout {
            background-color: #dc2626;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 12px;
            font-weight: 600;
        }

        /* Summary Cards */
        .summary-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
            margin-bottom: 20px;
        }

        .card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 16px;
        }

        .card-title {
            font-size: 11px;
            color: var(--text-secondary);
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .card-value { font-size: 22px; font-weight: bold; }
        .val-income { color: var(--income-green); }
        .val-expense { color: var(--expense-red); }
        .val-balance { color: var(--accent-blue); }

        /* Manager Financial Health Progress Bar */
        .health-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 16px;
            margin-bottom: 20px;
        }

        .health-header {
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            color: var(--text-secondary);
            margin-bottom: 8px;
            font-weight: 600;
        }

        .progress-bg {
            width: 100%;
            height: 12px;
            background-color: var(--input-bg);
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid var(--card-border);
        }

        .progress-fill {
            height: 100%;
            width: 0%;
            background-color: var(--income-green);
            transition: width 0.4s ease, background-color 0.4s ease;
        }

        /* Analytics Grid */
        .analytics-grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 16px;
            margin-bottom: 20px;
        }

        .chart-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 16px;
            height: 240px;
            display: flex;
            flex-direction: column;
        }

        .chart-card h3 {
            font-size: 12px;
            color: var(--text-secondary);
            margin-bottom: 10px;
            text-transform: uppercase;
        }

        .chart-container {
            position: relative;
            width: 100%;
            height: 180px;
        }

        /* Form Area */
        .form-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 16px 20px;
            margin-bottom: 20px;
        }

        .form-flex {
            display: flex;
            gap: 12px;
            align-items: flex-end;
            flex-wrap: wrap;
        }

        .form-group { display: flex; flex-direction: column; }

        .form-group label {
            font-size: 12px;
            color: var(--text-secondary);
            margin-bottom: 6px;
            font-weight: 600;
        }

        .form-group input, .form-group select {
            height: 40px;
            padding: 0 12px;
            background-color: var(--input-bg);
            border: 1px solid var(--card-border);
            border-radius: 6px;
            color: var(--text-primary);
            font-size: 13px;
            outline: none;
        }

        .form-group input:focus, .form-group select:focus { border-color: var(--accent-blue); }

        .fg-type { width: 120px; }
        .fg-cat { width: 150px; }
        .fg-amount { width: 140px; }
        .fg-desc { flex: 1; min-width: 180px; }
        .fg-date { width: 150px; }

        .btn-add {
            height: 40px;
            background-color: var(--primary-blue);
            color: white;
            border: none;
            padding: 0 22px;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            font-size: 13px;
            white-space: nowrap;
        }

        .btn-add:hover { background-color: var(--primary-hover); }

        /* Toolbar */
        .toolbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
            gap: 12px;
        }

        .toolbar-left { display: flex; gap: 10px; align-items: center; }

        .search-box input, .filter-select {
            height: 36px;
            padding: 0 12px;
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 6px;
            color: var(--text-primary);
            font-size: 13px;
            outline: none;
        }

        .btn-export {
            height: 36px;
            background-color: #059669;
            color: white;
            border: none;
            padding: 0 16px;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            font-size: 12px;
        }

        .btn-print {
            height: 36px;
            background-color: #6366f1;
            color: white;
            border: none;
            padding: 0 16px;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            font-size: 12px;
        }

        /* Table Area */
        .table-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            overflow: hidden;
            flex-grow: 1;
        }

        table { width: 100%; border-collapse: collapse; font-size: 13px; }

        th {
            background-color: #162032;
            color: var(--text-secondary);
            padding: 12px 16px;
            font-weight: 600;
            font-size: 11px;
            border-bottom: 1px solid var(--card-border);
            text-transform: uppercase;
        }

        td { padding: 12px 16px; border-bottom: 1px solid var(--card-border); }

        .badge { padding: 4px 10px; border-radius: 4px; font-size: 11px; font-weight: 600; }
        .badge-income { background-color: rgba(52, 211, 153, 0.12); color: var(--income-green); }
        .badge-expense { background-color: rgba(248, 113, 113, 0.12); color: var(--expense-red); }
        .badge-cat { background-color: rgba(56, 189, 248, 0.12); color: var(--accent-blue); }

        .btn-delete { background: none; border: none; color: var(--expense-red); cursor: pointer; font-size: 12px; }

        .footer {
            margin-top: auto;
            padding-top: 20px;
            text-align: center;
            font-size: 12px;
            color: var(--text-secondary);
            border-top: 1px solid var(--card-border);
        }

        .footer strong { color: var(--accent-blue); }

        /* MODAL POPUP */
        .modal-overlay {
            position: fixed;
            top:0; left:0; width:100%; height:100%;
            background: rgba(0,0,0,0.7);
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 100;
        }

        .modal-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 28px;
            width: 360px;
        }

        /* ROBOT FAB BUTTON */
        .robot-fab {
            position: fixed;
            bottom: 24px;
            width: 60px;
            height: 60px;
            background: var(--purple-gradient);
            border-radius: 50%;
            display: flex;
            justify-content: center;
            align-items: center;
            cursor: pointer;
            box-shadow: 0 10px 25px rgba(168, 85, 247, 0.5);
            z-index: 99;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            border: 2px solid rgba(255, 255, 255, 0.2);
        }

        html[dir="rtl"] .robot-fab { left: 24px; }
        html[dir="ltr"] .robot-fab { right: 24px; }

        .robot-fab:hover {
            transform: translateY(-5px) scale(1.08);
            box-shadow: 0 15px 35px rgba(168, 85, 247, 0.7);
        }

        /* ROBOT CHAT WINDOW */
        .chat-card {
            position: fixed;
            bottom: 96px;
            width: 360px;
            height: 460px;
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.8);
            display: none;
            flex-direction: column;
            overflow: hidden;
            z-index: 99;
        }

        html[dir="rtl"] .chat-card { left: 24px; }
        html[dir="ltr"] .chat-card { right: 24px; }

        .chat-header {
            background: var(--purple-gradient);
            padding: 14px 18px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 14px;
            font-weight: 700;
            color: white;
        }

        .chat-messages {
            flex-grow: 1;
            padding: 14px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 10px;
            font-size: 13px;
        }

        .chat-msg {
            max-width: 85%;
            padding: 10px 14px;
            border-radius: 12px;
            line-height: 1.4;
            word-wrap: break-word;
        }

        .msg-bot {
            background-color: #0f172a;
            color: var(--text-primary);
            border: 1px solid var(--card-border);
            align-self: flex-start;
        }

        .msg-user {
            background: var(--purple-gradient);
            color: white;
            align-self: flex-end;
            font-weight: 500;
        }

        .chat-input-area {
            padding: 12px;
            border-top: 1px solid var(--card-border);
            background-color: #162032;
        }

        .chat-flex { display: flex; gap: 8px; }

        .chat-text-input {
            flex-grow: 1;
            height: 40px;
            padding: 0 12px;
            font-size: 13px;
            background-color: var(--input-bg);
            border: 1px solid var(--card-border);
            border-radius: 8px;
            color: var(--text-primary);
            outline: none;
        }

        .chat-text-input:focus { border-color: #a855f7; }

        .btn-send {
            height: 40px;
            background: var(--purple-gradient);
            color: white;
            border: none;
            padding: 0 16px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            font-size: 13px;
        }

        @media print {
            body { background-color: white; color: black; padding: 0; }
            .auth-wrapper, .form-card, .toolbar, .btn-logout, .header-actions, .btn-delete, .footer, .analytics-grid, .health-card, .robot-fab, .chat-card { display: none !important; }
            .dashboard-wrapper { display: block !important; padding: 0; }
            .card, .table-card { background: white; border: 1px solid #ccc; color: black; }
            th { background: #f1f5f9; color: black; }
            td { color: black; }
            .val-income, .val-expense, .val-balance { color: black; }
        }
    </style>
</head>
<body>

    <!-- 1. AUTHENTICATION SCREEN -->
    <div class="auth-wrapper" id="auth-screen">
        <div class="auth-card">
            <h2 id="auth-title">تسجيل الدخول للنظام</h2>
            <p id="auth-subtitle">أدخل بيانات الحساب للمتابعة</p>
            
            <div class="input-field">
                <label id="lbl-username">اسم المستخدم</label>
                <input type="text" id="auth-user" placeholder="أدخل اسم المستخدم">
            </div>
            
            <div class="input-field">
                <label id="lbl-password">كلمة السر</label>
                <input type="password" id="auth-pass" placeholder="أدخل كلمة السر">
            </div>

            <button class="btn-primary" id="auth-btn" onclick="handleAuth()">دخول</button>
            <div class="status-msg" id="auth-msg"></div>
        </div>
    </div>

    <!-- 2. DASHBOARD SCREEN -->
    <div class="dashboard-wrapper" id="dashboard-screen">
        <div class="header">
            <h1 id="txt-app-title">نظام إدارة الحسابات والمالية</h1>
            <div class="header-actions">
                <button class="btn-lang" onclick="toggleLanguage()" id="btn-lang-toggle">🌐 English</button>
                <button class="btn-action" onclick="openPasswordModal()" id="btn-pwd-change">تغيير كلمة السر</button>
                <button class="btn-action" onclick="handleBackup()" id="btn-backup">نسخة احتياطية</button>
                <button class="btn-action" onclick="handleRestore()" id="btn-restore">استعادة البيانات</button>
                <button class="btn-logout" onclick="handleLogout()" id="btn-logout">تسجيل الخروج</button>
            </div>
        </div>

        <!-- Summary Metrics -->
        <div class="summary-grid">
            <div class="card">
                <div class="card-title" id="txt-inc-title">إجمالي الإيرادات</div>
                <div class="card-value val-income" id="income-val">0.00</div>
            </div>
            <div class="card">
                <div class="card-title" id="txt-exp-title">إجمالي المصروفات</div>
                <div class="card-value val-expense" id="expense-val">0.00</div>
            </div>
            <div class="card">
                <div class="card-title" id="txt-bal-title">صافي الرصيد المتبقي</div>
                <div class="card-value val-balance" id="balance-val">0.00</div>
            </div>
            <div class="card">
                <div class="card-title" id="txt-topcat-title">أعلى بند مصروفات</div>
                <div class="card-value" style="font-size: 18px; color: var(--accent-blue);" id="top-cat-val">-</div>
            </div>
        </div>

        <!-- Financial Health Visual Meter -->
        <div class="health-card">
            <div class="health-header">
                <span id="txt-health-lbl">مؤشر نسبة الإنفاق من الإيرادات (المصروفات مقارنة بالإيراد)</span>
                <span id="health-ratio-text">0%</span>
            </div>
            <div class="progress-bg">
                <div class="progress-fill" id="health-bar"></div>
            </div>
        </div>

        <!-- Analytics Grid -->
        <div class="analytics-grid">
            <div class="chart-card">
                <h3 id="txt-bar-title">مقارنة التدفقات المالية</h3>
                <div class="chart-container">
                    <canvas id="barChart"></canvas>
                </div>
            </div>
            <div class="chart-card">
                <h3 id="txt-pie-title">توزيع المصروفات حسب التصنيف</h3>
                <div class="chart-container">
                    <canvas id="pieChart"></canvas>
                </div>
            </div>
        </div>

        <!-- Transaction Form -->
        <div class="form-card">
            <div class="form-flex">
                <div class="form-group fg-type">
                    <label id="lbl-type">النوع</label>
                    <select id="type" onchange="updateCategories()"></select>
                </div>
                <div class="form-group fg-cat">
                    <label id="lbl-category">التصنيف</label>
                    <select id="category"></select>
                </div>
                <div class="form-group fg-amount">
                    <label id="lbl-amount">المبلغ</label>
                    <input type="number" id="amount" placeholder="0.00" step="0.01">
                </div>
                <div class="form-group fg-desc">
                    <label id="lbl-desc">الوصف / التفاصيل</label>
                    <input type="text" id="description" placeholder="تفاصيل المعاملة المالية...">
                </div>
                <div class="form-group fg-date">
                    <label id="lbl-date">التاريخ</label>
                    <input type="date" id="date" min="2000-01-01" max="2050-12-31">
                </div>
                <button class="btn-add" onclick="handleAdd()" id="btn-add-record">حفظ المعاملة</button>
            </div>
        </div>

        <!-- Toolbar -->
        <div class="toolbar">
            <div class="toolbar-left">
                <div class="search-box">
                    <input type="text" id="search" placeholder="بحث بالوصف أو التصنيف..." onkeyup="filterData()">
                </div>
                <select class="filter-select" id="date-range" onchange="filterData()">
                    <option value="ALL" id="opt-all">كل الأوقات</option>
                    <option value="TODAY" id="opt-today">اليوم</option>
                    <option value="WEEK" id="opt-week">هذا الأسبوع</option>
                    <option value="MONTH" id="opt-month">هذا الشهر</option>
                    <option value="YEAR" id="opt-year">هذا العام</option>
                </select>
            </div>
            <div style="display: flex; gap: 8px;">
                <button class="btn-print" onclick="window.print()" id="btn-print-rep">طباعة التقرير (PDF)</button>
                <button class="btn-export" onclick="exportToCSV()" id="btn-export-csv">تصدير إلى Excel (CSV)</button>
            </div>
        </div>

        <!-- Transactions Data Table -->
        <div class="table-card">
            <table>
                <thead>
                    <tr>
                        <th id="th-type">النوع</th>
                        <th id="th-category">التصنيف</th>
                        <th id="th-amount">المبلغ</th>
                        <th id="th-desc">الوصف</th>
                        <th id="th-date">التاريخ</th>
                        <th id="th-action">الإجراء</th>
                    </tr>
                </thead>
                <tbody id="table-body">
                    <!-- Dynamic rows -->
                </tbody>
            </table>
        </div>

        <div class="footer">
            <span id="txt-footer">تطوير</span>: <strong>ENG Aboelyazed hatem</strong> &copy; 2026 All Rights Reserved
        </div>
    </div>

    <!-- CHANGE PASSWORD MODAL -->
    <div class="modal-overlay" id="pwd-modal">
        <div class="modal-card">
            <h3 style="margin-bottom: 16px; font-size: 16px;" id="txt-modal-pwd-title">تغيير كلمة السر</h3>
            <div class="input-field">
                <label id="lbl-old-pass">كلمة السر الحالية</label>
                <input type="password" id="old-pass">
            </div>
            <div class="input-field">
                <label id="lbl-new-pass">كلمة السر الجديدة</label>
                <input type="password" id="new-pass">
            </div>
            <button class="btn-primary" onclick="handleChangePassword()" id="btn-pwd-update">تحديث كلمة السر</button>
            <button class="btn-action" style="width: 100%; margin-top: 8px;" onclick="closePasswordModal()" id="btn-pwd-cancel">إلغاء</button>
        </div>
    </div>

    <!-- CUSTOMER SERVICE ROBOT FAB BUTTON -->
    <div class="robot-fab" onclick="toggleChatWindow()" title="AI Support Robot">
        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 12a9 9 0 0 1 18 0" />
            <rect x="6" y="9" width="12" height="9" rx="3" fill="#0f172a" stroke="white" stroke-width="1.5" />
            <circle cx="9.5" cy="13" r="1.2" fill="#38bdf8" />
            <circle cx="14.5" cy="13" r="1.2" fill="#38bdf8" />
            <path d="M10 16c1 0.8 3 0.8 4 0" stroke="white" stroke-width="1.2" />
            <rect x="2" y="10" width="3" height="5" rx="1.5" fill="white" />
            <rect x="19" y="10" width="3" height="5" rx="1.5" fill="white" />
            <path d="M19 14v2a2 2 0 0 1-2 2h-2" stroke="white" stroke-width="1.5" />
        </svg>
    </div>

    <!-- AI CHAT WINDOW -->
    <div class="chat-card" id="chat-window">
        <div class="chat-header">
            <span id="txt-bot-title">🎧 روبوت الدعم الفني الذكي</span>
            <span style="cursor: pointer;" onclick="toggleChatWindow()">✕</span>
        </div>
        <div class="chat-messages" id="chat-msgs">
            <div class="chat-msg msg-bot" id="txt-bot-welcome">
                مرحباً بك! أنا روبوت الدعم الفني الذكي. يسعدني مساعدتك في تحليل الحسابات، مراجعة الأرقام، أو تقديم أي مشورة مالية!
            </div>
        </div>
        <div class="chat-input-area">
            <div class="chat-flex">
                <input type="text" class="chat-text-input" id="chat-text" placeholder="اكتب سؤالك هنا..." onkeypress="if(event.key==='Enter') sendChatMessage()">
                <button class="btn-send" onclick="sendChatMessage()" id="btn-chat-send">إرسال</button>
            </div>
        </div>
    </div>

    <script>
        let currentLang = 'ar';
        let isSetupMode = false;
        let allRecords = [];
        let currentUsername = "";
        let barChartInst = null;
        let pieChartInst = null;

        const translations = {
            ar: {
                langBtn: "🌐 English",
                appTitle: "نظام إدارة الحسابات والمالية",
                loginTitle: "تسجيل الدخول للنظام",
                loginSub: "أدخل بيانات الحساب للمتابعة",
                setupTitle: "إعداد النظام لأول مرة",
                setupSub: "أنشئ حساب المدير الرئيسي للمنظومة",
                userLbl: "اسم المستخدم",
                passLbl: "كلمة السر",
                loginBtn: "تسجيل الدخول",
                setupBtn: "حفظ حساب المدير",
                incValTitle: "إجمالي الإيرادات",
                expValTitle: "إجمالي المصروفات",
                balValTitle: "صافي الرصيد المتبقي",
                topExpenseTitle: "أعلى بند مصروفات",
                healthLbl: "مؤشر نسبة الإنفاق من الإيرادات (المصروفات مقارنة بالإيراد)",
                healthSub: "استهلاك {ratio}% من إجمالي الإيرادات",
                barTitle: "مقارنة التدفقات المالية",
                pieTitle: "توزيع المصروفات حسب التصنيف",
                typeLbl: "النوع",
                catLbl: "التصنيف",
                amountLbl: "المبلغ",
                descLbl: "الوصف / التفاصيل",
                dateLbl: "التاريخ",
                addBtn: "حفظ المعاملة",
                searchPlaceholder: "بحث بالوصف أو التصنيف...",
                optAll: "كل الأوقات",
                optToday: "اليوم",
                optWeek: "هذا الأسبوع",
                optMonth: "هذا الشهر",
                optYear: "هذا العام",
                printBtn: "طباعة التقرير (PDF)",
                exportBtn: "تصدير إلى Excel (CSV)",
                thType: "النوع",
                thCat: "التصنيف",
                thAmount: "المبلغ",
                thDesc: "الوصف",
                thDate: "التاريخ",
                thAction: "الإجراء",
                pwdChangeBtn: "تغيير كلمة السر",
                backupBtn: "نسخة احتياطية",
                restoreBtn: "استعادة البيانات",
                logoutBtn: "تسجيل الخروج",
                botTitle: "🎧 روبوت الدعم الفني الذكي",
                botWelcome: "مرحباً بك! أنا روبوت الدعم الفني الذكي. يسعدني مساعدتك في تحليل الحسابات ومراجعة الأرقام!",
                chatPlaceholder: "اكتب سؤالك هنا...",
                sendBtn: "إرسال",
                deleteText: "حذف",
                incomeName: "إيراد",
                expenseName: "مصروف",
                barLabels: ['الإيرادات', 'المصروفات'],
                thinkingText: "جاري التفكير والإجابة..."
            },
            en: {
                langBtn: "🌐 عربي",
                appTitle: "Financial Accounting System",
                loginTitle: "System Login",
                loginSub: "Enter your credentials to continue",
                setupTitle: "Initial System Setup",
                setupSub: "Create your Master Admin credentials",
                userLbl: "Username",
                passLbl: "Password",
                loginBtn: "Sign In",
                setupBtn: "Set Admin Account",
                incValTitle: "Total Income",
                expValTitle: "Total Expenses",
                balValTitle: "Net Balance",
                topExpenseTitle: "Top Expense Category",
                healthLbl: "Budget Expenditure Ratio (Expenses vs Income)",
                healthSub: "Expended {ratio}% of Total Income",
                barTitle: "Cashflow Comparison",
                pieTitle: "Expenses Distribution",
                typeLbl: "Type",
                catLbl: "Category",
                amountLbl: "Amount",
                descLbl: "Transaction Details",
                dateLbl: "Date",
                addBtn: "Add Record",
                searchPlaceholder: "Search description or category...",
                optAll: "All Time",
                optToday: "Today",
                optWeek: "This Week",
                optMonth: "This Month",
                optYear: "This Year",
                printBtn: "Print Report (PDF)",
                exportBtn: "Export to Excel (CSV)",
                thType: "Type",
                thCat: "Category",
                thAmount: "Amount",
                thDesc: "Description",
                thDate: "Date",
                thAction: "Action",
                pwdChangeBtn: "Change Password",
                backupBtn: "Backup DB",
                restoreBtn: "Restore DB",
                logoutBtn: "Sign Out",
                botTitle: "🎧 AI Support Robot",
                botWelcome: "Hello! I am your AI Support Assistant. I'm here to help analyze your finances and review your numbers!",
                chatPlaceholder: "Type your message here...",
                sendBtn: "Send",
                deleteText: "Delete",
                incomeName: "Income",
                expenseName: "Expense",
                barLabels: ['Income', 'Expenses'],
                thinkingText: "Thinking & Processing..."
            }
        };

        const categoriesMap = {
            ar: {
                'إيراد': ['مبيعات', 'خدمات', 'استثمارات', 'استرداد أموال', 'إيرادات أخرى'],
                'مصروف': ['رواتب', 'إيجار', 'مرافق وفواتير', 'تسويق', 'صيانة', 'مستلزمات', 'مصروفات أخرى']
            },
            en: {
                'Income': ['Sales', 'Services', 'Investments', 'Refunds', 'Other Income'],
                'Expense': ['Salaries', 'Rent', 'Utilities', 'Marketing', 'Maintenance', 'Supplies', 'Other Expense']
            }
        };

        document.getElementById('date').value = new Date().toISOString().split('T')[0];

        function toggleLanguage() {
            currentLang = (currentLang === 'ar') ? 'en' : 'ar';
            applyLanguage();
        }

        function applyLanguage() {
            const t = translations[currentLang];
            const html = document.documentElement;

            html.dir = (currentLang === 'ar') ? 'rtl' : 'ltr';
            html.lang = currentLang;

            document.getElementById('btn-lang-toggle').innerText = t.langBtn;
            document.getElementById('txt-app-title').innerText = t.appTitle;

            document.getElementById('lbl-username').innerText = t.userLbl;
            document.getElementById('lbl-password').innerText = t.passLbl;
            document.getElementById('auth-user').placeholder = t.userLbl;
            document.getElementById('auth-pass').placeholder = t.passLbl;

            if (isSetupMode) {
                document.getElementById('auth-title').innerText = t.setupTitle;
                document.getElementById('auth-subtitle').innerText = t.setupSub;
                document.getElementById('auth-btn').innerText = t.setupBtn;
            } else {
                document.getElementById('auth-title').innerText = t.loginTitle;
                document.getElementById('auth-subtitle').innerText = t.loginSub;
                document.getElementById('auth-btn').innerText = t.loginBtn;
            }

            document.getElementById('txt-inc-title').innerText = t.incValTitle;
            document.getElementById('txt-exp-title').innerText = t.expValTitle;
            document.getElementById('txt-bal-title').innerText = t.balValTitle;
            document.getElementById('txt-topcat-title').innerText = t.topExpenseTitle;
            document.getElementById('txt-health-lbl').innerText = t.healthLbl;

            document.getElementById('txt-bar-title').innerText = t.barTitle;
            document.getElementById('txt-pie-title').innerText = t.pieTitle;

            document.getElementById('lbl-type').innerText = t.typeLbl;
            document.getElementById('lbl-category').innerText = t.catLbl;
            document.getElementById('lbl-amount').innerText = t.amountLbl;
            document.getElementById('lbl-desc').innerText = t.descLbl;
            document.getElementById('lbl-date').innerText = t.dateLbl;
            document.getElementById('btn-add-record').innerText = t.addBtn;

            document.getElementById('search').placeholder = t.searchPlaceholder;
            document.getElementById('opt-all').innerText = t.optAll;
            document.getElementById('opt-today').innerText = t.optToday;
            document.getElementById('opt-week').innerText = t.optWeek;
            document.getElementById('opt-month').innerText = t.optMonth;
            document.getElementById('opt-year').innerText = t.optYear;

            document.getElementById('btn-print-rep').innerText = t.printBtn;
            document.getElementById('btn-export-csv').innerText = t.exportBtn;

            document.getElementById('th-type').innerText = t.thType;
            document.getElementById('th-category').innerText = t.thCat;
            document.getElementById('th-amount').innerText = t.thAmount;
            document.getElementById('th-desc').innerText = t.thDesc;
            document.getElementById('th-date').innerText = t.thDate;
            document.getElementById('th-action').innerText = t.thAction;

            document.getElementById('btn-pwd-change').innerText = t.pwdChangeBtn;
            document.getElementById('btn-backup').innerText = t.backupBtn;
            document.getElementById('btn-restore').innerText = t.restoreBtn;
            document.getElementById('btn-logout').innerText = t.logoutBtn;

            document.getElementById('txt-bot-title').innerText = t.botTitle;
            document.getElementById('txt-bot-welcome').innerText = t.botWelcome;
            document.getElementById('chat-text').placeholder = t.chatPlaceholder;
            document.getElementById('btn-chat-send').innerText = t.sendBtn;

            const typeSel = document.getElementById('type');
            typeSel.innerHTML = `
                <option value="${t.incomeName}">${t.incomeName}</option>
                <option value="${t.expenseName}">${t.expenseName}</option>
            `;

            updateCategories();
            filterData();
        }

        function updateCategories() {
            const type = document.getElementById('type').value;
            const catSelect = document.getElementById('category');
            catSelect.innerHTML = '';
            
            const cats = categoriesMap[currentLang][type] || categoriesMap[currentLang][translations[currentLang].incomeName];
            if (cats) {
                cats.forEach(cat => {
                    const opt = document.createElement('option');
                    opt.value = cat;
                    opt.innerText = cat;
                    catSelect.appendChild(opt);
                });
            }
        }

        window.addEventListener('pywebviewready', async function() {
            const hasUser = await window.pywebview.api.has_registered_user();
            isSetupMode = !hasUser;
            applyLanguage();
        });

        async function handleAuth() {
            const user = document.getElementById('auth-user').value.trim();
            const pass = document.getElementById('auth-pass').value.trim();

            if (!user || !pass) {
                showAuthMsg(currentLang === 'ar' ? 'يرجى ملء جميع الحقول المطلوب.' : 'Please fill in all fields.', 'error');
                return;
            }

            if (isSetupMode) {
                const res = await window.pywebview.api.register_master_user(user, pass);
                if (res.status === 'success') {
                    currentUsername = user;
                    showAuthMsg(currentLang === 'ar' ? 'تم إنشاء الحساب بنجاح!' : 'Account created successfully!', 'success');
                    setTimeout(() => {
                        document.getElementById('auth-screen').style.display = 'none';
                        document.getElementById('dashboard-screen').style.display = 'flex';
                        initDashboard();
                    }, 1000);
                } else {
                    showAuthMsg(res.message, 'error');
                }
            } else {
                const success = await window.pywebview.api.authenticate(user, pass);
                if (success) {
                    currentUsername = user;
                    document.getElementById('auth-screen').style.display = 'none';
                    document.getElementById('dashboard-screen').style.display = 'flex';
                    initDashboard();
                } else {
                    showAuthMsg(currentLang === 'ar' ? 'بيانات غير صحيحة.' : 'Invalid credentials.', 'error');
                }
            }
        }

        function showAuthMsg(msg, type) {
            const msgDiv = document.getElementById('auth-msg');
            msgDiv.innerText = msg;
            msgDiv.className = 'status-msg ' + (type === 'error' ? 'status-error' : 'status-success');
            msgDiv.style.display = 'block';
        }

        function handleLogout() {
            document.getElementById('auth-user').value = '';
            document.getElementById('auth-pass').value = '';
            document.getElementById('auth-msg').style.display = 'none';
            document.getElementById('dashboard-screen').style.display = 'none';
            document.getElementById('auth-screen').style.display = 'flex';
            isSetupMode = false;
            applyLanguage();
        }

        async function initDashboard() {
            allRecords = await window.pywebview.api.get_transactions();
            initCharts();
            filterData();
        }

        function filterData() {
            const query = document.getElementById('search').value.toLowerCase();
            const range = document.getElementById('date-range').value;
            const now = new Date();

            let filtered = allRecords.filter(item => {
                const matchesSearch = (item.description && item.description.toLowerCase().includes(query)) ||
                                      (item.category && item.category.toLowerCase().includes(query)) ||
                                      item.date.includes(query) ||
                                      item.type.toLowerCase().includes(query);

                if (!matchesSearch) return false;

                const itemDate = new Date(item.date);
                if (range === 'TODAY') {
                    return itemDate.toDateString() === now.toDateString();
                } else if (range === 'WEEK') {
                    const oneWeekAgo = new Date();
                    oneWeekAgo.setDate(now.getDate() - 7);
                    return itemDate >= oneWeekAgo && itemDate <= now;
                } else if (range === 'MONTH') {
                    return itemDate.getMonth() === now.getMonth() && itemDate.getFullYear() === now.getFullYear();
                } else if (range === 'YEAR') {
                    return itemDate.getFullYear() === now.getFullYear();
                }
                return true;
            });

            updateMetricsAndCharts(filtered);
            renderTable(filtered);
        }

        function updateMetricsAndCharts(records) {
            let income = 0;
            let expense = 0;
            let categoryExpenses = {};

            records.forEach(r => {
                const isInc = (r.type === 'إيراد' || r.type === 'Income');
                if (isInc) {
                    income += r.amount;
                } else {
                    expense += r.amount;
                    categoryExpenses[r.category] = (categoryExpenses[r.category] || 0) + r.amount;
                }
            });

            let topCat = '-';
            let maxExpense = 0;
            for (let cat in categoryExpenses) {
                if (categoryExpenses[cat] > maxExpense) {
                    maxExpense = categoryExpenses[cat];
                    topCat = cat + ' (' + maxExpense.toFixed(0) + ')';
                }
            }

            document.getElementById('income-val').innerText = income.toFixed(2);
            document.getElementById('expense-val').innerText = expense.toFixed(2);
            document.getElementById('balance-val').innerText = (income - expense).toFixed(2);
            document.getElementById('top-cat-val').innerText = topCat;

            let ratio = income > 0 ? (expense / income) * 100 : (expense > 0 ? 100 : 0);
            let clampedRatio = Math.min(ratio, 100);
            const healthBar = document.getElementById('health-bar');
            
            healthBar.style.width = clampedRatio + '%';
            document.getElementById('health-ratio-text').innerText = translations[currentLang].healthSub.replace('{ratio}', ratio.toFixed(1));

            if (ratio < 50) {
                healthBar.style.backgroundColor = '#34d399';
            } else if (ratio < 80) {
                healthBar.style.backgroundColor = '#fbbf24';
            } else {
                healthBar.style.backgroundColor = '#f87171';
            }

            if (barChartInst) {
                barChartInst.data.labels = translations[currentLang].barLabels;
                barChartInst.data.datasets[0].data = [income, expense];
                barChartInst.update();
            }

            if (pieChartInst) {
                pieChartInst.data.labels = Object.keys(categoryExpenses);
                pieChartInst.data.datasets[0].data = Object.values(categoryExpenses);
                pieChartInst.update();
            }
        }

        function renderTable(data) {
            const tbody = document.getElementById('table-body');
            tbody.innerHTML = '';

            data.forEach(item => {
                const tr = document.createElement('tr');
                const isIncome = (item.type === 'إيراد' || item.type === 'Income');
                const badgeClass = isIncome ? 'badge-income' : 'badge-expense';
                
                tr.innerHTML = `
                    <td><span class="badge ${badgeClass}">${item.type}</span></td>
                    <td><span class="badge badge-cat">${item.category || '-'}</span></td>
                    <td style="font-weight: 600;">${item.amount.toFixed(2)}</td>
                    <td>${item.description || '-'}</td>
                    <td>${item.date}</td>
                    <td><button class="btn-delete" onclick="handleDelete(${item.id})">${translations[currentLang].deleteText}</button></td>
                `;
                tbody.appendChild(tr);
            });
        }

        function initCharts() {
            if (barChartInst) barChartInst.destroy();
            if (pieChartInst) pieChartInst.destroy();

            const ctxBar = document.getElementById('barChart').getContext('2d');
            barChartInst = new Chart(ctxBar, {
                type: 'bar',
                data: {
                    labels: translations[currentLang].barLabels,
                    datasets: [{
                        data: [0, 0],
                        backgroundColor: ['#34d399', '#f87171'],
                        borderRadius: 6
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        y: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' } },
                        x: { ticks: { color: '#94a3b8' }, grid: { display: false } }
                    }
                }
            });

            const ctxPie = document.getElementById('pieChart').getContext('2d');
            pieChartInst = new Chart(ctxPie, {
                type: 'doughnut',
                data: {
                    labels: [],
                    datasets: [{
                        data: [],
                        backgroundColor: ['#38bdf8', '#fbbf24', '#f87171', '#a78bfa', '#34d399', '#f472b6']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { position: 'right', labels: { color: '#94a3b8', boxWidth: 10 } } }
                }
            });
        }

        async function handleAdd() {
            try {
                const type = document.getElementById('type').value;
                const category = document.getElementById('category').value || 'General';
                const amount = parseFloat(document.getElementById('amount').value);
                const description = document.getElementById('description').value;
                const date = document.getElementById('date').value;

                if (isNaN(amount) || amount <= 0 || !date) {
                    alert(currentLang === 'ar' ? 'يرجى إدخال مبلغ صحيح وتاريخ.' : 'Please enter valid amount and date.');
                    return;
                }

                await window.pywebview.api.add_transaction(type, category, amount, description, date);
                
                document.getElementById('amount').value = '';
                document.getElementById('description').value = '';
                
                allRecords = await window.pywebview.api.get_transactions();
                filterData();
            } catch (err) {
                alert('Error: ' + err);
            }
        }

        async function handleDelete(id) {
            if (confirm(currentLang === 'ar' ? 'هل أنت تأكد من حذف هذه المعاملة؟' : 'Are you sure you want to delete this transaction?')) {
                await window.pywebview.api.delete_transaction(id);
                allRecords = await window.pywebview.api.get_transactions();
                filterData();
            }
        }

        async function exportToCSV() {
            const res = await window.pywebview.api.export_to_csv();
            if (res.status === 'success') alert(currentLang === 'ar' ? 'تم حفظ الملف بنجاح!' : 'File saved successfully!');
            else if (res.status === 'error') alert('Error: ' + res.message);
        }

        async function handleBackup() {
            const res = await window.pywebview.api.backup_database();
            if (res.status === 'success') alert(currentLang === 'ar' ? 'تم استخراج النسخة الاحتياطية بنجاح!' : 'Database backed up successfully!');
            else if (res.status === 'error') alert('Error: ' + res.message);
        }

        async function handleRestore() {
            if (confirm(currentLang === 'ar' ? 'استعادة قاعدة البيانات ستستبدل البيانات الحالية. هل تريد الاستمرار؟' : 'Restoring database will overwrite current data. Continue?')) {
                const res = await window.pywebview.api.restore_database();
                if (res.status === 'success') {
                    alert(currentLang === 'ar' ? 'تمت استعادة البيانات بنجاح!' : 'Database restored successfully!');
                    initDashboard();
                } else if (res.status === 'error') {
                    alert('Error: ' + res.message);
                }
            }
        }

        function openPasswordModal() { document.getElementById('pwd-modal').style.display = 'flex'; }
        function closePasswordModal() { document.getElementById('pwd-modal').style.display = 'none'; }

        async function handleChangePassword() {
            const oldPass = document.getElementById('old-pass').value;
            const newPass = document.getElementById('new-pass').value;

            if (!oldPass || !newPass) {
                alert(currentLang === 'ar' ? 'يرجى كتابة كلمة السر القديمة والجديدة.' : 'Please fill in both password fields.');
                return;
            }

            const res = await window.pywebview.api.change_password(currentUsername, oldPass, newPass);
            if (res.status === 'success') {
                alert(currentLang === 'ar' ? 'تم تحديث كلمة السر بنجاح!' : 'Password updated successfully!');
                closePasswordModal();
            } else {
                alert('Error: ' + res.message);
            }
        }

        /* CUSTOMER SUPPORT ROBOT CHAT LOGIC */
        function toggleChatWindow() {
            const chatWin = document.getElementById('chat-window');
            chatWin.style.display = (chatWin.style.display === 'flex') ? 'none' : 'flex';
        }

        async function sendChatMessage() {
            const inputEl = document.getElementById('chat-text');
            const msgsBox = document.getElementById('chat-msgs');

            const text = inputEl.value.trim();
            if (!text) return;

            const uDiv = document.createElement('div');
            uDiv.className = 'chat-msg msg-user';
            uDiv.innerText = text;
            msgsBox.appendChild(uDiv);

            inputEl.value = '';
            msgsBox.scrollTop = msgsBox.scrollHeight;

            const income = document.getElementById('income-val').innerText;
            const expense = document.getElementById('expense-val').innerText;
            const balance = document.getElementById('balance-val').innerText;
            const context = { income, expense, balance };

            const tDiv = document.createElement('div');
            tDiv.className = 'chat-msg msg-bot';
            tDiv.innerText = translations[currentLang].thinkingText;
            msgsBox.appendChild(tDiv);
            msgsBox.scrollTop = msgsBox.scrollHeight;

            try {
                const res = await window.pywebview.api.ask_ai(text, context, currentLang);
                if (tDiv.parentNode) msgsBox.removeChild(tDiv);

                const bDiv = document.createElement('div');
                bDiv.className = 'chat-msg msg-bot';
                if (res.status === 'success') {
                    bDiv.innerText = res.reply;
                } else {
                    bDiv.innerText = res.message;
                }
                msgsBox.appendChild(bDiv);
            } catch (err) {
                if (tDiv.parentNode) msgsBox.removeChild(tDiv);
                const bDiv = document.createElement('div');
                bDiv.className = 'chat-msg msg-bot';
                bDiv.innerText = 'Error: ' + err;
                msgsBox.appendChild(bDiv);
            }
            msgsBox.scrollTop = msgsBox.scrollHeight;
        }
    </script>
</body>
</html>
"""

class AccountingAPI:
    """Enterprise Backend API using Google GenAI SDK with Bilingual Intelligence"""
    
    def __init__(self):
        self.init_db()

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def init_db(self):
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        
        cursor.execute("PRAGMA journal_mode=WAL;")
        cursor.execute("PRAGMA synchronous=NORMAL;")
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'General',
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        """)
        
        try:
            cursor.execute("ALTER TABLE transactions ADD COLUMN category TEXT DEFAULT 'General'")
        except sqlite3.OperationalError:
            pass

        cursor.execute("CREATE INDEX IF NOT EXISTS idx_date ON transactions(date);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_type ON transactions(type);")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)
        
        conn.commit()
        conn.close()

    def has_registered_user(self):
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0

    def register_master_user(self, username, password):
        if self.has_registered_user():
            return {"status": "error", "message": "Master admin already registered."}

        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        try:
            hashed_pass = self.hash_password(password)
            cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed_pass))
            conn.commit()
            conn.close()
            return {"status": "success"}
        except Exception as e:
            conn.close()
            return {"status": "error", "message": str(e)}

    def authenticate(self, username, password):
        hashed = self.hash_password(password)
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE username = ? AND password_hash = ?", (username, hashed))
        user = cursor.fetchone()
        conn.close()
        return user is not None

    def change_password(self, username, old_password, new_password):
        if not self.authenticate(username, old_password):
            return {"status": "error", "message": "Current password is incorrect."}

        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        new_hashed = self.hash_password(new_password)
        cursor.execute("UPDATE users SET password_hash = ? WHERE username = ?", (new_hashed, username))
        conn.commit()
        conn.close()
        return {"status": "success"}

    def add_transaction(self, t_type, category, amount, description, date):
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO transactions (type, category, amount, description, date) VALUES (?, ?, ?, ?, ?)",
            (t_type, category, amount, description, date)
        )
        conn.commit()
        conn.close()
        return True

    def get_transactions(self):
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, type, category, amount, description, date FROM transactions ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()

        return [
            {"id": r[0], "type": r[1], "category": r[2] if r[2] else 'General', "amount": r[3], "description": r[4], "date": r[5]}
            for r in rows
        ]

    def delete_transaction(self, record_id):
        conn = sqlite3.connect("accounting.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM transactions WHERE id = ?", (record_id,))
        conn.commit()
        conn.close()
        return True

    def export_to_csv(self):
        records = self.get_transactions()
        if not records:
            return {"status": "error", "message": "No data to export."}

        file_path = webview.windows[0].create_file_dialog(
            webview.SAVE_DIALOG,
            save_filename="financial_report.csv",
            file_types=("CSV Files (*.csv)", "All files (*.*)")
        )

        if file_path:
            save_location = file_path[0] if isinstance(file_path, (list, tuple)) else file_path
            if not save_location.endswith(".csv"):
                save_location += ".csv"

            try:
                with open(save_location, mode="w", newline="", encoding="utf-8-sig") as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Type", "Category", "Amount", "Description", "Date"])
                    for r in records:
                        writer.writerow([r["id"], r["type"], r["category"], r["amount"], r["description"], r["date"]])
                return {"status": "success", "message": "Saved"}
            except Exception as e:
                return {"status": "error", "message": str(e)}

        return {"status": "cancelled", "message": "Cancelled"}

    def backup_database(self):
        if not os.path.exists("accounting.db"):
            return {"status": "error", "message": "Database file not found."}

        file_path = webview.windows[0].create_file_dialog(
            webview.SAVE_DIALOG,
            save_filename="accounting_backup.db",
            file_types=("Database Files (*.db)", "All files (*.*)")
        )

        if file_path:
            save_location = file_path[0] if isinstance(file_path, (list, tuple)) else file_path
            try:
                shutil.copyfile("accounting.db", save_location)
                return {"status": "success"}
            except Exception as e:
                return {"status": "error", "message": str(e)}

        return {"status": "cancelled", "message": "Cancelled"}

    def restore_database(self):
        file_path = webview.windows[0].create_file_dialog(
            webview.OPEN_DIALOG,
            file_types=("Database Files (*.db)", "All files (*.*)")
        )

        if file_path:
            open_location = file_path[0] if isinstance(file_path, (list, tuple)) else file_path
            try:
                shutil.copyfile(open_location, "accounting.db")
                self.init_db()
                return {"status": "success"}
            except Exception as e:
                return {"status": "error", "message": str(e)}

        return {"status": "cancelled", "message": "Cancelled"}

    def ask_ai(self, user_message, context, lang="ar"):
        """Ask Gemini via Google GenAI SDK with Auto Fallback Models and Language Switching"""
        try:
            if lang == "en":
                prompt = f"""
You are a professional financial AI assistant embedded in a desktop accounting app.
Current User Dashboard Live Figures:
- Total Income: {context.get('income')}
- Total Expenses: {context.get('expense')}
- Net Balance: {context.get('balance')}

User Question: {user_message}

Answer concisely, politely, and accurately in ENGLISH.
"""
            else:
                prompt = f"""
أنت مساعد مالي ومحاسبي ذكي ومؤدب داخل برنامج محاسبة.
بيانات الشاشة الحالية للمستخدم:
- إجمالي الإيرادات: {context.get('income')}
- إجمالي المصروفات: {context.get('expense')}
- صافي الرصيد المتبقي: {context.get('balance')}

سؤال المستخدم: {user_message}

أجب باللغة العربية بطريقة مباشرة ومختصرة ودقيقة.
"""

            client = genai.Client(api_key=GEMINI_API_KEY.strip())

            # Official Production Models
            models_to_try = ["gemini-2.0-flash", "gemini-1.5-flash"]
            last_err = None

            for model_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                    )
                    return {
                        "status": "success",
                        "reply": response.text
                    }
                except Exception as e:
                    last_err = e
                    continue

            return {
                "status": "error",
                "message": f"Google Error: {str(last_err)}\nTip: Generate a free API key starting with 'AIzaSy' from Google AI Studio (aistudio.google.com)."
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

if __name__ == "__main__":
    api = AccountingAPI()

    webview.create_window(
        title="Accounting & Financial Management System",
        html=HTML_UI,
        js_api=api,
        width=1100,
        height=800,
        resizable=True
    )
    webview.start()