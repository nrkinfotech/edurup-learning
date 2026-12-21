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
  <title>Batch Reports | Attendance & Reports | Edurup Learning</title>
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
    .breadcrumbs a { color: var(--text-muted); text-decoration: none; display: inline-flex; align-items: center; gap: 5px; }
    .breadcrumbs .sep { font-size: 10px; color: var(--text-sub); }
    .breadcrumbs .current { color: var(--primary); font-weight: 600; }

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

    /* Filter Bar */
    .filter-bar {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }
    .filter-left {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }
    .f-group { display: flex; flex-direction: column; gap: 4px; }
    .f-group label { font-size: 11px; font-weight: 700; color: var(--text-muted); }
    .f-select {
      min-width: 170px;
      padding: 8px 12px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      outline: none;
      cursor: pointer;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9.5px 18px;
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

    /* 6 KPI Cards */
    .kpi-grid-6 {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 11px;
    }
    @media (max-width: 1320px) { .kpi-grid-6 { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 680px) { .kpi-grid-6 { grid-template-columns: repeat(2, 1fr); } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 13px;
      padding: 13px 14px;
      display: flex;
      align-items: center;
      gap: 11px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }
    .kpi-icon-box {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }
    .ki-blue { background: #EFF6FF; color: #2563EB; }
    .ki-green { background: #DCFCE7; color: #16A34A; }
    .ki-indigo { background: #EEF2FF; color: #4F46E5; }
    .ki-purple { background: #F3E8FF; color: #7C3AED; }
    .ki-red { background: #FEE2E2; color: #DC2626; }

    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .kpi-val-row { display: flex; align-items: baseline; gap: 6px; margin-top: 2px; }
    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-delta { font-size: 10.5px; font-weight: 800; color: #16A34A; }

    /* Master-Detail Workspace */
    .workspace-grid {
      display: grid;
      grid-template-columns: 0.78fr 2.22fr;
      gap: 15px;
      align-items: start;
    }
    @media (max-width: 1180px) { .workspace-grid { grid-template-columns: 1fr; } }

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
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text-main);
    }
    .card-title i { color: var(--primary); }

    /* Left Batches List */
    .batch-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .batch-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 11px;
      border: 1px solid var(--border-light);
      border-radius: 11px;
      cursor: pointer;
      transition: all 0.14s;
      gap: 8px;
    }
    .batch-item:hover { background: #F8FAFC; }
    .batch-item.active {
      background: #EFF6FF;
      border-color: #93C5FD;
    }
    .bi-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
    .bi-code {
      padding: 5px 8px;
      border-radius: 8px;
      font-size: 11px;
      font-weight: 800;
      flex-shrink: 0;
    }
    .bi-name { font-size: 12.5px; font-weight: 700; color: var(--text-main); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .bi-sub { font-size: 10.5px; color: var(--text-muted); }
    .bi-pct {
      padding: 3px 8px;
      border-radius: 999px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11px;
      font-weight: 800;
      flex-shrink: 0;
    }

    /* Right Panel */
    .right-stack {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    .batch-hero {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }
    .hero-badge {
      padding: 5px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 800;
    }
    .hero-title { font-size: 17px; font-weight: 800; color: var(--text-main); }
    .hero-meta { font-size: 12px; color: var(--text-muted); margin-top: 2px; font-weight: 500; }

    .subtabs-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 14px;
    }
    .subtab-btn {
      padding: 7.5px 13px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .subtab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }

    /* Inner Grids */
    .inner-top-grid {
      display: grid;
      grid-template-columns: 0.9fr 1.1fr;
      gap: 14px;
      margin-bottom: 14px;
    }
    .inner-bot-grid {
      display: grid;
      grid-template-columns: 1.35fr 0.85fr;
      gap: 14px;
    }
    @media (max-width: 980px) {
      .inner-top-grid, .inner-bot-grid { grid-template-columns: 1fr; }
    }

    .sub-card {
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 15px;
      background: #FAFBFD;
    }

    /* Donut */
    .prog-layout {
      display: flex;
      align-items: center;
      gap: 16px;
    }
    .donut-wrap {
      position: relative;
      width: 112px;
      height: 112px;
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
    .donut-center strong { font-size: 18px; font-weight: 800; line-height: 1.1; }
    .donut-center span { font-size: 9.5px; color: var(--text-muted); font-weight: 600; }

    .mod-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .leg-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }
    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; color: var(--text-main); }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; color: var(--text-main); }

    .trend-wrap {
      height: 138px;
      position: relative;
    }
    .trend-callout {
      position: absolute;
      top: 0;
      right: 8px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 4px 9px;
      font-size: 10.5px;
      pointer-events: none;
      box-shadow: 0 4px 10px rgba(15, 23, 42, 0.06);
    }
    .trend-callout strong { display: block; color: var(--text-main); }

    /* Summary Table */
    .sum-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }
    .sum-table th {
      text-align: left;
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 700;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border);
    }
    .sum-table td {
      padding: 9px 4px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      font-weight: 600;
    }
    .sum-table tr:last-child td { border-bottom: none; }
    .bar-track {
      width: 105px;
      height: 8px;
      border-radius: 999px;
      background: #E2E8F0;
      overflow: hidden;
    }
    .bar-fill-green { height: 100%; border-radius: 999px; background: #16A34A; }
    .bar-fill-blue { height: 100%; border-radius: 999px; background: #2563EB; }

    .insight-list { display: flex; flex-direction: column; gap: 9px; }
    .insight-item { display: flex; align-items: flex-start; gap: 8px; font-size: 12px; font-weight: 500; line-height: 1.35; }
    .insight-icon {
      width: 19px;
      height: 19px;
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

    .sub-pane { display: none; }
    .sub-pane.active { display: block; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, batches, courses, reports..." onkeyup="filterBatchList(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('5 active cohort reports synced')" title="Notifications">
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
        <span class="current">Batch Reports</span>
      </div>

      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-users-rectangle"></i>
        </div>
        <div class="page-title-text">
          <h1>Batch Reports</h1>
          <p>Performance, attendance and learning progress of each batch.</p>
        </div>
      </div>

      <!-- TOP CATEGORY TABS -->
      <div class="tabs-row">
        <button class="tab-btn" onclick="window.location.href='admin-attendance-reports.html'"><i class="fa-solid fa-table-cells-large"></i> Overview</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance.html'"><i class="fa-regular fa-calendar-check"></i> Attendance Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance-reports.html'"><i class="fa-regular fa-file-lines"></i> Assessment Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-student-reports.html'"><i class="fa-solid fa-arrow-trend-up"></i> Student Progress</button>
        <button class="tab-btn active"><i class="fa-solid fa-users-rectangle"></i> Batch Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance-course-reports.html'"><i class="fa-solid fa-book-open"></i> Course Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-custom-reports.html'"><i class="fa-solid fa-sliders"></i> Custom Reports</button>
      </div>

      <!-- FILTER ROW -->
      <div class="filter-bar">
        <div class="filter-left">
          <div class="f-group">
            <label>Course</label>
            <select class="f-select" id="courseSelect" onchange="onCourseFilter(this.value)">
              <option value="All">All Courses</option>
              <option value="Data Analytics">Data Analytics</option>
              <option value="Data Science">Data Science</option>
              <option value="Digital Marketing">Digital Marketing</option>
              <option value="Full Stack Development">Full Stack Development</option>
              <option value="HR Management">HR Management</option>
            </select>
          </div>
          <div class="f-group">
            <label>Batch</label>
            <select class="f-select" id="batchSelect" onchange="selectBatchByCode(this.value)"></select>
          </div>
          <div class="f-group">
            <label>Date Range</label>
            <select class="f-select" onchange="showToast('Updated range: ' + this.value)">
              <option>Dec 1, 2026 – Dec 16, 2026</option>
              <option>Nov 15, 2026 – Nov 30, 2026</option>
              <option>Last 30 Days</option>
            </select>
          </div>
        </div>

        <button class="btn-primary" onclick="exportBatchCSV()">
          <i class="fa-solid fa-download"></i> Export
        </button>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid-6">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl">Total Students</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiTotalStu">48</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-check"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Attendance</div>
            <div class="kpi-val-row">
              <div class="kpi-val" id="kpiAvgAtt">94%</div>
              <span class="kpi-delta" id="kpiAttDelta">^ +4%</span>
            </div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-indigo"><i class="fa-solid fa-graduation-cap"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Assessment Score</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiAssess">78%</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-layer-group"></i></div>
          <div>
            <div class="kpi-lbl">Course Progress</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiProg">68%</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-user-check"></i></div>
          <div>
            <div class="kpi-lbl">Active Students</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiActive">46</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-red"><i class="fa-solid fa-user-xmark"></i></div>
          <div>
            <div class="kpi-lbl">Inactive Students</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kpiInactive">2</div></div>
          </div>
        </div>
      </div>

      <!-- MASTER-DETAIL WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT: BATCHES LIST -->
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-layer-group"></i> Batches (<span id="batchCountLbl">5</span>)</div>
          </div>
          <div class="batch-list" id="batchListBox"></div>
        </div>

        <!-- RIGHT: SELECTED BATCH DETAILS -->
        <div class="panel-card right-stack">

          <div>
            <div class="batch-hero">
              <span class="hero-badge" id="heroBadge" style="background:#DBEAFE;color:#1D4ED8;">DA-06</span>
              <div>
                <div class="hero-title" id="heroTitle">Data Analytics – Batch DA-06</div>
                <div class="hero-meta" id="heroMeta">Course: Data Analytics | Duration: Oct 1, 2026 – Jan 31, 2027 | Students: 48</div>
              </div>
            </div>

            <div class="subtabs-row">
              <button class="subtab-btn active" onclick="switchSubPane(this, 'overviewPane')"><i class="fa-solid fa-users-rectangle"></i> Batch Overview</button>
              <button class="subtab-btn" onclick="switchSubPane(this, 'attendancePane')"><i class="fa-regular fa-calendar-check"></i> Attendance</button>
              <button class="subtab-btn" onclick="switchSubPane(this, 'assessmentsPane')"><i class="fa-regular fa-file-lines"></i> Assessments</button>
              <button class="subtab-btn" onclick="switchSubPane(this, 'assignmentsPane')"><i class="fa-solid fa-list-check"></i> Assignments</button>
              <button class="subtab-btn" onclick="switchSubPane(this, 'projectsPane')"><i class="fa-solid fa-diagram-project"></i> Projects</button>
              <button class="subtab-btn" onclick="switchSubPane(this, 'progressPane')"><i class="fa-solid fa-chart-line"></i> Progress</button>
            </div>
          </div>

          <!-- PANE 1: OVERVIEW -->
          <div class="sub-pane active" id="overviewPane">
            <div class="inner-top-grid">
              <div class="sub-card">
                <div class="prog-layout">
                  <div class="donut-wrap">
                    <canvas id="progDonut"></canvas>
                    <div class="donut-center">
                      <strong id="donutProgPct">68%</strong>
                      <span>Course Progress</span>
                    </div>
                  </div>
                  <div class="mod-legend">
                    <div class="leg-row">
                      <span class="leg-lbl"><span class="leg-dot" style="background:#16A34A;"></span> Completed Modules</span>
                      <span class="leg-val" id="modComp">5 / 8</span>
                    </div>
                    <div class="leg-row">
                      <span class="leg-lbl"><span class="leg-dot" style="background:#2563EB;"></span> In Progress</span>
                      <span class="leg-val" id="modInProg">2 / 8</span>
                    </div>
                    <div class="leg-row">
                      <span class="leg-lbl"><span class="leg-dot" style="background:#CBD5E1;"></span> Not Started</span>
                      <span class="leg-val" id="modNot">1 / 8</span>
                    </div>
                  </div>
                </div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13.5px;"><i class="fa-regular fa-calendar"></i> Attendance Trend</div>
                </div>
                <div class="trend-wrap">
                  <div class="trend-callout">
                    <strong>Dec 16, 2026</strong>
                    <span id="calloutPct">Attendance: 94%</span>
                  </div>
                  <canvas id="batchTrendChart"></canvas>
                </div>
              </div>
            </div>

            <div class="inner-bot-grid">
              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13.5px;">Batch Performance Summary</div>
                </div>
                <table class="sum-table">
                  <thead>
                    <tr>
                      <th>Metric</th>
                      <th>Count / Score</th>
                      <th>Percentage</th>
                      <th></th>
                    </tr>
                  </thead>
                  <tbody id="perfSummaryBody"></tbody>
                </table>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:10px;">
                  <div class="card-title" style="font-size:13.5px;"><i class="fa-solid fa-chart-simple"></i> Quick Insights</div>
                </div>
                <div class="insight-list" id="quickInsightsList"></div>
              </div>
            </div>
          </div>

          <!-- SECONDARY SUB-PANES -->
          <div class="sub-pane" id="attendancePane"></div>
          <div class="sub-pane" id="assessmentsPane"></div>
          <div class="sub-pane" id="assignmentsPane"></div>
          <div class="sub-pane" id="projectsPane"></div>
          <div class="sub-pane" id="progressPane"></div>

        </div>
      </div>

    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allBatches = [];
    let selectedBatch = null;
    let searchTerm = '';
    let courseFilter = 'All';
    let progDonut = null;
    let trendChart = null;

    function switchSubPane(btn, paneId) {
      document.querySelectorAll('.subtab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      document.querySelectorAll('.sub-pane').forEach(p => p.classList.remove('active'));
      document.getElementById(paneId).classList.add('active');
    }

    function filterBatchList(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderBatchList();
    }

    function onCourseFilter(val) {
      courseFilter = val;
      renderBatchList();
      const firstMatch = allBatches.find(b => courseFilter === 'All' || b.courseName === courseFilter);
      if (firstMatch) selectBatchByCode(firstMatch.batchCode);
    }

    function renderBatchList() {
      const filtered = allBatches.filter(b => {
        if (courseFilter !== 'All' && b.courseName !== courseFilter) return false;
        if (searchTerm) {
          const hay = `${b.batchCode} ${b.courseName}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
      document.getElementById('batchCountLbl').textContent = filtered.length;
      document.getElementById('batchListBox').innerHTML = filtered.map(b => `
        <div class="batch-item ${selectedBatch && selectedBatch.batchCode === b.batchCode ? 'active' : ''}" onclick="selectBatchByCode('${b.batchCode}')">
          <div class="bi-left">
            <span class="bi-code" style="background:${b.badgeBg};color:${b.badgeColor};">${b.batchCode}</span>
            <div style="min-width:0;">
              <div class="bi-name">${b.courseName}</div>
              <div class="bi-sub">${b.totalStudents} Students</div>
            </div>
          </div>
          <span class="bi-pct">${b.avgAttendancePct}% &gt;</span>
        </div>
      `).join('');
    }

    function selectBatchByCode(code) {
      const b = allBatches.find(x => x.batchCode === code) || allBatches[0];
      if (!b) return;
      selectedBatch = b;
      document.getElementById('batchSelect').value = b.batchCode;
      renderBatchList();
      renderSelectedBatch(b);
    }

    function renderSelectedBatch(b) {
      document.getElementById('kpiTotalStu').textContent = b.totalStudents;
      document.getElementById('kpiAvgAtt').textContent = `${b.avgAttendancePct}%`;
      document.getElementById('kpiAttDelta').textContent = `^ ${b.attendanceDelta}`;
      document.getElementById('kpiAssess').textContent = `${b.avgAssessmentPct}%`;
      document.getElementById('kpiProg').textContent = `${b.courseProgressPct}%`;
      document.getElementById('kpiActive').textContent = b.activeStudents;
      document.getElementById('kpiInactive').textContent = b.inactiveStudents;

      const hb = document.getElementById('heroBadge');
      hb.textContent = b.batchCode;
      hb.style.background = b.badgeBg;
      hb.style.color = b.badgeColor;
      document.getElementById('heroTitle').textContent = `${b.courseName} – Batch ${b.batchCode}`;
      document.getElementById('heroMeta').textContent = `Course: ${b.courseName} | Duration: ${b.durationLabel} | Students: ${b.totalStudents}`;

      // Donut
      const ctxD = document.getElementById('progDonut').getContext('2d');
      if (progDonut) progDonut.destroy();
      progDonut = new Chart(ctxD, {
        type: 'doughnut',
        data: {
          labels: ['Completed', 'In Progress', 'Not Started'],
          datasets: [{
            data: [b.modulesCompleted, b.modulesInProgress, b.modulesNotStarted],
            backgroundColor: ['#2563EB', '#60A5FA', '#E2E8F0'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '74%', plugins: { legend: { display: false } } }
      });
      document.getElementById('donutProgPct').textContent = `${b.courseProgressPct}%`;
      document.getElementById('modComp').textContent = `${b.modulesCompleted} / ${b.totalModules}`;
      document.getElementById('modInProg').textContent = `${b.modulesInProgress} / ${b.totalModules}`;
      document.getElementById('modNot').textContent = `${b.modulesNotStarted} / ${b.totalModules}`;

      // Trend
      const ctxT = document.getElementById('batchTrendChart').getContext('2d');
      if (trendChart) trendChart.destroy();
      trendChart = new Chart(ctxT, {
        type: 'line',
        data: {
          labels: b.trendLabels,
          datasets: [{
            label: 'Attendance %',
            data: b.trendValues,
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.14)',
            fill: true,
            tension: 0.35,
            pointRadius: 3,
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
            y: { min: 80, max: 100, ticks: { callback: v => v + '%', font: { size: 9.5 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { maxTicksLimit: 8, font: { size: 9.5 } }, grid: { display: false } }
          }
        }
      });
      document.getElementById('calloutPct').textContent = `Attendance: ${b.avgAttendancePct}%`;

      // Performance Summary Table
      document.getElementById('perfSummaryBody').innerHTML = `
        <tr>
          <td><i class="fa-solid fa-users" style="color:#2563EB;margin-right:7px;"></i> Attendance</td>
          <td>${b.avgAttendancePct}% (Avg.)</td>
          <td>${b.avgAttendancePct}%</td>
          <td><div class="bar-track"><div class="bar-fill-green" style="width:${b.avgAttendancePct}%;"></div></div></td>
        </tr>
        <tr>
          <td><i class="fa-regular fa-file-lines" style="color:#2563EB;margin-right:7px;"></i> Assessment (Avg. Score)</td>
          <td>${b.avgAssessmentPct}%</td>
          <td>${b.avgAssessmentPct}%</td>
          <td><div class="bar-track"><div class="bar-fill-blue" style="width:${b.avgAssessmentPct}%;"></div></div></td>
        </tr>
        <tr>
          <td><i class="fa-regular fa-square-check" style="color:#16A34A;margin-right:7px;"></i> Assignments (Submission Rate)</td>
          <td>${b.assignmentsDoneLabel}</td>
          <td>${b.assignmentsPct}%</td>
          <td><div class="bar-track"><div class="bar-fill-green" style="width:${b.assignmentsPct}%;"></div></div></td>
        </tr>
        <tr>
          <td><i class="fa-solid fa-diagram-project" style="color:#2563EB;margin-right:7px;"></i> Projects (Completion Rate)</td>
          <td>${b.projectsDoneLabel}</td>
          <td>${b.projectsPct}%</td>
          <td><div class="bar-track"><div class="bar-fill-blue" style="width:${b.projectsPct}%;"></div></div></td>
        </tr>
      `;

      // Insights
      document.getElementById('quickInsightsList').innerHTML = (b.insights || []).map(txt => `
        <div class="insight-item">
          <span class="insight-icon"><i class="fa-solid fa-check"></i></span>
          <span>${txt}</span>
        </div>
      `).join('');

      // Secondary detail panes
      document.getElementById('attendancePane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Attendance Summary — ${b.batchCode}</h4><p style="font-size:13px;color:var(--text-muted);">Average Attendance: <strong>${b.avgAttendancePct}%</strong> (${b.attendanceDelta} vs previous period) · Active Learners: <strong>${b.activeStudents}/${b.totalStudents}</strong></p></div>`;
      document.getElementById('assessmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assessment Analytics — ${b.batchCode}</h4><p style="font-size:13px;color:var(--text-muted);">Cohort Average Score: <strong>${b.avgAssessmentPct}%</strong> across ${b.totalStudents} enrolled students.</p></div>`;
      document.getElementById('assignmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assignment Submissions — ${b.batchCode}</h4><p style="font-size:13px;color:var(--text-muted);">Submitted: <strong>${b.assignmentsDoneLabel}</strong> (<strong>${b.assignmentsPct}%</strong> submission rate).</p></div>`;
      document.getElementById('projectsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Capstone & Live Projects — ${b.batchCode}</h4><p style="font-size:13px;color:var(--text-muted);">Completed: <strong>${b.projectsDoneLabel}</strong> (<strong>${b.projectsPct}%</strong> completion rate).</p></div>`;
      document.getElementById('progressPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Curriculum Progress — ${b.batchCode}</h4><p style="font-size:13px;color:var(--text-muted);">Completed <strong>${b.modulesCompleted}/${b.totalModules}</strong> modules · <strong>${b.courseProgressPct}%</strong> overall syllabus progress.</p></div>`;
    }

    function exportBatchCSV() {
      if (!selectedBatch) return;
      const b = selectedBatch;
      const csv = [
        'Batch,Course,Duration,Total Students,Active,Inactive,Avg Attendance %,Avg Assessment %,Assignments Rate %,Projects Rate %,Course Progress %',
        `"${b.batchCode}","${b.courseName}","${b.durationLabel}",${b.totalStudents},${b.activeStudents},${b.inactiveStudents},${b.avgAttendancePct}%,${b.avgAssessmentPct}%,${b.assignmentsPct}%,${b.projectsPct}%,${b.courseProgressPct}%`
      ].join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `edurup-batch-${b.batchCode.toLowerCase()}-report.csv`;
      a.click();
      showToast(`Exported report for Batch ${b.batchCode}`);
    }

    function loadBatchReports() {
      fetch('/api/admin/attendance/batch-reports')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allBatches = res.batches || [];
            document.getElementById('batchSelect').innerHTML = allBatches.map(b => `<option value="${b.batchCode}">${b.batchCode}</option>`).join('');
            if (allBatches.length) selectBatchByCode(allBatches[0].batchCode);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadBatchReports);
  </script>
</body>
</html>
"""

for fname in [
    'admin-batch-reports.html',
    'admin-attendance-batch-reports.html',
    'batch-reports.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-batch-reports.html and aliases successfully!")
