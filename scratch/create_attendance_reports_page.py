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
  <title>Reports | Attendance & Reports | Edurup Learning</title>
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

    .header-title-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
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
      gap: 9px;
      flex-wrap: wrap;
    }

    .hd-select {
      padding: 8.5px 12px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      outline: none;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9.5px 17px;
      border: none;
      border-radius: 10px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .btn-primary:hover { background: var(--primary-hover); }

    /* Top Category Tabs */
    .tabs-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 8.5px 14px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .tab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* 5 KPI Cards */
    .kpi-grid-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
    }

    @media (max-width: 1240px) { .kpi-grid-5 { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 680px) { .kpi-grid-5 { grid-template-columns: 1fr; } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-icon-box {
      width: 42px;
      height: 42px;
      border-radius: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      flex-shrink: 0;
    }
    .ki-blue { background: #EFF6FF; color: #2563EB; }
    .ki-indigo { background: #EEF2FF; color: #4F46E5; }
    .ki-green { background: #DCFCE7; color: #16A34A; }
    .ki-amber { background: #FEF3C7; color: #D97706; }
    .ki-purple { background: #F3E8FF; color: #7C3AED; }

    .kpi-lbl-row { display: flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 600; color: var(--text-muted); }
    .kpi-delta { color: #16A34A; font-weight: 800; font-size: 11px; }
    .kpi-val-row { display: flex; align-items: baseline; gap: 6px; margin-top: 2px; }
    .kpi-val { font-size: 21px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-sub { font-size: 10.5px; color: var(--text-muted); font-weight: 500; }

    /* Middle 2-Col Grid */
    .mid-grid {
      display: grid;
      grid-template-columns: 1.15fr 1fr;
      gap: 15px;
      align-items: stretch;
    }

    @media (max-width: 1160px) { .mid-grid { grid-template-columns: 1fr; } }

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

    .trend-wrap {
      height: 175px;
      position: relative;
    }
    .trend-callout {
      position: absolute;
      top: 4px;
      right: 12px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
      border-radius: 8px;
      padding: 5px 10px;
      font-size: 11px;
      pointer-events: none;
    }
    .trend-callout strong { display: block; color: var(--text-main); font-size: 11px; }
    .trend-callout span { color: var(--text-muted); font-weight: 600; }

    /* Batch-wise Attendance */
    .bw-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }
    .bw-table th {
      text-align: left;
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 700;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border-light);
    }
    .bw-table td {
      padding: 8.5px 4px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
    }
    .bw-table tr:last-child td { border-bottom: none; }
    .bw-label { font-weight: 700; color: var(--text-main); }

    .bar-track {
      width: 115px;
      height: 8px;
      border-radius: 999px;
      background: #E2E8F0;
      overflow: hidden;
      display: inline-block;
      vertical-align: middle;
    }
    .bar-fill {
      height: 100%;
      border-radius: 999px;
      background: linear-gradient(90deg, #16A34A, #22C55E);
    }
    .bar-pct { font-weight: 800; margin-left: 8px; font-size: 12px; color: var(--text-main); }

    .view-link {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--primary);
      text-decoration: none;
      cursor: pointer;
      white-space: nowrap;
    }
    .view-link:hover { text-decoration: underline; }

    /* Sub-tabs inside Detailed Reports */
    .subtabs {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .subtab-btn {
      padding: 6px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FAFBFD;
      color: var(--text-muted);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .subtab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }

    /* Detailed Table */
    .table-wrap { overflow-x: auto; }
    .dr-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }
    .dr-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }
    .dr-table td {
      padding: 11px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .stu-cell {
      display: flex;
      align-items: center;
      gap: 9px;
    }
    .stu-av {
      width: 33px;
      height: 33px;
      border-radius: 50%;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .stu-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .stu-email { font-size: 10.5px; color: var(--text-muted); }

    .cnt-pill {
      display: inline-block;
      min-width: 32px;
      text-align: center;
      padding: 3px 9px;
      border-radius: 7px;
      font-size: 11px;
      font-weight: 800;
    }
    .cp-green { background: #DCFCE7; color: #15803D; }
    .cp-red { background: #FEE2E2; color: #DC2626; }
    .cp-blue { background: #EFF6FF; color: #1D4ED8; }

    .btn-tbl {
      padding: 5px 10px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .btn-tbl:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }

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
      max-width: 460px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .det-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
    }
    .det-item span { display: block; font-size: 10.5px; color: var(--text-muted); font-weight: 600; }
    .det-item strong { font-size: 13px; color: var(--text-main); font-weight: 800; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, batches, courses, reports..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('All batch attendance & progress reports synced')" title="Notifications">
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
        <a href="admin-attendance.html">Attendance & Reports</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Reports</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="page-title-text">
            <h1>Reports</h1>
            <p>Attendance, performance and learning reports for your batches and courses.</p>
          </div>
        </div>

        <div class="header-actions">
          <select class="hd-select" id="batchFilter" onchange="renderDetailedTable()">
            <option value="All">All Batches</option>
            <option value="DA-06">DA-06</option>
            <option value="DS-04">DS-04</option>
            <option value="DM-08">DM-08</option>
            <option value="FS-03">FS-03</option>
            <option value="HR-02">HR-02</option>
          </select>
          <select class="hd-select" id="courseFilter" onchange="renderDetailedTable()">
            <option value="All">All Courses</option>
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science">Data Science</option>
            <option value="Digital Marketing">Digital Marketing</option>
            <option value="Full Stack">Full Stack</option>
            <option value="HR Management">HR Management</option>
          </select>
          <select class="hd-select" onchange="showToast('Updated report range: ' + this.value)">
            <option>Dec 1, 2026 – Dec 16, 2026</option>
            <option>Nov 15, 2026 – Nov 30, 2026</option>
            <option>Last 30 Days</option>
          </select>
          <button class="btn-primary" onclick="exportAllReportsCSV()">
            <i class="fa-solid fa-download"></i> Export
          </button>
        </div>
      </div>

      <!-- 7 CATEGORY TABS -->
      <div class="tabs-row">
        <button class="tab-btn active" onclick="switchTopTab(this, 'Attendance')"><i class="fa-solid fa-table-cells-large"></i> Overview</button>
        <button class="tab-btn" onclick="switchTopTab(this, 'Attendance')"><i class="fa-regular fa-calendar-check"></i> Attendance Reports</button>
        <button class="tab-btn" onclick="switchTopTab(this, 'Assessments')"><i class="fa-regular fa-file-lines"></i> Assessment Reports</button>
        <button class="tab-btn" onclick="switchTopTab(this, 'Student Progress')"><i class="fa-solid fa-arrow-trend-up"></i> Student Progress</button>
        <button class="tab-btn" onclick="window.location.href='admin-batch-reports.html'"><i class="fa-solid fa-users-rectangle"></i> Batch Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance-course-reports.html'"><i class="fa-solid fa-book-open"></i> Course Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-custom-reports.html'"><i class="fa-solid fa-sliders"></i> Custom Reports</button>
      </div>

      <!-- 5 KPI CARDS -->
      <div class="kpi-grid-5">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-calendar-check"></i></div>
          <div>
            <div class="kpi-lbl-row">Avg. Attendance <span class="kpi-delta">^ +4%</span></div>
            <div class="kpi-val-row">
              <div class="kpi-val" id="kpiAvg">92%</div>
              <span class="kpi-sub">vs. previous period</span>
            </div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box ki-indigo"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl-row">Total Students</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiTotal">286</div></div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-check"></i></div>
          <div>
            <div class="kpi-lbl-row">Present</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiPresent">263</div></div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box ki-amber"><i class="fa-regular fa-clock"></i></div>
          <div>
            <div class="kpi-lbl-row">Absent</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiAbsent">23</div></div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-chart-simple"></i></div>
          <div>
            <div class="kpi-lbl-row">Classes Conducted</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiClasses">48</div></div>
          </div>
        </div>
      </div>

      <!-- MIDDLE 2-COL GRID -->
      <div class="mid-grid">
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-regular fa-calendar"></i> Attendance Trend</div>
          </div>
          <div class="trend-wrap">
            <div class="trend-callout">
              <strong>Dec 16, 2026</strong>
              <span>Attendance: 94%</span>
            </div>
            <canvas id="repTrendChart"></canvas>
          </div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-users-viewfinder"></i> Batch-wise Attendance</div>
          </div>
          <table class="bw-table">
            <thead>
              <tr>
                <th>Batch</th>
                <th>Attendance</th>
                <th style="text-align:right;"></th>
              </tr>
            </thead>
            <tbody id="batchSummaryBody"></tbody>
          </table>
        </div>
      </div>

      <!-- BOTTOM DETAILED REPORTS -->
      <div class="panel-card">
        <div class="card-head">
          <div class="card-title"><i class="fa-regular fa-file-lines"></i> Detailed Reports</div>
          <div class="subtabs">
            <button class="subtab-btn active" onclick="switchSubTab(this, 'Attendance')">Attendance</button>
            <button class="subtab-btn" onclick="switchSubTab(this, 'Assessments')">Assessments</button>
            <button class="subtab-btn" onclick="switchSubTab(this, 'Assignments')">Assignments</button>
            <button class="subtab-btn" onclick="switchSubTab(this, 'Projects')">Projects</button>
            <button class="subtab-btn" onclick="switchSubTab(this, 'Student Progress')">Student Progress</button>
          </div>
        </div>

        <div class="table-wrap">
          <table class="dr-table">
            <thead id="detailHead"></thead>
            <tbody id="detailBody"></tbody>
          </table>
        </div>
      </div>

    </div>
  </main>

  <!-- STUDENT REPORT MODAL -->
  <div class="modal-backdrop" id="studentReportModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="srTitle" style="font-size:16px;font-weight:800;">Student Report</h3>
        <button class="modal-close" onclick="closeModal('studentReportModal')">&times;</button>
      </div>
      <div class="det-grid" id="srBody"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="btn-tbl" onclick="closeModal('studentReportModal')">Close</button>
        <button class="btn-primary" style="padding:8px 14px;font-size:12px;" onclick="exportSingleStudent()"><i class="fa-solid fa-download"></i> Export Student CSV</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allItems = [];
    let activeSubMode = 'Attendance';
    let searchTerm = '';
    let trendChart = null;
    let viewingStudent = null;

    function switchTopTab(btn, mode) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      const subBtns = Array.from(document.querySelectorAll('.subtab-btn'));
      const matchBtn = subBtns.find(b => b.textContent.trim() === mode);
      switchSubTab(matchBtn || subBtns[0], mode);
    }

    function switchSubTab(btn, mode) {
      document.querySelectorAll('.subtab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeSubMode = mode;
      renderDetailedTable();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderDetailedTable();
    }

    function filterByBatchQuick(batchCode) {
      document.getElementById('batchFilter').value = batchCode;
      renderDetailedTable();
      showToast(`Filtered Detailed Reports for batch ${batchCode}`);
    }

    function getFilteredItems() {
      const b = document.getElementById('batchFilter').value;
      const c = document.getElementById('courseFilter').value;
      return allItems.filter(it => {
        if (b !== 'All' && it.batch !== b) return false;
        if (c !== 'All' && it.course !== c) return false;
        if (searchTerm) {
          const hay = `${it.studentName} ${it.email} ${it.batch} ${it.course}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
    }

    function renderDetailedTable() {
      const items = getFilteredItems();
      const thead = document.getElementById('detailHead');
      const tbody = document.getElementById('detailBody');

      if (activeSubMode === 'Attendance') {
        thead.innerHTML = '<tr><th>Student</th><th>Batch</th><th>Course</th><th>Classes</th><th>Present</th><th>Absent</th><th>Attendance %</th><th>Actions</th></tr>';
      } else {
        thead.innerHTML = `<tr><th>Student</th><th>Batch</th><th>Course</th><th>Classes</th><th>Attendance %</th><th>${activeSubMode}</th><th>Overall Progress</th><th>Actions</th></tr>`;
      }

      tbody.innerHTML = items.length === 0
        ? '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching student report records found.</td></tr>'
        : items.map(it => {
          const extraVal = activeSubMode === 'Assessments' ? it.assessmentScore
            : (activeSubMode === 'Assignments' ? it.assignmentsDone
            : (activeSubMode === 'Projects' ? it.projectsDone : it.progressPct));
          const midCols = activeSubMode === 'Attendance'
            ? `<td><span class="cnt-pill cp-green">${it.presentCount}</span></td>
               <td><span class="cnt-pill cp-red">${it.absentCount}</span></td>
               <td><span class="cnt-pill cp-green">${it.attendancePct}%</span></td>`
            : `<td><span class="cnt-pill cp-green">${it.attendancePct}%</span></td>
               <td><span class="cnt-pill cp-blue">${extraVal}</span></td>
               <td><span class="cnt-pill cp-green">${it.progressPct}</span></td>`;
          return `
            <tr>
              <td>
                <div class="stu-cell">
                  <span class="stu-av" style="background:${it.avatarBg || '#DCFCE7'};color:${it.avatarColor || '#15803D'};">${it.avatarCode}</span>
                  <div>
                    <div class="stu-name">${it.studentName}</div>
                    <div class="stu-email">${it.email}</div>
                  </div>
                </div>
              </td>
              <td style="font-weight:700;">${it.batch}</td>
              <td style="font-weight:600;">${it.course}</td>
              <td style="font-weight:700;">${it.classesCount}</td>
              ${midCols}
              <td>
                <button class="btn-tbl" onclick="viewStudentReport('${it._id}')"><i class="fa-regular fa-eye"></i> View</button>
                <button class="btn-tbl" onclick="exportStudentRow('${it._id}')"><i class="fa-solid fa-download"></i> Export</button>
              </td>
            </tr>
          `;
        }).join('');
    }

    function viewStudentReport(id) {
      const it = allItems.find(x => x._id === id);
      if (!it) return;
      viewingStudent = it;
      document.getElementById('srTitle').textContent = `${it.studentName} – Learning Report`;
      document.getElementById('srBody').innerHTML = `
        <div class="det-item"><span>Batch & Course</span><strong>${it.batch} · ${it.course}</strong></div>
        <div class="det-item"><span>Attendance</span><strong>${it.presentCount}/${it.classesCount} (${it.attendancePct}%)</strong></div>
        <div class="det-item"><span>Assessments</span><strong>${it.assessmentScore}</strong></div>
        <div class="det-item"><span>Assignments</span><strong>${it.assignmentsDone}</strong></div>
        <div class="det-item"><span>Projects</span><strong>${it.projectsDone}</strong></div>
        <div class="det-item"><span>Overall Progress</span><strong>${it.progressPct}</strong></div>
      `;
      document.getElementById('studentReportModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function exportStudentRow(id) {
      const it = allItems.find(x => x._id === id);
      if (!it) return;
      const csv = `Student,Email,Batch,Course,Classes,Present,Absent,Attendance %,Assessments,Assignments,Projects,Progress\n"${it.studentName}","${it.email}","${it.batch}","${it.course}",${it.classesCount},${it.presentCount},${it.absentCount},${it.attendancePct}%,"${it.assessmentScore}","${it.assignmentsDone}","${it.projectsDone}","${it.progressPct}"`;
      downloadCSV(csv, `${it.studentName.toLowerCase().replace(/\s+/g, '-')}-report.csv`);
      showToast(`Exported report for ${it.studentName}`);
    }

    function exportSingleStudent() {
      if (viewingStudent) exportStudentRow(viewingStudent._id);
    }

    function exportAllReportsCSV() {
      const rows = getFilteredItems();
      const headers = ['Student', 'Email', 'Batch', 'Course', 'Classes', 'Present', 'Absent', 'Attendance %', 'Assessments', 'Assignments', 'Projects', 'Progress'];
      const csv = [
        headers.join(','),
        ...rows.map(it => [it.studentName, it.email, it.batch, it.course, it.classesCount, it.presentCount, it.absentCount, it.attendancePct + '%', it.assessmentScore, it.assignmentsDone, it.projectsDone, it.progressPct].map(v => `"${v}"`).join(','))
      ].join('\\n');
      downloadCSV(csv, 'edurup-attendance-reports.csv');
      showToast('Exported Attendance & Learning Reports CSV');
    }

    function downloadCSV(content, filename) {
      const blob = new Blob([content], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      a.click();
    }

    function renderBatchSummary(list) {
      document.getElementById('batchSummaryBody').innerHTML = (list || []).map(b => `
        <tr>
          <td class="bw-label">${b.label}</td>
          <td>
            <div class="bar-track"><div class="bar-fill" style="width:${b.pct}%;"></div></div>
            <span class="bar-pct">${b.pct}%</span>
          </td>
          <td style="text-align:right;"><a class="view-link" onclick="filterByBatchQuick('${b.batch}')">View Report &gt;</a></td>
        </tr>
      `).join('');
    }

    function renderTrendChart(trend) {
      const ctx = document.getElementById('repTrendChart').getContext('2d');
      if (trendChart) trendChart.destroy();
      trendChart = new Chart(ctx, {
        type: 'line',
        data: {
          labels: trend.labels,
          datasets: [{
            label: 'Attendance %',
            data: trend.values,
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.14)',
            fill: true,
            tension: 0.35,
            pointRadius: 3.5,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#2563EB',
            pointBorderWidth: 2
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { min: 70, max: 100, ticks: { callback: v => v + '%', font: { size: 10 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { maxTicksLimit: 8, font: { size: 10 } }, grid: { display: false } }
          }
        }
      });
    }

    function loadReports() {
      fetch('/api/admin/attendance/reports')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allItems = res.items || [];
            if (res.kpis) {
              document.getElementById('kpiAvg').textContent = res.kpis.avgAttendance;
              document.getElementById('kpiTotal').textContent = res.kpis.totalStudents;
              document.getElementById('kpiPresent').textContent = res.kpis.present;
              document.getElementById('kpiAbsent').textContent = res.kpis.absent;
              document.getElementById('kpiClasses').textContent = res.kpis.classesConducted;
            }
            if (res.trend) renderTrendChart(res.trend);
            if (res.batchSummary) renderBatchSummary(res.batchSummary);
            renderDetailedTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadReports);
  </script>
</body>
</html>
"""

for fname in [
    'admin-attendance-reports.html',
    'admin-reports-attendance.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-attendance-reports.html and alias successfully!")
