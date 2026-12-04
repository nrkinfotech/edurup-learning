import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Logs & Reports | Communications | Edurup Learning</title>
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

    .header-left { display: flex; align-items: center; gap: 16px; }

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

    .search-bar-wrap { position: relative; width: 440px; max-width: 100%; }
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

    .header-right { display: flex; align-items: center; gap: 18px; }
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
      font-size: 18px;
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

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-rose { background: #FFE4E6; color: #E11D48; }

    .kpi-body { min-width: 0; }
    .kpi-val {
      font-size: 17px;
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
    .kpi-pill {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 7px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }
    .kp-green { background: #DCFCE7; color: #15803D; }
    .kp-blue { background: #DBEAFE; color: #1D4ED8; }
    .kp-purple { background: #F3E8FF; color: #7C3AED; }
    .kp-red { background: #FEE2E2; color: #DC2626; }

    /* ---------------- SUB-NAV 6 TABS ---------------- */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 10px;
    }

    @media (max-width: 1100px) {
      .subnav-tabs { grid-template-columns: repeat(3, 1fr); }
    }

    @media (max-width: 600px) {
      .subnav-tabs { grid-template-columns: repeat(2, 1fr); }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      transition: all 0.2s ease;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.9fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1240px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .card-header-flex {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 14px;
    }

    .card-head-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .card-head-title i { color: var(--primary); }
    .card-head-sub {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .btn-export-sm {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    /* Filter Bar */
    .filter-bar {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr 1.35fr;
      gap: 10px;
      margin-bottom: 12px;
      align-items: end;
    }

    @media (max-width: 900px) {
      .filter-bar { grid-template-columns: repeat(2, 1fr); }
    }

    .filter-col { display: flex; flex-direction: column; gap: 4px; }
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

    /* Logs Table */
    .table-wrap { overflow-x: auto; border-top: 1px solid var(--border-light); }

    .logs-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .logs-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .logs-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      vertical-align: middle;
    }

    .logs-table tbody tr:hover { background: #F8FAFC; }

    .dt-date { font-weight: 600; font-size: 11.5px; white-space: nowrap; }
    .dt-time { font-size: 10.5px; color: var(--text-muted); }

    .channel-cell {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      white-space: nowrap;
    }

    .rec-name { font-weight: 700; color: var(--text-main); line-height: 1.2; }
    .rec-contact { font-size: 10.5px; color: var(--text-muted); }

    .type-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 600;
      white-space: nowrap;
    }

    .preview-cell {
      max-width: 240px;
      font-size: 11.5px;
      color: var(--text-main);
      line-height: 1.35;
    }

    .status-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .st-delivered { background: #DCFCE7; color: #15803D; }
    .st-opened { background: #DBEAFE; color: #1D4ED8; }
    .st-clicked { background: #EDE9FE; color: #6D28D9; }
    .st-failed { background: #FEE2E2; color: #DC2626; }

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

    /* ---------------- RIGHT COLUMN ---------------- */
    .right-column {
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .reports-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .report-row-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 9px 11px;
      border: 1px solid var(--border-light);
      border-radius: 10px;
      background: #FAFBFD;
    }

    .rr-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .rr-icon {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }

    .rr-title { font-size: 12.5px; font-weight: 700; color: var(--text-main); }
    .rr-sub { font-size: 10.5px; color: var(--text-muted); margin-top: 1px; }

    .btn-generate-sm {
      padding: 5px 11px;
      border-radius: 7px;
      border: 1px solid #93C5FD;
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      flex-shrink: 0;
    }

    .btn-generate-sm:hover {
      background: var(--primary);
      color: #FFFFFF;
    }

    /* Channel Performance Donut Card */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    @media (max-width: 480px) {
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
    .donut-center-sub { font-size: 10px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    .donut-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .legend-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      gap: 8px;
    }

    .legend-label {
      display: flex;
      align-items: center;
      gap: 7px;
      font-weight: 600;
      color: var(--text-main);
    }

    .legend-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
    .legend-right { display: flex; align-items: center; gap: 10px; font-size: 11.5px; }
    .legend-pct { font-weight: 700; color: var(--text-main); }
    .legend-cnt { color: var(--text-muted); font-weight: 600; min-width: 46px; text-align: right; }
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
          <input type="text" id="topSearchInput" placeholder="Search logs, reports, messages, campaign or template..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('95.6% overall communication delivery rate')" title="Notifications">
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
        <a href="admin-communication-logs.html">Communications</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Logs & Reports</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="page-title-text">
            <h1>Logs & Reports</h1>
            <p>Track every communication, view delivery logs and generate detailed reports.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" onchange="showToast('Date window: ' + this.value)">
              <option value="Nov 1, 2026 – Nov 30, 2026" selected>Nov 1, 2026 – Nov 30, 2026</option>
              <option value="Last 7 Days">Last 7 Days</option>
              <option value="Last 90 Days">Last 90 Days</option>
            </select>
          </div>

          <button class="btn-primary" onclick="downloadLogsCSV('Full Communication Report')">
            <i class="fa-solid fa-download"></i> Download Report
          </button>
        </div>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-paper-plane"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,48,320</div>
            <div class="kpi-lbl">Total Messages</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,41,870</div>
            <div class="kpi-lbl">Delivered</div>
            <span class="kpi-pill kp-green">(95.6%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-envelope-open"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">56,780</div>
            <div class="kpi-lbl">Opened</div>
            <span class="kpi-pill kp-blue">(40.1%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-arrow-pointer"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">12,340</div>
            <div class="kpi-lbl">Clicked</div>
            <span class="kpi-pill kp-purple">(8.7%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-solid fa-circle-exclamation"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">5,360</div>
            <div class="kpi-lbl">Failed</div>
            <span class="kpi-pill kp-red">(3.6%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-clock"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">2m 18s</div>
            <div class="kpi-lbl">Avg. Delivery Time</div>
          </div>
        </div>
      </div>

      <!-- 6 SUB-NAV TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="filterByTab(this, 'All Types')">
          <i class="fa-solid fa-list"></i> Message Logs
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'Automation')">
          <i class="fa-solid fa-bolt"></i> Automation Logs
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'Campaign')">
          <i class="fa-solid fa-bullhorn"></i> Campaign Logs
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'Broadcast')">
          <i class="fa-solid fa-layer-group"></i> Broadcast Logs
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'Delivery')">
          <i class="fa-solid fa-truck"></i> Delivery Reports
        </button>
        <button class="subnav-tab" onclick="downloadLogsCSV('Communication Analytics Summary')">
          <i class="fa-solid fa-chart-simple"></i> Reports
        </button>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT CARD: MESSAGE LOGS TABLE -->
        <div class="panel-card">
          <div class="card-header-flex">
            <div>
              <div class="card-head-title">
                <i class="fa-solid fa-list"></i> Message Logs
              </div>
              <div class="card-head-sub">Detailed record of all messages sent across channels.</div>
            </div>
            <button class="btn-export-sm" onclick="downloadLogsCSV('Message Logs Export')">
              <i class="fa-solid fa-download"></i> Export
            </button>
          </div>

          <div class="filter-bar">
            <div class="filter-col">
              <label>Channel</label>
              <select class="filter-select" id="filterChannel" onchange="applyFilters()">
                <option value="All Channels">All Channels</option>
                <option value="WhatsApp">WhatsApp</option>
                <option value="Email">Email</option>
                <option value="SMS">SMS</option>
                <option value="In-App">In-App</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Message Type</label>
              <select class="filter-select" id="filterType" onchange="applyFilters()">
                <option value="All Types">All Types</option>
                <option value="Automation">Automation</option>
                <option value="Campaign">Campaign</option>
                <option value="Payment">Payment</option>
                <option value="Broadcast">Broadcast</option>
                <option value="Learning">Learning</option>
                <option value="Class">Class</option>
                <option value="Internship">Internship</option>
                <option value="Certificate">Certificate</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Status</label>
              <select class="filter-select" id="filterStatus" onchange="applyFilters()">
                <option value="All Status">All Status</option>
                <option value="Delivered">Delivered</option>
                <option value="Opened">Opened</option>
                <option value="Clicked">Clicked</option>
                <option value="Failed">Failed</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Date Range</label>
              <select class="filter-select" onchange="applyFilters()">
                <option value="Nov 1, 2026 – Nov 30, 2026">📅 Nov 1, 2026 – Nov 30, 2026</option>
              </select>
            </div>
          </div>

          <div class="table-wrap">
            <table class="logs-table">
              <thead>
                <tr>
                  <th>#</th>
                  <th>Date & Time</th>
                  <th>Channel</th>
                  <th>Recipient</th>
                  <th>Message Type</th>
                  <th>Message (Preview)</th>
                  <th>Status</th>
                  <th></th>
                </tr>
              </thead>
              <tbody id="logsTableBody">
                <!-- Populated by JS / API -->
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div id="paginationSummary">Showing 1 to 8 of 1,420 logs</div>
            <div class="page-btns">
              <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
              <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
              <button class="page-btn" onclick="showToast('Page 4 selected')">4</button>
              <button class="page-btn" onclick="showToast('Page 5 selected')">5</button>
              <span style="padding:0 4px;">...</span>
              <button class="page-btn" onclick="showToast('Page 178 selected')">178</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- RIGHT COLUMN: COMMUNICATION REPORTS + CHANNEL PERFORMANCE -->
        <div class="right-column">

          <!-- Card 1: Communication Reports -->
          <div class="panel-card">
            <div class="card-header-flex" style="margin-bottom:12px;">
              <div>
                <div class="card-head-title">
                  <i class="fa-solid fa-chart-column"></i> Communication Reports
                </div>
                <div class="card-head-sub">Generate and download detailed communication reports.</div>
              </div>
            </div>

            <div class="reports-list">
              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-regular fa-paper-plane"></i></div>
                  <div>
                    <div class="rr-title">Message Delivery Report</div>
                    <div class="rr-sub">Delivery, open, click and failure metrics</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Message Delivery Report')">Generate</button>
              </div>

              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#F3E8FF;color:#7C3AED;"><i class="fa-solid fa-bullhorn"></i></div>
                  <div>
                    <div class="rr-title">Campaign Performance Report</div>
                    <div class="rr-sub">Results of all campaigns with engagement metrics</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Campaign Performance Report')">Generate</button>
              </div>

              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-solid fa-layer-group"></i></div>
                  <div>
                    <div class="rr-title">Broadcast Report</div>
                    <div class="rr-sub">Broadcast wise delivery and response details</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Broadcast Report')">Generate</button>
              </div>

              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#FEF3C7;color:#D97706;"><i class="fa-solid fa-bolt"></i></div>
                  <div>
                    <div class="rr-title">Automation Report</div>
                    <div class="rr-sub">Workflow execution and message performance</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Automation Report')">Generate</button>
              </div>

              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#F3E8FF;color:#7C3AED;"><i class="fa-solid fa-chart-simple"></i></div>
                  <div>
                    <div class="rr-title">Channel-wise Report</div>
                    <div class="rr-sub">WhatsApp, Email, SMS and In-App comparison</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Channel-wise Comparison Report')">Generate</button>
              </div>

              <div class="report-row-card">
                <div class="rr-left">
                  <div class="rr-icon" style="background:#DCFCE7;color:#16A34A;"><i class="fa-regular fa-user"></i></div>
                  <div>
                    <div class="rr-title">Recipient Activity Report</div>
                    <div class="rr-sub">Communication history for a student or lead</div>
                  </div>
                </div>
                <button class="btn-generate-sm" onclick="downloadLogsCSV('Recipient Activity Report')">Generate</button>
              </div>
            </div>
          </div>

          <!-- Card 2: Channel Performance (This Period) -->
          <div class="panel-card">
            <div class="card-header-flex" style="margin-bottom:12px;">
              <div class="card-head-title">
                <i class="fa-regular fa-clock"></i> Channel Performance <span style="font-weight:500;font-size:12px;color:var(--text-muted);">(This Period)</span>
              </div>
            </div>

            <div class="donut-layout">
              <div class="donut-container">
                <canvas id="channelPerfDonut"></canvas>
                <div class="donut-center-label">
                  <div class="donut-center-val">1,48,320</div>
                  <div class="donut-center-sub">Messages</div>
                </div>
              </div>

              <div class="donut-legend" id="channelLegendList">
                <!-- Populated by JS -->
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allLogs = [];
    let channelDonut = null;

    function getChannelBadgeHtml(ch) {
      if (ch === 'WhatsApp') {
        return '<span class="channel-cell"><i class="fa-brands fa-whatsapp" style="color:#16A34A;font-size:14px;"></i> WhatsApp</span>';
      }
      if (ch === 'Email') {
        return '<span class="channel-cell"><i class="fa-regular fa-envelope" style="color:#2563EB;font-size:13px;"></i> Email</span>';
      }
      if (ch === 'SMS') {
        return '<span class="channel-cell"><i class="fa-regular fa-comment-dots" style="color:#2563EB;font-size:13px;"></i> SMS</span>';
      }
      return '<span class="channel-cell"><i class="fa-regular fa-bell" style="color:#475569;font-size:13px;"></i> In-App</span>';
    }

    function getStatusClass(st) {
      if (st === 'Delivered') return 'st-delivered';
      if (st === 'Opened') return 'st-opened';
      if (st === 'Clicked') return 'st-clicked';
      return 'st-failed';
    }

    function renderLogsTable(rows) {
      const tbody = document.getElementById('logsTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching communication logs found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(log => `
        <tr>
          <td>${log.order}</td>
          <td>
            <div class="dt-date">${log.dateStr}</div>
            <div class="dt-time">${log.timeStr}</div>
          </td>
          <td>${getChannelBadgeHtml(log.channel)}</td>
          <td>
            ${log.recipientName ? `<div class="rec-name">${log.recipientName}</div>` : ''}
            <div class="rec-contact">${log.recipientContact}</div>
          </td>
          <td><span class="type-pill" style="background:${log.typeBg};color:${log.typeColor};">${log.messageType}</span></td>
          <td class="preview-cell">${log.preview}</td>
          <td><span class="status-pill ${getStatusClass(log.status)}">${log.status}</span></td>
          <td>
            <button style="background:none;border:none;color:var(--text-muted);cursor:pointer;" title="Inspect Log" onclick="showToast('${log.channel} to ${log.recipientName || log.recipientContact}: ${log.status}')">
              <i class="fa-solid fa-ellipsis"></i>
            </button>
          </td>
        </tr>
      `).join('');
    }

    function renderChannelDonut(channels) {
      const ctx = document.getElementById('channelPerfDonut').getContext('2d');
      if (channelDonut) channelDonut.destroy();
      channelDonut = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: channels.map(c => c.name),
          datasets: [{
            data: channels.map(c => c.percentage),
            backgroundColor: channels.map(c => c.color),
            borderWidth: 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '68%',
          plugins: { legend: { display: false } }
        }
      });

      document.getElementById('channelLegendList').innerHTML = channels.map(c => `
        <div class="legend-row">
          <div class="legend-label">
            <span class="legend-dot" style="background:${c.color};"></span>
            <span>${c.name}</span>
          </div>
          <div class="legend-right">
            <span class="legend-pct">${c.percentage}%</span>
            <span class="legend-cnt">${c.count}</span>
          </div>
        </div>
      `).join('');
    }

    function applyFilters() {
      const ch = document.getElementById('filterChannel').value;
      const typ = document.getElementById('filterType').value;
      const st = document.getElementById('filterStatus').value;
      const q = (document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      const filtered = allLogs.filter(log => {
        if (ch !== 'All Channels' && log.channel !== ch) return false;
        if (typ !== 'All Types' && log.messageType !== typ) return false;
        if (st !== 'All Status' && log.status !== st) return false;
        if (q) {
          const hay = `${log.channel} ${log.recipientName} ${log.recipientContact} ${log.messageType} ${log.preview}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      renderLogsTable(filtered);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${filtered.length} of 1,420 logs`;
    }

    function filterByTab(btn, typeFilter) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const typeSel = document.getElementById('filterType');
      const statusSel = document.getElementById('filterStatus');

      if (typeFilter === 'Delivery') {
        typeSel.value = 'All Types';
        statusSel.value = 'Delivered';
      } else if (['Automation', 'Campaign', 'Broadcast'].includes(typeFilter)) {
        statusSel.value = 'All Status';
        typeSel.value = typeFilter;
      } else {
        typeSel.value = 'All Types';
        statusSel.value = 'All Status';
      }
      applyFilters();
    }

    function downloadLogsCSV(title) {
      const rows = [
        ['#', 'Date', 'Time', 'Channel', 'Recipient', 'Contact', 'Type', 'Preview', 'Status'],
        ...allLogs.map(l => [l.order, l.dateStr, l.timeStr, l.channel, l.recipientName || '-', l.recipientContact, l.messageType, `"${l.preview.replace(/"/g, '""')}"`, l.status])
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = `${title.toLowerCase().replace(/[^a-z0-9]+/g, '_')}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast(`Generated & downloaded "${title}" CSV!`);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/communications/logs')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allLogs = res.logs || [];
            applyFilters();
            if (res.channelPerformance) renderChannelDonut(res.channelPerformance);
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-communication-logs.html',
    'admin-logs-reports.html',
    'admin-communications-logs.html',
    'communication-logs.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-communication-logs.html and aliases successfully!")
