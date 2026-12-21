import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Google Tag Manager -->
  <script>
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
  </script>
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-W99JDRJK"></script>
  <!-- End Google Tag Manager -->
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-SJ4Y9WRMMS"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-SJ4Y9WRMMS');
  </script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Profit & Loss | Finance | Edurup Learning</title>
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
    .notif-badge-num {
      position: absolute;
      top: -2px;
      right: -2px;
      min-width: 16px;
      height: 16px;
      border-radius: 999px;
      background: #EF4444;
      color: #FFFFFF;
      font-size: 9.5px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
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
      gap: 15px;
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

    .header-title-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box { display: flex; align-items: flex-start; gap: 12px; }
    .page-icon-badge {
      width: 40px;
      height: 40px;
      border-radius: 11px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 19px;
      flex-shrink: 0;
    }

    .page-title-text h1 { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.2; }
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 3px; }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .date-range-select {
      padding: 9px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      outline: none;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      border: none;
      border-radius: 10px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .btn-primary:hover { background: var(--primary-hover); }

    /* ---------------- 5 KPI CARDS ---------------- */
    .kpi-grid-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
    }

    @media (max-width: 1260px) { .kpi-grid-5 { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 720px) { .kpi-grid-5 { grid-template-columns: 1fr; } }

    .kpi-card {
      border-radius: 14px;
      padding: 14px 15px;
      display: flex;
      align-items: center;
      gap: 12px;
      border: 1px solid var(--border);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kc-green { background: #F0FDF4; border-color: #DCFCE7; }
    .kc-red { background: #FEF2F2; border-color: #FECACA; }
    .kc-blue { background: #F0F7FF; border-color: #DBEAFE; }
    .kc-purple { background: #F5F3FF; border-color: #EDE9FE; }
    .kc-amber { background: #FFFBEB; border-color: #FEF3C7; }

    .kpi-icon-box {
      width: 40px;
      height: 40px;
      border-radius: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      flex-shrink: 0;
    }

    .ki-green { background: #DCFCE7; color: #16A34A; }
    .ki-red { background: #FEE2E2; color: #DC2626; }
    .ki-blue { background: #DBEAFE; color: #2563EB; }
    .ki-purple { background: #EDE9FE; color: #7C3AED; }
    .ki-amber { background: #FEF3C7; color: #D97706; }

    .kpi-lbl { font-size: 11.5px; font-weight: 600; color: var(--text-muted); }
    .kpi-val { font-size: 19px; font-weight: 800; color: var(--text-main); line-height: 1.2; margin: 2px 0; }
    .kpi-sub { font-size: 10.5px; font-weight: 700; }
    .sub-green { color: #16A34A; }
    .sub-red { color: #DC2626; }
    .sub-blue { color: #2563EB; }
    .sub-purple { color: #7C3AED; }

    /* ---------------- 3-COLUMN WORKSPACE ---------------- */
    .pnl-grid {
      display: grid;
      grid-template-columns: 1.2fr 1.1fr 0.85fr;
      gap: 15px;
      align-items: start;
    }

    @media (max-width: 1280px) { .pnl-grid { grid-template-columns: 1fr; } }

    .col-stack {
      display: flex;
      flex-direction: column;
      gap: 15px;
      min-width: 0;
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      min-width: 0;
    }

    .card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }

    .card-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }
    .card-title i { color: var(--primary); }

    .btn-edit-pnl {
      padding: 5px 10px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-edit-pnl:hover { background: #EFF6FF; color: var(--primary); border-color: #BFDBFE; }

    /* P&L Statement Table */
    .pnl-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }

    .pnl-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 8px 8px;
      border-bottom: 1px solid var(--border);
      text-align: left;
    }
    .pnl-table th:not(:first-child) { text-align: right; }

    .pnl-table td {
      padding: 7.5px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
    }
    .pnl-table td:not(:first-child) { text-align: right; font-weight: 600; white-space: nowrap; }

    .sec-hdr-rev td {
      background: #F0FDF4;
      color: #15803D;
      font-weight: 800;
      font-size: 12px;
      border-bottom: 1px solid #DCFCE7;
    }
    .sec-total-rev td {
      background: #DCFCE7;
      color: #15803D;
      font-weight: 800;
      font-size: 12px;
    }

    .sec-hdr-exp td {
      background: #FEF2F2;
      color: #B91C1C;
      font-weight: 800;
      font-size: 12px;
      border-top: 8px solid #FFFFFF;
      border-bottom: 1px solid #FECACA;
    }
    .sec-total-exp td {
      background: #FEE2E2;
      color: #B91C1C;
      font-weight: 800;
      font-size: 12px;
    }

    .row-gross td {
      background: #F1F5F9;
      color: var(--text-main);
      font-weight: 800;
      border-top: 8px solid #FFFFFF;
    }
    .row-tax td {
      color: var(--text-muted);
      font-weight: 600;
    }
    .row-net td {
      background: #2563EB;
      color: #FFFFFF;
      font-weight: 800;
      font-size: 13px;
      border-bottom: none;
    }
    .row-net td:first-child { border-radius: 8px 0 0 8px; }
    .row-net td:last-child { border-radius: 0 8px 8px 0; }

    /* Charts */
    .chart-box-tall {
      height: 220px;
      position: relative;
    }

    .exp-layout {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .donut-wrap {
      position: relative;
      width: 132px;
      height: 132px;
      flex-shrink: 0;
    }
    .donut-center {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      pointer-events: none;
      text-align: center;
    }
    .donut-center strong { font-size: 13.5px; font-weight: 800; color: var(--text-main); line-height: 1.1; }
    .donut-center span { font-size: 9.5px; font-weight: 600; color: var(--text-muted); }

    .exp-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .leg-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11.5px;
    }
    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; color: var(--text-main); }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
    .leg-val { font-weight: 800; color: var(--text-main); }

    /* Summary & Insights */
    .sum-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
    }

    .sum-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 6px 8px;
      border-radius: 8px;
      font-size: 12.5px;
    }
    .sum-row span { color: var(--text-muted); font-weight: 600; }
    .sum-row strong { color: var(--text-main); font-weight: 800; }
    .sum-row.highlight {
      background: #EFF6FF;
      border: 1px solid #BFDBFE;
    }
    .sum-row.highlight span, .sum-row.highlight strong { color: #1D4ED8; font-weight: 800; }

    .insight-list {
      display: flex;
      flex-direction: column;
      gap: 11px;
    }
    .insight-item {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      font-size: 12px;
      color: var(--text-main);
      line-height: 1.4;
      font-weight: 500;
    }
    .insight-icon {
      width: 20px;
      height: 20px;
      border-radius: 50%;
      background: #DCFCE7;
      color: #16A34A;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      flex-shrink: 0;
      margin-top: 1px;
    }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.55);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 999;
      padding: 16px;
    }
    .modal-backdrop.open { display: flex; }

    .modal-card {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 520px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
      max-height: 90vh;
      overflow-y: auto;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 4px; }
    .m-field label { font-size: 11px; font-weight: 700; color: var(--text-muted); }
    .m-field input { padding: 7.5px 10px; border: 1px solid var(--border); border-radius: 8px; font-size: 12.5px; outline: none; }
  </style>
</head>
<body>
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-W99JDRJK" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->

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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, batches, invoices..." onkeyup="filterStatement(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Monthly P&L statement ready for December 2026')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-badge-num">3</span>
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

      <div class="breadcrumbs">
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i></a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-finance.html">Finance</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Profit & Loss</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="page-title-text">
            <h1>Profit & Loss (P&L)</h1>
            <p>Track revenue, expenses and profitability for Edurup Learning.</p>
          </div>
        </div>

        <div class="header-actions">
          <select class="date-range-select" id="periodSelect" onchange="loadProfitLoss(this.value)">
            <option value="dec-2026">Dec 01, 2026 – Dec 31, 2026</option>
            <option value="nov-2026">Nov 01, 2026 – Nov 30, 2026</option>
            <option value="q4-2026">Q4 2026 (Oct – Dec 2026)</option>
          </select>
          <button class="btn-primary" onclick="exportPnlCSV()">
            <i class="fa-solid fa-download"></i> Export Report
          </button>
        </div>
      </div>

      <!-- 5 KPI CARDS -->
      <div class="kpi-grid-5">
        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-coins"></i></div>
          <div>
            <div class="kpi-lbl">Total Revenue</div>
            <div class="kpi-val" id="kpiRev">₹42,50,000</div>
            <div class="kpi-sub sub-green" id="kpiRevDelta">↑ +18.4% vs previous period</div>
          </div>
        </div>

        <div class="kpi-card kc-red">
          <div class="kpi-icon-box ki-red"><i class="fa-solid fa-wallet"></i></div>
          <div>
            <div class="kpi-lbl">Total Expenses</div>
            <div class="kpi-val" id="kpiExp">₹28,40,000</div>
            <div class="kpi-sub sub-red" id="kpiExpDelta">↑ +12.7% vs previous period</div>
          </div>
        </div>

        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-chart-simple"></i></div>
          <div>
            <div class="kpi-lbl">Gross Profit</div>
            <div class="kpi-val" id="kpiGross">₹14,10,000</div>
            <div class="kpi-sub sub-blue" id="kpiGrossMargin">Gross Margin: 33.2%</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-bullseye"></i></div>
          <div>
            <div class="kpi-lbl">Net Profit</div>
            <div class="kpi-val" id="kpiNet">₹10,20,000</div>
            <div class="kpi-sub sub-purple" id="kpiNetMargin">Net Margin: 24.0%</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-arrow-trend-up"></i></div>
          <div>
            <div class="kpi-lbl">ROI</div>
            <div class="kpi-val" id="kpiRoi">35.9%</div>
            <div class="kpi-sub sub-green" id="kpiRoiDelta">↑ +4.8% vs previous period</div>
          </div>
        </div>
      </div>

      <!-- 3-COLUMN WORKSPACE -->
      <div class="pnl-grid">

        <!-- LEFT: PROFIT & LOSS STATEMENT -->
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title">Profit & Loss Statement</div>
            <button class="btn-edit-pnl" onclick="openEditPnlModal()"><i class="fa-solid fa-pen"></i> Adjust Figures</button>
          </div>

          <table class="pnl-table">
            <thead>
              <tr>
                <th>Particulars</th>
                <th>Amount (₹)</th>
                <th>% of Revenue</th>
              </tr>
            </thead>
            <tbody id="pnlTableBody"></tbody>
          </table>
        </div>

        <!-- CENTER: CHARTS -->
        <div class="col-stack">
          <div class="panel-card">
            <div class="card-head">
              <div class="card-title">Revenue vs Expenses</div>
            </div>
            <div class="chart-box-tall">
              <canvas id="revExpChart"></canvas>
            </div>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title">Expense Breakdown</div>
            </div>
            <div class="exp-layout">
              <div class="donut-wrap">
                <canvas id="expDonutChart"></canvas>
                <div class="donut-center">
                  <strong id="donutCenterAmt">₹28,40,000</strong>
                  <span>Total Expenses</span>
                </div>
              </div>
              <div class="exp-legend" id="expLegend"></div>
            </div>
          </div>
        </div>

        <!-- RIGHT: SUMMARY & INSIGHTS -->
        <div class="col-stack">
          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-regular fa-file-lines"></i> P&L Summary</div>
            </div>
            <div class="sum-list">
              <div class="sum-row"><span>Total Revenue</span><strong id="sumRev">₹42,50,000</strong></div>
              <div class="sum-row"><span>Total Expenses</span><strong id="sumExp">₹28,40,000</strong></div>
              <div class="sum-row"><span>Gross Profit</span><strong id="sumGross">₹14,10,000</strong></div>
              <div class="sum-row highlight"><span>Net Profit</span><strong id="sumNet">₹10,20,000</strong></div>
              <div class="sum-row"><span>Net Margin</span><strong id="sumNetM">24.0%</strong></div>
              <div class="sum-row"><span>Gross Margin</span><strong id="sumGrossM">33.2%</strong></div>
            </div>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-regular fa-lightbulb"></i> Key Insights</div>
            </div>
            <div class="insight-list" id="insightsList"></div>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- EDIT P&L MODAL -->
  <div class="modal-backdrop" id="editPnlModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Adjust Profit & Loss Figures</h3>
        <button class="modal-close" onclick="closeModal('editPnlModal')">&times;</button>
      </div>
      <div id="editFieldsWrap" class="f-grid-2"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-edit-pnl" style="padding:8px 14px;" onclick="closeModal('editPnlModal')">Cancel</button>
        <button class="btn-primary" onclick="savePnlAdjustments()">Save & Recalculate</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let currentStatement = null;
    let currentMetrics = null;
    let revExpChart = null;
    let expDonutChart = null;
    let searchFilter = '';

    const EXP_COLORS = ['#2563EB', '#7C3AED', '#F59E0B', '#22C55E', '#EC4899'];

    function formatINR(num) {
      return '₹' + Number(num || 0).toLocaleString('en-IN');
    }

    function filterStatement(val) {
      searchFilter = (val || '').trim().toLowerCase();
      if (currentStatement && currentMetrics) renderStatementTable();
    }

    function renderStatementTable() {
      const st = currentStatement;
      const m = currentMetrics;
      const revRows = (st.revenueItems || []).filter(r => !searchFilter || r.label.toLowerCase().includes(searchFilter));
      const expRows = (st.expenseItems || []).filter(e => !searchFilter || e.label.toLowerCase().includes(searchFilter));

      const tbody = document.getElementById('pnlTableBody');
      tbody.innerHTML = `
        <tr class="sec-hdr-rev"><td colspan="3">Revenue</td></tr>
        ${revRows.map(r => `<tr><td>${r.label}</td><td>${formatINR(r.amount)}</td><td>${r.pct}</td></tr>`).join('')}
        <tr class="sec-total-rev"><td>Total Revenue (A)</td><td>${formatINR(m.totalRevenue)}</td><td>100.0%</td></tr>

        <tr class="sec-hdr-exp"><td colspan="3">Expenses</td></tr>
        ${expRows.map(e => `<tr><td>${e.label}</td><td>${formatINR(e.amount)}</td><td>${e.pct}</td></tr>`).join('')}
        <tr class="sec-total-exp"><td>Total Expenses (B)</td><td>${formatINR(m.totalExpenses)}</td><td>${m.expensePctOfRev}</td></tr>

        <tr class="row-gross"><td>Gross Profit (A – B)</td><td>${formatINR(m.grossProfit)}</td><td>${m.grossMargin}</td></tr>
        <tr class="row-tax"><td>${st.taxRateLabel}</td><td>${formatINR(m.taxAmount)}</td><td>${m.taxPctOfRev}</td></tr>
        <tr class="row-net"><td>Net Profit</td><td>${formatINR(m.netProfit)}</td><td>${m.netMargin}</td></tr>
      `;
    }

    function renderCharts(st, m) {
      const ctx1 = document.getElementById('revExpChart').getContext('2d');
      if (revExpChart) revExpChart.destroy();
      const trend = st.monthlyTrend || { labels: [], revenueLakhs: [], expensesLakhs: [], netProfitLakhs: [] };
      revExpChart = new Chart(ctx1, {
        type: 'bar',
        data: {
          labels: trend.labels,
          datasets: [
            { label: 'Revenue', data: trend.revenueLakhs, backgroundColor: '#2563EB', borderRadius: 4, barPercentage: 0.72, order: 2 },
            { label: 'Expenses', data: trend.expensesLakhs, backgroundColor: '#A78BFA', borderRadius: 4, barPercentage: 0.72, order: 3 },
            { label: 'Net Profit', data: trend.netProfitLakhs, type: 'line', borderColor: '#22C55E', backgroundColor: '#22C55E', borderWidth: 2.5, pointRadius: 4, tension: 0.25, order: 1 }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: 'top', align: 'end', labels: { boxWidth: 10, font: { size: 11, weight: '700' } } } },
          scales: {
            y: { beginAtZero: true, max: 50, ticks: { callback: v => '₹' + v + 'L', font: { size: 10 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { font: { size: 10 } }, grid: { display: false } }
          }
        }
      });

      const ctx2 = document.getElementById('expDonutChart').getContext('2d');
      if (expDonutChart) expDonutChart.destroy();
      const bd = m.expenseBreakdown || [];
      expDonutChart = new Chart(ctx2, {
        type: 'doughnut',
        data: {
          labels: bd.map(b => b.label),
          datasets: [{ data: bd.map(b => b.amount), backgroundColor: EXP_COLORS, borderWidth: 0 }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '66%', plugins: { legend: { display: false } } }
      });

      document.getElementById('donutCenterAmt').textContent = formatINR(m.totalExpenses);
      document.getElementById('expLegend').innerHTML = bd.map((b, i) => `
        <div class="leg-row">
          <span class="leg-lbl"><span class="leg-dot" style="background:${EXP_COLORS[i % EXP_COLORS.length]};"></span> ${b.label}</span>
          <span class="leg-val">${b.pctOfExpense}%</span>
        </div>
      `).join('');
    }

    function renderKPIsAndSummary(st, m) {
      document.getElementById('kpiRev').textContent = formatINR(m.totalRevenue);
      document.getElementById('kpiRevDelta').textContent = '↑ ' + st.revenueDelta;
      document.getElementById('kpiExp').textContent = formatINR(m.totalExpenses);
      document.getElementById('kpiExpDelta').textContent = '↑ ' + st.expenseDelta;
      document.getElementById('kpiGross').textContent = formatINR(m.grossProfit);
      document.getElementById('kpiGrossMargin').textContent = 'Gross Margin: ' + m.grossMargin;
      document.getElementById('kpiNet').textContent = formatINR(m.netProfit);
      document.getElementById('kpiNetMargin').textContent = 'Net Margin: ' + m.netMargin;
      document.getElementById('kpiRoi').textContent = m.roi;
      document.getElementById('kpiRoiDelta').textContent = '↑ ' + st.roiDelta;

      document.getElementById('sumRev').textContent = formatINR(m.totalRevenue);
      document.getElementById('sumExp').textContent = formatINR(m.totalExpenses);
      document.getElementById('sumGross').textContent = formatINR(m.grossProfit);
      document.getElementById('sumNet').textContent = formatINR(m.netProfit);
      document.getElementById('sumNetM').textContent = m.netMargin;
      document.getElementById('sumGrossM').textContent = m.grossMargin;

      document.getElementById('insightsList').innerHTML = (st.insights || []).map(txt => `
        <div class="insight-item">
          <span class="insight-icon"><i class="fa-solid fa-check"></i></span>
          <span>${txt}</span>
        </div>
      `).join('');
    }

    function openEditPnlModal() {
      if (!currentStatement) return;
      const wrap = document.getElementById('editFieldsWrap');
      const revHtml = currentStatement.revenueItems.map((r, i) => `
        <div class="m-field">
          <label>${r.label} (₹)</label>
          <input type="number" class="edit-rev-inp" data-idx="${i}" value="${r.amount}">
        </div>
      `).join('');
      const expHtml = currentStatement.expenseItems.map((e, i) => `
        <div class="m-field">
          <label>${e.label} (₹)</label>
          <input type="number" class="edit-exp-inp" data-idx="${i}" value="${e.amount}">
        </div>
      `).join('');
      wrap.innerHTML = revHtml + expHtml + `
        <div class="m-field">
          <label>Estimated Taxes (₹)</label>
          <input type="number" id="editTaxAmt" value="${currentStatement.taxAmount}">
        </div>
      `;
      document.getElementById('editPnlModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function savePnlAdjustments() {
      const revInputs = Array.from(document.querySelectorAll('.edit-rev-inp'));
      const expInputs = Array.from(document.querySelectorAll('.edit-exp-inp'));
      const revenueItems = currentStatement.revenueItems.map((r, i) => ({
        label: r.label,
        amount: Number(revInputs[i].value) || 0
      }));
      const expenseItems = currentStatement.expenseItems.map((e, i) => ({
        label: e.label,
        amount: Number(expInputs[i].value) || 0
      }));
      const taxAmount = Number(document.getElementById('editTaxAmt').value) || 0;

      fetch(`/api/admin/finance/profit-loss/${currentStatement.periodKey}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ revenueItems, expenseItems, taxAmount })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('editPnlModal');
          showToast(res.message);
          currentStatement = res.statement;
          currentMetrics = res.metrics;
          renderStatementTable();
          renderKPIsAndSummary(currentStatement, currentMetrics);
          renderCharts(currentStatement, currentMetrics);
        }
      });
    }

    function exportPnlCSV() {
      if (!currentStatement || !currentMetrics) return;
      const rows = [
        ['Section', 'Particulars', 'Amount (INR)', '% of Revenue'],
        ...currentStatement.revenueItems.map(r => ['Revenue', r.label, r.amount, r.pct]),
        ['Revenue', 'Total Revenue (A)', currentMetrics.totalRevenue, '100.0%'],
        ...currentStatement.expenseItems.map(e => ['Expenses', e.label, e.amount, e.pct]),
        ['Expenses', 'Total Expenses (B)', currentMetrics.totalExpenses, currentMetrics.expensePctOfRev],
        ['Summary', 'Gross Profit (A - B)', currentMetrics.grossProfit, currentMetrics.grossMargin],
        ['Summary', currentStatement.taxRateLabel, currentMetrics.taxAmount, currentMetrics.taxPctOfRev],
        ['Summary', 'Net Profit', currentMetrics.netProfit, currentMetrics.netMargin]
      ];
      const csv = rows.map(r => r.map(v => `"${v}"`).join(',')).join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `edurup-pnl-${currentStatement.periodKey}.csv`;
      a.click();
      showToast('Exported Profit & Loss CSV report');
    }

    function loadProfitLoss(periodKey) {
      const p = periodKey || 'dec-2026';
      fetch(`/api/admin/finance/profit-loss?period=${encodeURIComponent(p)}`)
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            currentStatement = res.statement;
            currentMetrics = res.metrics;
            renderStatementTable();
            renderKPIsAndSummary(currentStatement, currentMetrics);
            renderCharts(currentStatement, currentMetrics);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', () => loadProfitLoss('dec-2026'));
  </script>
</body>
</html>
"""

for fname in [
    'admin-profit-loss.html',
    'admin-finance-profit-loss.html',
    'profit-loss.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-profit-loss.html and aliases successfully!")
