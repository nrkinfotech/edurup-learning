import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Expenses | Finance | Edurup Learning</title>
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
      transition: all 0.2s ease;
      outline: none;
    }

    .search-bar-wrap input:focus {
      background: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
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

    /* Header Row */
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
      transition: all 0.2s;
    }

    .btn-primary:hover {
      background: var(--primary-hover);
      transform: translateY(-1px);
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
    }
    .kpi-delta-row {
      display: flex;
      align-items: center;
      gap: 4px;
      margin-top: 3px;
      font-size: 10px;
      color: var(--text-muted);
    }
    .delta-pill {
      padding: 1px 6px;
      border-radius: 5px;
      font-weight: 700;
      font-size: 10px;
    }
    .dp-green { background: #DCFCE7; color: #15803D; }
    .dp-red { background: #FEE2E2; color: #DC2626; }

    /* ---------------- ROW 2: 3 ANALYTICS CARDS ---------------- */
    .analytics-grid-3 {
      display: grid;
      grid-template-columns: 1.05fr 1.25fr 0.95fr;
      gap: 14px;
    }

    @media (max-width: 1200px) {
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
      margin-bottom: 12px;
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

    .trend-chart-wrap {
      position: relative;
      height: 185px;
      width: 100%;
    }

    /* Donut Layout */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 16px;
      flex: 1;
    }

    @media (max-width: 520px) {
      .donut-layout { flex-direction: column; }
    }

    .donut-container {
      position: relative;
      width: 148px;
      height: 148px;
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

    .donut-center-val { font-size: 16px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .donut-center-sub { font-size: 10px; font-weight: 600; color: var(--text-muted); margin-top: 2px; line-height: 1.2; }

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
      font-size: 11.5px;
      gap: 6px;
    }

    .legend-label {
      display: flex;
      align-items: center;
      gap: 7px;
      font-weight: 600;
      color: var(--text-main);
    }

    .legend-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .legend-val {
      font-weight: 700;
      color: var(--text-main);
      white-space: nowrap;
    }

    .legend-val span { color: var(--text-muted); font-weight: 600; font-size: 11px; }

    /* Horizontal Top Categories */
    .top-bars-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex: 1;
      justify-content: center;
    }

    .hbar-row {
      display: grid;
      grid-template-columns: 108px 1fr 40px;
      align-items: center;
      gap: 10px;
      font-size: 11.5px;
    }

    .hbar-name {
      font-weight: 600;
      color: var(--text-main);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .hbar-track {
      height: 8px;
      background: #F1F5F9;
      border-radius: 99px;
      overflow: hidden;
    }

    .hbar-fill {
      height: 100%;
      background: linear-gradient(90deg, #2563EB, #3B82F6);
      border-radius: 99px;
    }

    .hbar-pct {
      font-weight: 700;
      color: var(--text-main);
      text-align: right;
    }

    /* ---------------- ROW 3: TABLE + ADD EXPENSE FORM ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.9fr 1fr;
      gap: 14px;
      align-items: start;
    }

    @media (max-width: 1200px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    /* Filter Bar */
    .filter-bar {
      display: grid;
      grid-template-columns: repeat(4, minmax(100px, 1fr)) 1.5fr;
      gap: 10px;
      margin-bottom: 12px;
      align-items: end;
    }

    @media (max-width: 900px) {
      .filter-bar { grid-template-columns: repeat(2, 1fr); }
    }

    .filter-col {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .filter-col label { font-size: 11px; font-weight: 600; color: var(--text-muted); }

    .filter-select {
      width: 100%;
      padding: 7px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FFFFFF;
      color: var(--text-main);
      font-weight: 500;
      outline: none;
    }

    .filter-search-wrap { position: relative; }
    .filter-search-wrap i {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 12px;
      color: var(--text-sub);
    }

    .filter-search-wrap input {
      width: 100%;
      padding: 7px 10px 7px 30px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #F8FAFC;
      outline: none;
    }

    /* Table */
    .table-wrap { overflow-x: auto; border-top: 1px solid var(--border-light); }

    .exp-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .exp-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .exp-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .exp-table tbody tr:hover { background: #F8FAFC; }

    .cat-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 600;
    }

    .status-paid {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      background: #DCFCE7;
      color: #15803D;
    }

    .action-icons { display: inline-flex; align-items: center; gap: 8px; }
    .action-icon-btn { background: none; border: none; color: var(--primary); cursor: pointer; font-size: 13px; }
    .action-more-btn { background: none; border: none; color: var(--text-muted); cursor: pointer; font-size: 13px; }

    /* Pagination */
    .pagination-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
      flex-wrap: wrap;
      gap: 10px;
    }

    .page-btns { display: flex; align-items: center; gap: 5px; }
    .page-btn {
      min-width: 28px;
      height: 28px;
      padding: 0 7px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .page-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }

    /* ---------------- RIGHT PANEL: ADD NEW EXPENSE ---------------- */
    .add-exp-form {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .form-row-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }

    .form-field {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .form-field label {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .form-field label span.req { color: #EF4444; }

    .form-control {
      width: 100%;
      padding: 9px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
    }

    .form-control:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    .form-actions-row {
      display: grid;
      grid-template-columns: 1.5fr 1fr;
      gap: 10px;
      margin-top: 4px;
    }

    .btn-save-expense {
      padding: 10px 14px;
      border-radius: 9px;
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    .btn-save-expense:hover { background: var(--primary-hover); }

    .btn-cancel-expense {
      padding: 10px 14px;
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      border: 1px solid var(--border);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }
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
          <input type="text" id="topSearchInput" placeholder="Search expenses, vendors, categories..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Monthly expenses down 12% vs last month')" title="Notifications">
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
        <span class="current">Expenses</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-wallet"></i>
          </div>
          <div class="page-title-text">
            <h1>Expenses</h1>
            <p>Track and manage all your business expenses, payments and operating costs.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" onchange="showToast('Viewing expenses for ' + this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="focusAddExpense()">
            <i class="fa-solid fa-plus"></i> Add Expense
          </button>

          <button class="btn-outline" onclick="exportExpensesCSV()">
            <i class="fa-solid fa-download"></i> Export Report
          </button>
        </div>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-coins"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiTotalExp">₹88,50,000</div>
            <div class="kpi-lbl">Total Expenses</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-calendar-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹14,75,000</div>
            <div class="kpi-lbl">This Month</div>
            <div class="kpi-delta-row">
              <span class="delta-pill dp-green">↓ -12%</span>
              <span>vs last month</span>
            </div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-solid fa-arrow-trend-up"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹17,80,000</div>
            <div class="kpi-lbl">Last Month</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-solid fa-bag-shopping"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,06,20,000</div>
            <div class="kpi-lbl">YTD Expenses</div>
            <div class="kpi-delta-row">
              <span class="delta-pill dp-red">↓ +18%</span>
              <span>vs last year</span>
            </div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-regular fa-file-lines"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">12</div>
            <div class="kpi-lbl">Active Categories</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-users"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">36</div>
            <div class="kpi-lbl">Vendors / Payees</div>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 ANALYTICS CARDS -->
      <div class="analytics-grid-3">

        <!-- Card 1: Monthly Expense Trend Bar Chart -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-column"></i> Monthly Expense Trend
            </div>
          </div>
          <div class="trend-chart-wrap">
            <canvas id="monthlyExpenseChart"></canvas>
          </div>
        </div>

        <!-- Card 2: Expense by Category Donut -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-pie"></i> Expense by Category
            </div>
          </div>
          <div class="donut-layout">
            <div class="donut-container">
              <canvas id="expenseCategoryDonut"></canvas>
              <div class="donut-center-label">
                <div class="donut-center-val">₹88.50L</div>
                <div class="donut-center-sub">Total<br>Expenses</div>
              </div>
            </div>

            <div class="donut-legend" id="donutLegendList">
              <!-- Populated by JS -->
            </div>
          </div>
        </div>

        <!-- Card 3: Top Expense Categories -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-simple"></i> Top Expense Categories
            </div>
          </div>
          <div class="top-bars-list" id="topCategoriesList">
            <!-- Populated by JS -->
          </div>
        </div>

      </div>

      <!-- ROW 3: EXPENSE TABLE + ADD NEW EXPENSE FORM -->
      <div class="workspace-grid">

        <!-- Left Card: Table -->
        <div class="panel-card">
          <div class="filter-bar">
            <div class="filter-col">
              <label>Category</label>
              <select class="filter-select" id="filterCategory" onchange="applyFilters()">
                <option value="All Categories">All Categories</option>
                <option value="Salaries & Staff">Salaries & Staff</option>
                <option value="Marketing & Ads">Marketing & Ads</option>
                <option value="Office Rent">Office Rent</option>
                <option value="Software & Tools">Software & Tools</option>
                <option value="Operations">Operations</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Vendor / Payee</label>
              <select class="filter-select" id="filterVendor" onchange="applyFilters()">
                <option value="All Vendors">All Vendors</option>
                <option value="NRK Infotech">NRK Infotech</option>
                <option value="Meta Platforms">Meta Platforms</option>
                <option value="Landlord">Landlord</option>
                <option value="Zoom">Zoom</option>
                <option value="Airtel">Airtel</option>
                <option value="Google Ads">Google Ads</option>
                <option value="Amazon">Amazon</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Payment Mode</label>
              <select class="filter-select" id="filterMode" onchange="applyFilters()">
                <option value="All Modes">All Modes</option>
                <option value="Bank Transfer">Bank Transfer</option>
                <option value="Card">Card</option>
                <option value="UPI">UPI</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Date Range</label>
              <select class="filter-select" onchange="applyFilters()">
                <option value="Select Period">📅 Select Period</option>
                <option value="Nov 2026">Nov 2026</option>
              </select>
            </div>

            <div class="filter-col">
              <label style="opacity:0;">Search</label>
              <div class="filter-search-wrap">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="tableSearchInput" placeholder="Search by description, invoice no..." onkeyup="applyFilters()">
              </div>
            </div>
          </div>

          <div class="table-wrap">
            <table class="exp-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                  <th>#</th>
                  <th>Date</th>
                  <th>Category</th>
                  <th>Description</th>
                  <th>Vendor / Payee</th>
                  <th>Amount</th>
                  <th>Payment Mode</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="expensesTableBody">
                <!-- Populated by JS / API -->
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div id="paginationSummary">Showing 1 to 8 of 342 expenses</div>
            <div class="page-btns">
              <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
              <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
              <button class="page-btn" onclick="showToast('Page 4 selected')">4</button>
              <button class="page-btn" onclick="showToast('Page 5 selected')">5</button>
              <span style="padding:0 4px;">...</span>
              <button class="page-btn" onclick="showToast('Page 43 selected')">43</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- Right Card: Add New Expense -->
        <div class="panel-card" id="addExpenseCard">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-file-circle-plus"></i> Add New Expense
            </div>
          </div>

          <form class="add-exp-form" onsubmit="event.preventDefault(); saveNewExpense();">
            <div class="form-row-2">
              <div class="form-field">
                <label>Category <span class="req">*</span></label>
                <select class="form-control" id="newExpCategory" required>
                  <option value="">Select Category</option>
                  <option value="Salaries & Staff">Salaries & Staff</option>
                  <option value="Marketing & Ads">Marketing & Ads</option>
                  <option value="Office Rent">Office Rent</option>
                  <option value="Software & Tools">Software & Tools</option>
                  <option value="Operations">Operations</option>
                  <option value="Others">Others</option>
                </select>
              </div>
              <div class="form-field">
                <label>Amount <span class="req">*</span></label>
                <input type="number" class="form-control" id="newExpAmount" placeholder="₹ Enter amount" required>
              </div>
            </div>

            <div class="form-field">
              <label>Description <span class="req">*</span></label>
              <input type="text" class="form-control" id="newExpDesc" placeholder="Enter expense description" required>
            </div>

            <div class="form-field">
              <label>Vendor / Payee</label>
              <input type="text" class="form-control" id="newExpVendor" placeholder="Enter vendor name">
            </div>

            <div class="form-row-2">
              <div class="form-field">
                <label>Expense Date <span class="req">*</span></label>
                <input type="date" class="form-control" id="newExpDate" value="2026-11-27" required>
              </div>
              <div class="form-field">
                <label>Payment Mode</label>
                <select class="form-control" id="newExpMode">
                  <option value="Bank Transfer">Select Mode</option>
                  <option value="Bank Transfer">Bank Transfer</option>
                  <option value="Card">Card</option>
                  <option value="UPI">UPI</option>
                </select>
              </div>
            </div>

            <div class="form-actions-row">
              <button type="submit" class="btn-save-expense">
                <i class="fa-regular fa-floppy-disk"></i> Save Expense
              </button>
              <button type="button" class="btn-cancel-expense" onclick="resetExpenseForm()">Cancel</button>
            </div>
          </form>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allExpenses = [];
    let barChart = null;
    let catDonut = null;

    function formatINR(num) {
      return '₹' + Number(num || 0).toLocaleString('en-IN');
    }

    // Plugin to draw "₹12.4L" etc above bars
    const barValueLabelsPlugin = {
      id: 'barValueLabels',
      afterDatasetsDraw(chart) {
        const { ctx } = chart;
        const meta = chart.getDatasetMeta(0);
        if (!meta || !meta.data) return;
        ctx.save();
        ctx.font = '700 10.5px "Plus Jakarta Sans", sans-serif';
        ctx.fillStyle = '#334155';
        ctx.textAlign = 'center';
        meta.data.forEach((bar, i) => {
          const val = chart.data.datasets[0].data[i];
          ctx.fillText(`₹${val}L`, bar.x, bar.y - 6);
        });
        ctx.restore();
      }
    };

    function initCharts(monthlyTrend, categoryBreakdown) {
      const ctxBar = document.getElementById('monthlyExpenseChart').getContext('2d');
      if (barChart) barChart.destroy();
      barChart = new Chart(ctxBar, {
        type: 'bar',
        data: {
          labels: monthlyTrend.labels || ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{
            data: monthlyTrend.values || [12.4, 13.8, 15.2, 16.9, 17.8, 14.8],
            backgroundColor: [
              'rgba(96, 165, 250, 0.72)',
              'rgba(96, 165, 250, 0.75)',
              'rgba(96, 165, 250, 0.8)',
              'rgba(96, 165, 250, 0.85)',
              'rgba(59, 130, 246, 0.88)',
              '#2563EB'
            ],
            borderRadius: { topLeft: 6, topRight: 6 },
            borderSkipped: false,
            barPercentage: 0.62
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: { top: 20 } },
          plugins: {
            legend: { display: false }
          },
          scales: {
            x: {
              grid: { display: false },
              ticks: { color: '#64748B', font: { size: 11, weight: '600' } }
            },
            y: {
              min: 0,
              max: 25,
              ticks: {
                stepSize: 5,
                color: '#64748B',
                font: { size: 11, weight: '600' },
                callback: v => v === 0 ? '₹0' : `₹${v}L`
              },
              grid: { color: '#F1F5F9' }
            }
          }
        },
        plugins: [barValueLabelsPlugin]
      });

      const ctxDonut = document.getElementById('expenseCategoryDonut').getContext('2d');
      if (catDonut) catDonut.destroy();
      catDonut = new Chart(ctxDonut, {
        type: 'doughnut',
        data: {
          labels: categoryBreakdown.map(c => c.name),
          datasets: [{
            data: categoryBreakdown.map(c => c.percentage),
            backgroundColor: categoryBreakdown.map(c => c.color),
            borderWidth: 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '66%',
          plugins: { legend: { display: false } }
        }
      });

      document.getElementById('donutLegendList').innerHTML = categoryBreakdown.map(c => `
        <div class="legend-row">
          <div class="legend-label"><span class="legend-dot" style="background:${c.color};"></span>${c.name}</div>
          <div class="legend-val">${c.amount} <span>(${c.percentage}%)</span></div>
        </div>
      `).join('');

      const orderedBars = [
        categoryBreakdown[0],
        categoryBreakdown[1],
        categoryBreakdown[4],
        categoryBreakdown[5],
        categoryBreakdown[2],
        categoryBreakdown[3]
      ].filter(Boolean);

      document.getElementById('topCategoriesList').innerHTML = orderedBars.map(c => `
        <div class="hbar-row">
          <div class="hbar-name">${c.name}</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:${Math.min(100, c.percentage * 2.4)}%;"></div></div>
          <div class="hbar-pct">${c.percentage}%</div>
        </div>
      `).join('');
    }

    function renderExpensesTable(rows) {
      const tbody = document.getElementById('expensesTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="10" style="text-align:center;padding:24px;color:var(--text-muted);">No matching expense records found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(exp => `
        <tr>
          <td><input type="checkbox" class="row-chk"></td>
          <td>${exp.order}</td>
          <td>${exp.date}</td>
          <td><span class="cat-pill" style="background:${exp.categoryBg};color:${exp.categoryColor};">${exp.category}</span></td>
          <td><strong>${exp.description}</strong></td>
          <td>${exp.vendor}</td>
          <td><strong>${formatINR(exp.amount)}</strong></td>
          <td>${exp.paymentMode}</td>
          <td><span class="status-paid">${exp.status || 'Paid'}</span></td>
          <td>
            <div class="action-icons">
              <button class="action-icon-btn" title="View Receipt" onclick="showToast('${exp.description} — ${formatINR(exp.amount)} (${exp.vendor})')"><i class="fa-regular fa-eye"></i></button>
              <button class="action-more-btn" title="Options" onclick="showToast('Voucher verified for ${exp.vendor}')"><i class="fa-solid fa-ellipsis"></i></button>
            </div>
          </td>
        </tr>
      `).join('');
    }

    function applyFilters() {
      const cat = document.getElementById('filterCategory').value;
      const vend = document.getElementById('filterVendor').value;
      const mode = document.getElementById('filterMode').value;
      const q = (document.getElementById('tableSearchInput').value || document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      const filtered = allExpenses.filter(exp => {
        if (cat !== 'All Categories' && exp.category !== cat) return false;
        if (vend !== 'All Vendors' && exp.vendor !== vend) return false;
        if (mode !== 'All Modes' && !exp.paymentMode.toLowerCase().includes(mode.toLowerCase())) return false;
        if (q) {
          const hay = `${exp.description} ${exp.vendor} ${exp.category} ${exp.paymentMode}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      renderExpensesTable(filtered);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${filtered.length} of 342 expenses`;
    }

    function saveNewExpense() {
      const category = document.getElementById('newExpCategory').value;
      const amount = Number(document.getElementById('newExpAmount').value);
      const description = document.getElementById('newExpDesc').value.trim();
      const vendor = document.getElementById('newExpVendor').value.trim() || 'Direct Payee';
      const expenseDate = document.getElementById('newExpDate').value;
      const paymentMode = document.getElementById('newExpMode').value || 'Bank Transfer';

      if (!category || !amount || !description) {
        showToast('Please fill Category, Amount, and Description');
        return;
      }

      fetch('/api/admin/finance/expenses/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ category, amount, description, vendor, expenseDate, paymentMode })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.expenses) {
          allExpenses = res.expenses;
          applyFilters();
          resetExpenseForm();
          showToast(`Saved ${formatINR(amount)} expense for ${description}`);
        }
      });
    }

    function resetExpenseForm() {
      document.getElementById('newExpCategory').value = '';
      document.getElementById('newExpAmount').value = '';
      document.getElementById('newExpDesc').value = '';
      document.getElementById('newExpVendor').value = '';
    }

    function focusAddExpense() {
      const card = document.getElementById('addExpenseCard');
      if (card) {
        card.scrollIntoView({ behavior: 'smooth', block: 'center' });
        document.getElementById('newExpCategory').focus();
      }
    }

    function exportExpensesCSV() {
      const rows = [
        ['Order', 'Date', 'Category', 'Description', 'Vendor', 'Amount', 'Payment Mode', 'Status'],
        ...allExpenses.map(e => [e.order, e.date, e.category, e.description, e.vendor, e.amount, e.paymentMode, e.status])
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = 'finance_expenses_report.csv';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('Expenses CSV report exported!');
    }

    function toggleAllRows(checked) {
      document.querySelectorAll('.row-chk').forEach(c => c.checked = checked);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/finance/expenses')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allExpenses = res.expenses || [];
            applyFilters();
            initCharts(res.monthlyTrend, res.categoryBreakdown);
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-expenses.html',
    'admin-finance-expenses.html',
    'admin-expense.html',
    'expenses.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-expenses.html and aliases successfully!")
