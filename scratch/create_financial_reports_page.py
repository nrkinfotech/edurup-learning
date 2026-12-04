import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Financial Reports | Finance | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <style>
    :root {
      --bg-sidebar: #0B132B;
      --bg-body: #F4F7FC;
      --card-bg: #FFFFFF;
      --border: #E2E8F0;
      --border-light: #F1F5F9;
      --text-main: #0F172A;
      --text-muted: #64748B;
      --text-sub: #94A3B8;
      --primary: #2563EB;
      --primary-hover: #1D4ED8;
      --primary-light: #EFF6FF;
      --success: #16A34A;
      --success-light: #DCFCE7;
      --warning: #D97706;
      --warning-light: #FEF3C7;
      --danger: #DC2626;
      --danger-light: #FEE2E2;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    body {
      background: var(--bg-body);
      color: var(--text-main);
      display: flex;
      min-height: 100vh;
      overflow-x: hidden;
    }

    main.main-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
      background: var(--bg-body);
    }

    /* ---------------- TOP NAVBAR ---------------- */
    .top-header {
      background: #FFFFFF;
      height: 68px;
      padding: 0 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 40;
    }

    .header-left {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .mobile-toggle-btn {
      display: none;
      background: none;
      border: 1px solid var(--border);
      border-radius: 8px;
      width: 38px;
      height: 38px;
      font-size: 16px;
      color: var(--text-main);
      cursor: pointer;
      align-items: center;
      justify-content: center;
    }

    .search-bar-wrap {
      position: relative;
      width: 440px;
      max-width: 100%;
    }

    .search-bar-wrap i {
      position: absolute;
      left: 15px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 14px;
    }

    .search-bar-wrap input {
      width: 100%;
      padding: 10px 16px 10px 42px;
      border: 1px solid #E2E8F0;
      border-radius: 10px;
      font-size: 13.5px;
      background: #F1F5F9;
      color: var(--text-main);
      outline: none;
    }

    .header-right {
      display: flex;
      align-items: center;
      gap: 18px;
    }

    .header-icon-btn {
      position: relative;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      border: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-muted);
      cursor: pointer;
      background: #FFFFFF;
    }

    .notif-dot {
      position: absolute;
      top: 8px;
      right: 9px;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #EF4444;
      border: 2px solid #FFFFFF;
    }

    .user-profile {
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 10px;
    }

    .user-avatar {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: linear-gradient(135deg, #6366F1, #4F46E5);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 13px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .user-info { line-height: 1.25; }
    .user-info .name { font-size: 13.5px; font-weight: 700; color: var(--text-main); }
    .user-info .role { font-size: 11px; font-weight: 500; color: var(--text-muted); }

    /* ---------------- PAGE CONTENT ---------------- */
    .page-content {
      padding: 18px 26px 48px;
      max-width: 1580px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .breadcrumbs {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .breadcrumbs a {
      color: var(--text-muted);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .breadcrumbs .sep { font-size: 10px; color: var(--text-sub); }
    .breadcrumbs .current { color: var(--primary); font-weight: 600; }

    /* Title Row */
    .page-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box {
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }

    .page-icon-badge {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .page-title-text h1 {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }

    .page-title-text p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    .header-controls {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .period-select-wrap {
      position: relative;
      display: inline-flex;
      align-items: center;
    }

    .period-select-wrap i {
      position: absolute;
      left: 12px;
      color: var(--text-muted);
      font-size: 13px;
      pointer-events: none;
    }

    .period-select {
      padding: 9px 14px 9px 34px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      outline: none;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 16px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      border-radius: 10px;
      border: none;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }

    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      border-radius: 10px;
      border: 1px solid var(--border);
      cursor: pointer;
    }

    /* ---------------- SUB-NAV 7 TABS ---------------- */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 8px;
    }

    @media (max-width: 1200px) {
      .subnav-tabs { grid-template-columns: repeat(4, 1fr); }
    }

    @media (max-width: 650px) {
      .subnav-tabs { grid-template-columns: repeat(2, 1fr); }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      padding: 9px 10px;
      border-radius: 10px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      transition: all 0.2s ease;
      white-space: nowrap;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 6 KPI CARDS ROW ---------------- */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 12px;
    }

    @media (max-width: 1360px) {
      .kpi-grid { grid-template-columns: repeat(3, 1fr); }
    }

    @media (max-width: 768px) {
      .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
      display: flex;
      align-items: center;
      gap: 11px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-icon-box {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }

    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-rose { background: #FFE4E6; color: #E11D48; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-pink { background: #FCE7F3; color: #DB2777; }

    .kpi-body { min-width: 0; }
    .kpi-val {
      font-size: 16.5px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.15;
    }
    .kpi-lbl {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      margin-bottom: 4px;
    }
    .delta-pill {
      display: inline-block;
      padding: 1px 7px;
      border-radius: 5px;
      font-weight: 700;
      font-size: 10px;
    }
    .dp-green { background: #DCFCE7; color: #15803D; }
    .dp-red { background: #FEE2E2; color: #DC2626; }

    /* ---------------- ROW 2: 3 ANALYTICS CHARTS ---------------- */
    .analytics-grid-3 {
      display: grid;
      grid-template-columns: 1.25fr 1.05fr 1fr;
      gap: 14px;
    }

    @media (max-width: 1220px) {
      .analytics-grid-3 { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      display: flex;
      flex-direction: column;
    }

    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }

    .card-title-left {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .card-title-left i { color: var(--primary); }

    .chart-inline-legend {
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .cil-item { display: inline-flex; align-items: center; gap: 5px; }
    .cil-sq { width: 9px; height: 9px; border-radius: 2px; display: inline-block; }

    .trend-chart-wrap {
      position: relative;
      height: 190px;
      width: 100%;
    }

    .donut-layout {
      display: flex;
      align-items: center;
      gap: 14px;
      flex: 1;
    }

    @media (max-width: 520px) {
      .donut-layout { flex-direction: column; }
    }

    .donut-container {
      position: relative;
      width: 138px;
      height: 138px;
      flex-shrink: 0;
    }

    .donut-center-label {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      pointer-events: none;
      text-align: center;
    }

    .donut-center-val { font-size: 15px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .donut-center-sub { font-size: 9.5px; font-weight: 600; color: var(--text-muted); margin-top: 2px; line-height: 1.2; }

    .donut-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .legend-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11px;
      gap: 6px;
    }

    .legend-label {
      display: flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      color: var(--text-main);
    }

    .legend-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
    .legend-val { font-weight: 700; color: var(--text-main); white-space: nowrap; }
    .legend-val span { color: var(--text-muted); font-weight: 600; }

    /* ---------------- ROW 3: P&L + COURSE REVENUE + INSIGHTS ---------------- */
    .summary-grid-3 {
      display: grid;
      grid-template-columns: 1fr 1.15fr 1fr;
      gap: 14px;
    }

    @media (max-width: 1200px) {
      .summary-grid-3 { grid-template-columns: 1fr; }
    }

    .pnl-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0 5px;
      font-size: 12px;
    }

    .pnl-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 4px 10px 6px;
      text-align: left;
    }

    .pnl-table th:not(:first-child),
    .pnl-table td:not(:first-child) {
      text-align: right;
    }

    .pnl-table td {
      padding: 8px 10px;
      font-weight: 600;
      color: var(--text-main);
    }

    .pnl-table tr.row-blue td { background: #EFF6FF; }
    .pnl-table tr.row-rose td { background: #FFF1F2; }
    .pnl-table tr.row-green td { background: #DCFCE7; font-weight: 800; color: #166534; }
    .pnl-table td:first-child { border-top-left-radius: 8px; border-bottom-left-radius: 8px; }
    .pnl-table td:last-child { border-top-right-radius: 8px; border-bottom-right-radius: 8px; }

    /* Course-wise Revenue Table */
    .course-rev-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }

    .course-rev-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 4px 4px 8px;
      text-align: left;
      border-bottom: 1px solid var(--border-light);
    }

    .course-rev-table td {
      padding: 7px 4px;
      font-weight: 600;
      color: var(--text-main);
    }

    .hbar-track {
      height: 8px;
      background: #F1F5F9;
      border-radius: 99px;
      overflow: hidden;
      min-width: 75px;
    }

    .hbar-fill {
      height: 100%;
      background: linear-gradient(90deg, #2563EB, #3B82F6);
      border-radius: 99px;
    }

    /* Key Financial Insights */
    .insights-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
      flex: 1;
      justify-content: center;
    }

    .insight-item {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      font-size: 12px;
      color: var(--text-main);
      font-weight: 500;
      line-height: 1.35;
    }

    .insight-item i {
      color: #16A34A;
      font-size: 14px;
      margin-top: 1px;
      flex-shrink: 0;
    }

    /* ---------------- ROW 4: AVAILABLE REPORTS + SCHEDULE REPORTS ---------------- */
    .bottom-grid-2 {
      display: grid;
      grid-template-columns: 2.05fr 1fr;
      gap: 14px;
    }

    @media (max-width: 1200px) {
      .bottom-grid-2 { grid-template-columns: 1fr; }
    }

    .reports-tiles-grid {
      display: grid;
      grid-template-columns: repeat(8, 1fr);
      gap: 10px;
    }

    @media (max-width: 1100px) {
      .reports-tiles-grid { grid-template-columns: repeat(4, 1fr); }
    }

    @media (max-width: 600px) {
      .reports-tiles-grid { grid-template-columns: repeat(2, 1fr); }
    }

    .report-tile {
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 6px;
      background: #FAFBFD;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      gap: 7px;
      cursor: pointer;
      transition: all 0.2s;
    }

    .report-tile:hover {
      background: #FFFFFF;
      border-color: #93C5FD;
      transform: translateY(-2px);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.08);
    }

    .rt-icon {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
    }

    .report-tile span {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.25;
    }

    /* Schedule Reports Card */
    .btn-create-schedule {
      padding: 6px 11px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .schedule-item-box {
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      background: #FAFBFD;
      margin-top: 8px;
    }

    .sch-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .sch-icon {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: #EFF6FF;
      color: var(--primary);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
    }

    .sch-title { font-size: 12.5px; font-weight: 700; color: var(--text-main); }
    .sch-sub { font-size: 11px; color: var(--text-muted); margin-top: 2px; }

    .sch-right {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .badge-active {
      background: #DCFCE7;
      color: #15803D;
      font-size: 10.5px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 6px;
    }

    /* ---------------- MODAL ---------------- */
    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.5);
      backdrop-filter: blur(4px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      padding: 20px;
    }

    .modal-overlay.open { display: flex; }

    .modal-dialog {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 460px;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      overflow: hidden;
    }

    .modal-head {
      padding: 16px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-head h3 { font-size: 15.5px; font-weight: 700; }
    .btn-modal-close { background: none; border: none; font-size: 17px; color: var(--text-muted); cursor: pointer; }
    .modal-body { padding: 18px 20px; display: flex; flex-direction: column; gap: 12px; }
    .form-group { display: flex; flex-direction: column; gap: 5px; }
    .form-group label { font-size: 12px; font-weight: 600; color: var(--text-muted); }
    .form-input { padding: 9px 12px; border: 1px solid var(--border); border-radius: 8px; font-size: 13px; outline: none; }
    .modal-footer { padding: 14px 20px; border-top: 1px solid var(--border); display: flex; justify-content: flex-end; gap: 10px; }
  </style>
</head>
<body>

  <!-- ================= SIDEBAR PLACEHOLDER ================= -->
  <aside class="sidebar" id="adminSidebar">
    <!-- Populated by scratch/unify_admin_sidebar.py -->
  </aside>

  <!-- ================= MAIN CONTENT ================= -->
  <main class="main-content">

    <!-- TOP NAVBAR -->
    <header class="top-header">
      <div class="header-left">
        <button class="mobile-toggle-btn" onclick="toggleSidebarMobile()" aria-label="Toggle Sidebar">
          <i class="fa-solid fa-bars"></i>
        </button>
        <div class="search-bar-wrap">
          <i class="fa-solid fa-magnifying-glass"></i>
          <input type="text" placeholder="Search finance reports, revenue, expenses..." onkeyup="showToast('Filtering financial reports...')">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Monthly Financial Summary scheduled for 1st of month')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-dot"></span>
        </button>

        <div class="user-profile" onclick="showToast('Signed in as Admin (Super Admin)')">
          <div class="user-avatar">AD</div>
          <div class="user-info">
            <div class="name">Admin</div>
            <div class="role">Super Admin</div>
          </div>
          <i class="fa-solid fa-chevron-down" style="font-size:11px; color:var(--text-muted); margin-left:4px;"></i>
        </div>
      </div>
    </header>

    <!-- PAGE CONTENT -->
    <div class="page-content">

      <!-- BREADCRUMBS -->
      <div class="breadcrumbs">
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i> Dashboard</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-finance.html">Finance</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Financial Reports</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="page-title-text">
            <h1>Financial Reports</h1>
            <p>Comprehensive financial reports and business insights for Edurup Learning.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" onchange="showToast('Updated report period: ' + this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="exportFinancialReportCSV('Comprehensive Financial Summary')">
            <i class="fa-solid fa-play"></i> Generate Report
          </button>

          <button class="btn-outline" onclick="exportFinancialReportCSV('Financial Reports Export')">
            <i class="fa-solid fa-download"></i> Export
          </button>
        </div>
      </div>

      <!-- 7 SUB-NAV TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="setTabActive(this, 'Overview')">
          <i class="fa-solid fa-chart-column"></i> Overview
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Revenue Reports')">
          <i class="fa-solid fa-coins"></i> Revenue Reports
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Collection Reports')">
          <i class="fa-regular fa-credit-card"></i> Collection Reports
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Expense Reports')">
          <i class="fa-solid fa-bag-shopping"></i> Expense Reports
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Profit & Loss')">
          <i class="fa-solid fa-arrow-trend-up"></i> Profit & Loss
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Receivables (Dues)')">
          <i class="fa-regular fa-clock"></i> Receivables (Dues)
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Refund Reports')">
          <i class="fa-solid fa-rotate-left"></i> Refund Reports
        </button>
      </div>

      <!-- 6 KPI CARDS ROW -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-indian-rupee-sign"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,36,00,000</div>
            <div class="kpi-lbl">Total Revenue</div>
            <span class="delta-pill dp-green">↑ +28%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-coins"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,08,00,000</div>
            <div class="kpi-lbl">Total Collections</div>
            <span class="delta-pill dp-green">↑ +25%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-solid fa-wallet"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹28,00,000</div>
            <div class="kpi-lbl">Outstanding Dues</div>
            <span class="delta-pill dp-red">↓ -12%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-solid fa-bag-shopping"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹88,50,000</div>
            <div class="kpi-lbl">Total Expenses</div>
            <span class="delta-pill dp-red">↓ +18%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-arrow-trend-up"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹47,50,000</div>
            <div class="kpi-lbl">Net Profit</div>
            <span class="delta-pill dp-green">↑ +32%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-pink"><i class="fa-solid fa-percent"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">35%</div>
            <div class="kpi-lbl">Profit Margin</div>
            <span class="delta-pill dp-green">↑ +3.5 pp</span>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 CHARTS -->
      <div class="analytics-grid-3">

        <!-- Revenue vs Expenses Trend -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-column"></i> Revenue vs Expenses Trend
            </div>
            <div class="chart-inline-legend">
              <span class="cil-item"><span class="cil-sq" style="background:#3B82F6;"></span> Revenue</span>
              <span class="cil-item"><span class="cil-sq" style="background:#F472B6;"></span> Expenses</span>
              <span class="cil-item"><span class="cil-sq" style="background:#16A34A;border-radius:50%;"></span> Net Profit</span>
            </div>
          </div>
          <div class="trend-chart-wrap">
            <canvas id="revVsExpChart"></canvas>
          </div>
        </div>

        <!-- Income Breakdown -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-pie"></i> Income Breakdown
            </div>
          </div>
          <div class="donut-layout">
            <div class="donut-container">
              <canvas id="incomeDonut"></canvas>
              <div class="donut-center-label">
                <div class="donut-center-val">₹1.36Cr</div>
                <div class="donut-center-sub">Total<br>Revenue</div>
              </div>
            </div>
            <div class="donut-legend" id="incomeLegend"></div>
          </div>
        </div>

        <!-- Expense Breakdown -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-pie"></i> Expense Breakdown
            </div>
          </div>
          <div class="donut-layout">
            <div class="donut-container">
              <canvas id="expenseDonut"></canvas>
              <div class="donut-center-label">
                <div class="donut-center-val">₹88.50L</div>
                <div class="donut-center-sub">Total<br>Expenses</div>
              </div>
            </div>
            <div class="donut-legend" id="expenseLegend"></div>
          </div>
        </div>

      </div>

      <!-- ROW 3: P&L SUMMARY + COURSE REVENUE + KEY INSIGHTS -->
      <div class="summary-grid-3">

        <!-- Profit & Loss Summary -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-regular fa-file-lines"></i> Profit & Loss Summary
            </div>
          </div>
          <table class="pnl-table">
            <thead>
              <tr>
                <th>Particulars</th>
                <th>Amount</th>
                <th>% of Revenue</th>
              </tr>
            </thead>
            <tbody id="pnlTableBody"></tbody>
          </table>
        </div>

        <!-- Course-wise Revenue -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-column"></i> Course-wise Revenue
            </div>
          </div>
          <table class="course-rev-table">
            <thead>
              <tr>
                <th>Course</th>
                <th></th>
                <th style="text-align:right;">Revenue</th>
                <th style="text-align:right;">% Share</th>
              </tr>
            </thead>
            <tbody id="courseRevBody"></tbody>
          </table>
        </div>

        <!-- Key Financial Insights -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-regular fa-lightbulb"></i> Key Financial Insights
            </div>
          </div>
          <div class="insights-list" id="insightsList"></div>
        </div>

      </div>

      <!-- ROW 4: AVAILABLE REPORTS + SCHEDULE REPORTS -->
      <div class="bottom-grid-2">

        <!-- Available Reports -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-regular fa-file-lines"></i> Available Reports
            </div>
          </div>
          <div class="reports-tiles-grid">
            <div class="report-tile" onclick="exportFinancialReportCSV('Revenue Report')">
              <div class="rt-icon" style="background:#DCFCE7;color:#16A34A;"><i class="fa-solid fa-coins"></i></div>
              <span>Revenue Report</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Collection Report')">
              <div class="rt-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-regular fa-credit-card"></i></div>
              <span>Collection Report</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Expense Report')">
              <div class="rt-icon" style="background:#FFE4E6;color:#E11D48;"><i class="fa-solid fa-bag-shopping"></i></div>
              <span>Expense Report</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Profit & Loss Statement')">
              <div class="rt-icon" style="background:#F3E8FF;color:#7C3AED;"><i class="fa-solid fa-arrow-trend-up"></i></div>
              <span>Profit & Loss</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Receivables & Dues')">
              <div class="rt-icon" style="background:#FEF3C7;color:#D97706;"><i class="fa-regular fa-clock"></i></div>
              <span>Receivables (Dues)</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Refund Report')">
              <div class="rt-icon" style="background:#DCFCE7;color:#16A34A;"><i class="fa-solid fa-rotate-left"></i></div>
              <span>Refund Report</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Course-wise Revenue Report')">
              <div class="rt-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-solid fa-graduation-cap"></i></div>
              <span>Course-wise Report</span>
            </div>
            <div class="report-tile" onclick="exportFinancialReportCSV('Monthly Financial Summary')">
              <div class="rt-icon" style="background:#EDE9FE;color:#6D28D9;"><i class="fa-regular fa-calendar-check"></i></div>
              <span>Monthly Summary</span>
            </div>
          </div>
        </div>

        <!-- Schedule Reports -->
        <div class="panel-card">
          <div class="card-header" style="margin-bottom:6px;">
            <div>
              <div class="card-title-left">
                <i class="fa-regular fa-calendar"></i> Schedule Reports
              </div>
              <p style="font-size:11px;color:var(--text-muted);margin-top:2px;">Automate and receive reports on email</p>
            </div>
            <button class="btn-create-schedule" onclick="openModal('modalCreateSchedule')">
              + Create Schedule
            </button>
          </div>
          <div id="schedulesListContainer"></div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= CREATE SCHEDULE MODAL ================= -->
  <div class="modal-overlay" id="modalCreateSchedule" onclick="handleBackdrop(event, 'modalCreateSchedule')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Create Automated Report Schedule</h3>
        <button class="btn-modal-close" onclick="closeModal('modalCreateSchedule')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Report Name *</label>
          <input type="text" class="form-input" id="schTitle" value="Weekly Collections & Expenses Summary">
        </div>
        <div class="form-group">
          <label>Frequency</label>
          <select class="form-input" id="schFreq">
            <option value="Every 1st of month">Every 1st of month</option>
            <option value="Every Monday at 9:00 AM" selected>Every Monday at 9:00 AM</option>
            <option value="Daily at 6:00 PM">Daily at 6:00 PM</option>
          </select>
        </div>
        <div class="form-group">
          <label>Email Recipients</label>
          <input type="text" class="form-input" id="schEmail" value="admin@edurup.in">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalCreateSchedule')">Cancel</button>
        <button class="btn-primary" onclick="submitSchedule()">Save Schedule</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let revExpChart = null;
    let incDonut = null;
    let expDonut = null;

    // Custom label plugin for grouped bar chart values
    const groupedBarLabels = {
      id: 'groupedBarLabels',
      afterDatasetsDraw(chart) {
        const { ctx } = chart;
        ctx.save();
        ctx.font = '700 9.5px "Plus Jakarta Sans", sans-serif';
        ctx.textAlign = 'center';
        [0, 1].forEach(dsIdx => {
          const meta = chart.getDatasetMeta(dsIdx);
          if (!meta || !meta.data) return;
          ctx.fillStyle = dsIdx === 0 ? '#1E3A8A' : '#9D174D';
          meta.data.forEach((bar, i) => {
            const val = chart.data.datasets[dsIdx].data[i];
            ctx.fillText(`₹${val}L`, bar.x, bar.y - 5);
          });
        });
        ctx.restore();
      }
    };

    function renderCharts(report) {
      const ctxMix = document.getElementById('revVsExpChart').getContext('2d');
      if (revExpChart) revExpChart.destroy();

      revExpChart = new Chart(ctxMix, {
        data: {
          labels: report.trend.labels,
          datasets: [
            {
              type: 'line',
              label: 'Net Profit',
              data: report.trend.profit,
              borderColor: '#16A34A',
              backgroundColor: 'rgba(22, 163, 74, 0.12)',
              fill: true,
              borderWidth: 2,
              pointBackgroundColor: '#FFFFFF',
              pointBorderColor: '#16A34A',
              pointBorderWidth: 2,
              pointRadius: 3.5,
              tension: 0.25,
              order: 1
            },
            {
              type: 'bar',
              label: 'Revenue',
              data: report.trend.revenue,
              backgroundColor: 'rgba(96, 165, 250, 0.85)',
              borderRadius: { topLeft: 4, topRight: 4 },
              barPercentage: 0.72,
              categoryPercentage: 0.72,
              order: 2
            },
            {
              type: 'bar',
              label: 'Expenses',
              data: report.trend.expenses,
              backgroundColor: 'rgba(244, 114, 182, 0.8)',
              borderRadius: { topLeft: 4, topRight: 4 },
              barPercentage: 0.72,
              categoryPercentage: 0.72,
              order: 3
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: { top: 20 } },
          plugins: { legend: { display: false } },
          scales: {
            x: {
              grid: { display: false },
              ticks: { color: '#64748B', font: { size: 10.5, weight: '600' } }
            },
            y: {
              min: 0,
              max: 30,
              ticks: {
                stepSize: 5,
                color: '#64748B',
                font: { size: 10.5, weight: '600' },
                callback: v => v === 0 ? '₹0' : `₹${v}L`
              },
              grid: { color: '#F1F5F9' }
            }
          }
        },
        plugins: [groupedBarLabels]
      });

      // Income Donut
      const ctxInc = document.getElementById('incomeDonut').getContext('2d');
      if (incDonut) incDonut.destroy();
      incDonut = new Chart(ctxInc, {
        type: 'doughnut',
        data: {
          labels: report.incomeBreakdown.map(i => i.name),
          datasets: [{
            data: report.incomeBreakdown.map(i => i.percentage),
            backgroundColor: report.incomeBreakdown.map(i => i.color),
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '66%', plugins: { legend: { display: false } } }
      });

      document.getElementById('incomeLegend').innerHTML = report.incomeBreakdown.map(i => `
        <div class="legend-row">
          <div class="legend-label"><span class="legend-dot" style="background:${i.color};"></span>${i.name}</div>
          <div class="legend-val">${i.amount} <span>(${i.percentage}%)</span></div>
        </div>
      `).join('');

      // Expense Donut
      const ctxExp = document.getElementById('expenseDonut').getContext('2d');
      if (expDonut) expDonut.destroy();
      expDonut = new Chart(ctxExp, {
        type: 'doughnut',
        data: {
          labels: report.expenseBreakdown.map(e => e.name),
          datasets: [{
            data: report.expenseBreakdown.map(e => e.percentage),
            backgroundColor: report.expenseBreakdown.map(e => e.color),
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '66%', plugins: { legend: { display: false } } }
      });

      document.getElementById('expenseLegend').innerHTML = report.expenseBreakdown.map(e => `
        <div class="legend-row">
          <div class="legend-label"><span class="legend-dot" style="background:${e.color};"></span>${e.name}</div>
          <div class="legend-val">${e.percentage}%</div>
        </div>
      `).join('');
    }

    function renderSections(report) {
      document.getElementById('pnlTableBody').innerHTML = (report.pnlSummary || []).map(r => `
        <tr class="${r.rowStyle || ''}">
          <td>${r.particulars}</td>
          <td>${r.amount}</td>
          <td>${r.pctOfRevenue}</td>
        </tr>
      `).join('');

      document.getElementById('courseRevBody').innerHTML = (report.courseRevenue || []).map(c => `
        <tr>
          <td>${c.course}</td>
          <td style="width:95px;"><div class="hbar-track"><div class="hbar-fill" style="width:${Math.min(100, c.share * 3)}%;"></div></div></td>
          <td style="text-align:right;">${c.revenue}</td>
          <td style="text-align:right;color:var(--text-muted);">${c.share}%</td>
        </tr>
      `).join('');

      document.getElementById('insightsList').innerHTML = (report.insights || []).map(txt => `
        <div class="insight-item">
          <i class="fa-solid fa-circle-check"></i>
          <span>${txt}</span>
        </div>
      `).join('');

      document.getElementById('schedulesListContainer').innerHTML = (report.schedules || []).map(s => `
        <div class="schedule-item-box">
          <div class="sch-left">
            <div class="sch-icon"><i class="fa-regular fa-envelope"></i></div>
            <div>
              <div class="sch-title">${s.title}</div>
              <div class="sch-sub">${s.frequency}</div>
            </div>
          </div>
          <div class="sch-right">
            <span class="badge-active">${s.status || 'Active'}</span>
            <button style="background:none;border:none;color:var(--text-muted);cursor:pointer;" onclick="showToast('Recipients: ${s.recipients}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
          </div>
        </div>
      `).join('');
    }

    function submitSchedule() {
      const title = document.getElementById('schTitle').value.trim();
      const frequency = document.getElementById('schFreq').value;
      const recipients = document.getElementById('schEmail').value.trim();

      fetch('/api/admin/finance/reports/schedule', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, frequency, recipients })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalCreateSchedule');
        if (res.success && res.report) {
          renderSections(res.report);
          showToast('Report schedule created!');
        }
      });
    }

    function exportFinancialReportCSV(reportTitle) {
      const rows = [
        ['Particulars', 'Amount', '% of Revenue'],
        ['Total Revenue', '₹1,36,00,000', '100.0%'],
        ['Total Collections', '₹1,08,00,000', '79.4%'],
        ['Total Expenses', '₹88,50,000', '65.1%'],
        ['Net Profit', '₹47,50,000', '35.0%']
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = `${reportTitle.toLowerCase().replace(/[^a-z0-9]+/g, '_')}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast(`Generated & downloaded "${reportTitle}" CSV!`);
    }

    function setTabActive(btn, label) {
      document.querySelectorAll('.subnav-tab').forEach(t => t.classList.remove('active'));
      btn.classList.add('active');
      showToast(`Viewing ${label}`);
    }

    function openModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.add('open');
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.remove('open');
    }

    function handleBackdrop(e, id) {
      if (e.target.id === id) closeModal(id);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/finance/reports')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.report) {
            renderCharts(res.report);
            renderSections(res.report);
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-financial-reports.html',
    'admin-finance-reports.html',
    'admin-finance-report.html',
    'financial-reports.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-financial-reports.html and aliases successfully!")
