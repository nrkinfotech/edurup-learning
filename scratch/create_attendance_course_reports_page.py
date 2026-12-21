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
  <title>Course Reports | Attendance & Reports | Edurup Learning</title>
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
      align-items: flex-end;
      gap: 9px;
      flex-wrap: wrap;
    }
    .f-group { display: flex; flex-direction: column; gap: 3px; }
    .f-group label { font-size: 10.5px; font-weight: 700; color: var(--text-muted); }
    .hd-select {
      min-width: 135px;
      padding: 8px 11px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      outline: none;
      cursor: pointer;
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

    /* Top Tabs */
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
      padding: 8px 13px;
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
    .ki-amber { background: #FEF3C7; color: #D97706; }
    .ki-purple { background: #F3E8FF; color: #7C3AED; }
    .ki-indigo { background: #EEF2FF; color: #4F46E5; }

    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .kpi-val-row { display: flex; align-items: baseline; gap: 6px; margin-top: 2px; }
    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-delta { font-size: 10.5px; font-weight: 800; color: #16A34A; background: #DCFCE7; padding: 1px 6px; border-radius: 999px; }

    /* Master-Detail */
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
      margin-bottom: 11px;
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

    .mini-search { position: relative; margin-bottom: 11px; }
    .mini-search i { position: absolute; left: 10px; top: 50%; transform: translateY(-50%); color: var(--text-sub); font-size: 12px; }
    .mini-search input {
      width: 100%;
      padding: 7.5px 10px 7.5px 30px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    .course-list { display: flex; flex-direction: column; gap: 7px; }
    .course-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 9.5px 10px;
      border: 1px solid var(--border-light);
      border-radius: 11px;
      cursor: pointer;
      transition: all 0.14s;
      gap: 8px;
    }
    .course-item:hover { background: #F8FAFC; }
    .course-item.active { background: #EFF6FF; border-color: #93C5FD; }
    .ci-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
    .ci-ico {
      width: 32px;
      height: 32px;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }
    .ci-name { font-size: 12.5px; font-weight: 700; color: var(--text-main); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .ci-sub { font-size: 10.5px; color: var(--text-muted); }
    .ci-pct {
      padding: 3px 8px;
      border-radius: 999px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11px;
      font-weight: 800;
      flex-shrink: 0;
    }

    /* Right Panel */
    .course-hero {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 13px;
      flex-wrap: wrap;
    }
    .hero-left { display: flex; align-items: center; gap: 12px; }
    .hero-ico {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }
    .hero-title { font-size: 18px; font-weight: 800; color: var(--text-main); }
    .hero-meta { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; font-weight: 500; }

    .btn-view-course {
      padding: 7.5px 13px;
      border: 1px solid #BFDBFE;
      border-radius: 9px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .subtabs-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 14px;
    }
    .subtab-btn {
      padding: 7px 12px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11.5px;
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
    .inner-top-3 {
      display: grid;
      grid-template-columns: 1.1fr 1fr 0.95fr;
      gap: 12px;
      margin-bottom: 13px;
    }
    .inner-bot-2 {
      display: grid;
      grid-template-columns: 1.35fr 0.9fr;
      gap: 12px;
    }
    @media (max-width: 1120px) {
      .inner-top-3, .inner-bot-2 { grid-template-columns: 1fr; }
    }

    .sub-card {
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
      background: #FAFBFD;
      min-width: 0;
    }

    .trend-wrap { height: 140px; position: relative; }
    .trend-callout {
      position: absolute;
      top: 0;
      right: 8px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 3px 8px;
      font-size: 10px;
      box-shadow: 0 4px 10px rgba(15, 23, 42, 0.06);
      pointer-events: none;
    }
    .trend-callout strong { display: block; color: var(--text-main); }

    .comp-layout { display: flex; align-items: center; gap: 12px; }
    .donut-wrap { position: relative; width: 104px; height: 104px; flex-shrink: 0; }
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
    .donut-center strong { font-size: 17px; font-weight: 800; line-height: 1.1; }
    .donut-center span { font-size: 9px; color: var(--text-muted); font-weight: 600; }

    .comp-legend { flex: 1; display: flex; flex-direction: column; gap: 7px; }
    .leg-row { display: flex; align-items: center; justify-content: space-between; font-size: 11px; }
    .leg-lbl { display: flex; align-items: center; gap: 6px; font-weight: 600; }
    .leg-dot { width: 7px; height: 7px; border-radius: 50%; }
    .leg-val { font-weight: 800; }

    .bp-list { display: flex; flex-direction: column; gap: 12px; }
    .bp-top { display: flex; align-items: center; justify-content: space-between; font-size: 11.5px; margin-bottom: 5px; }
    .bp-track { width: 100%; height: 8px; border-radius: 999px; background: #E2E8F0; overflow: hidden; }
    .bp-fill { height: 100%; border-radius: 999px; background: #16A34A; }

    /* Module-wise table */
    .mod-table { width: 100%; border-collapse: collapse; font-size: 11.5px; }
    .mod-table th {
      text-align: left;
      font-size: 10.5px;
      color: var(--text-muted);
      font-weight: 700;
      padding: 6px 6px 8px;
      border-bottom: 1px solid var(--border);
    }
    .mod-table td {
      padding: 7.5px 6px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      font-weight: 600;
    }
    .mod-table tr:last-child td { border-bottom: none; }
    .m-bar-wrap { display: flex; align-items: center; gap: 8px; }
    .m-bar-track { width: 78px; height: 7px; border-radius: 999px; background: #E2E8F0; overflow: hidden; }
    .m-bar-g { height: 100%; border-radius: 999px; background: #16A34A; }
    .m-bar-b { height: 100%; border-radius: 999px; background: #3B82F6; }

    .insight-list { display: flex; flex-direction: column; gap: 8px; margin-bottom: 12px; }
    .insight-item { display: flex; align-items: flex-start; gap: 8px; font-size: 11.5px; font-weight: 500; line-height: 1.35; }
    .insight-ico {
      width: 17px;
      height: 17px;
      border-radius: 50%;
      background: #DCFCE7;
      color: #16A34A;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 9px;
      flex-shrink: 0;
      margin-top: 1px;
    }

    .btn-risk {
      width: 100%;
      padding: 8.5px 12px;
      border: 1px solid #BFDBFE;
      border-radius: 9px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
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
          <input type="text" id="topSearchInput" placeholder="Search students, batches, courses, reports..." onkeyup="filterCourseList(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('7 course performance reports synced')" title="Notifications">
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
        <span class="current">Course Reports</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-simple"></i>
          </div>
          <div class="page-title-text">
            <h1>Course Reports</h1>
            <p>Overall performance, attendance, assessments and completion reports for each course.</p>
          </div>
        </div>

        <div class="header-actions">
          <div class="f-group">
            <label>Batch</label>
            <select class="hd-select" id="batchFilter" onchange="showToast('Filtered batch: ' + this.value)">
              <option value="All">All Batches</option>
              <option value="DA-06">DA-06</option>
              <option value="DA-07">DA-07</option>
              <option value="DS-04">DS-04</option>
              <option value="DM-08">DM-08</option>
              <option value="FS-03">FS-03</option>
            </select>
          </div>
          <div class="f-group">
            <label>Course</label>
            <select class="hd-select" id="courseSelect" onchange="if(this.value!=='All') selectCourseByName(this.value)"></select>
          </div>
          <select class="hd-select" onchange="showToast('Updated date range: ' + this.value)">
            <option>Dec 1, 2026 – Dec 16, 2026</option>
            <option>Nov 15, 2026 – Nov 30, 2026</option>
            <option>Last 30 Days</option>
          </select>
          <button class="btn-primary" onclick="exportCourseCSV()">
            <i class="fa-solid fa-download"></i> Export
          </button>
        </div>
      </div>

      <!-- TOP CATEGORY TABS -->
      <div class="tabs-row">
        <button class="tab-btn" onclick="window.location.href='admin-attendance-reports.html'"><i class="fa-solid fa-table-cells-large"></i> Overview</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance.html'"><i class="fa-regular fa-calendar-check"></i> Attendance</button>
        <button class="tab-btn" onclick="switchSubPane(document.querySelectorAll('.subtab-btn')[2], 'assessmentsPane')"><i class="fa-regular fa-file-lines"></i> Assessments</button>
        <button class="tab-btn" onclick="switchSubPane(document.querySelectorAll('.subtab-btn')[3], 'assignmentsPane')"><i class="fa-solid fa-list-check"></i> Assignments</button>
        <button class="tab-btn" onclick="switchSubPane(document.querySelectorAll('.subtab-btn')[4], 'projectsPane')"><i class="fa-solid fa-graduation-cap"></i> Projects</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance-student-reports.html'"><i class="fa-solid fa-users"></i> Student Progress</button>
        <button class="tab-btn active"><i class="fa-solid fa-book-open"></i> Course Reports</button>
        <button class="tab-btn" onclick="window.location.href='admin-custom-reports.html'"><i class="fa-solid fa-sliders"></i> Custom Reports</button>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid-6">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl">Total Courses</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kCourses">7</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-indigo"><i class="fa-solid fa-user-group"></i></div>
          <div>
            <div class="kpi-lbl">Total Enrollments</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kEnroll">286</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-check"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Attendance</div>
            <div class="kpi-val-row">
              <div class="kpi-val" id="kAtt">92%</div>
              <span class="kpi-delta" id="kAttDelta">^ +4%</span>
            </div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-trophy"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Assessment Score</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kAssess">78%</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-layer-group"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Course Progress</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kProg">68%</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-graduation-cap"></i></div>
          <div>
            <div class="kpi-lbl">Course Completion</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kComp">64%</div></div>
          </div>
        </div>
      </div>

      <!-- MASTER-DETAIL -->
      <div class="workspace-grid">

        <!-- LEFT: COURSES (7) -->
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title">Courses (<span id="courseCountLbl">7</span>)</div>
          </div>

          <div class="mini-search">
            <i class="fa-solid fa-magnifying-glass"></i>
            <input type="text" id="listSearchInput" placeholder="Search course..." onkeyup="filterCourseList(this.value)">
          </div>

          <div class="course-list" id="courseListBox"></div>
        </div>

        <!-- RIGHT: SELECTED COURSE REPORT -->
        <div class="panel-card">

          <div class="course-hero">
            <div class="hero-left">
              <div class="hero-ico" id="heroIco" style="background:#EFF6FF;color:#2563EB;"><i class="fa-solid fa-chart-column"></i></div>
              <div>
                <div class="hero-title" id="heroName">Data Analytics</div>
                <div class="hero-meta" id="heroMeta">Total Batches: 2 | Total Students: 48 | Duration: 4 Months | Active Batches: DA-06, DA-07</div>
              </div>
            </div>
            <button class="btn-view-course" onclick="window.location.href='admin-courses.html'">
              View Course Details <i class="fa-solid fa-arrow-up-right-from-square"></i>
            </button>
          </div>

          <div class="subtabs-row">
            <button class="subtab-btn active" onclick="switchSubPane(this, 'overviewPane')"><i class="fa-solid fa-table-cells-large"></i> Course Overview</button>
            <button class="subtab-btn" onclick="switchSubPane(this, 'attendancePane')"><i class="fa-regular fa-calendar-check"></i> Attendance</button>
            <button class="subtab-btn" onclick="switchSubPane(this, 'assessmentsPane')"><i class="fa-regular fa-file-lines"></i> Assessments</button>
            <button class="subtab-btn" onclick="switchSubPane(this, 'assignmentsPane')"><i class="fa-solid fa-list-check"></i> Assignments</button>
            <button class="subtab-btn" onclick="switchSubPane(this, 'projectsPane')"><i class="fa-solid fa-diagram-project"></i> Projects</button>
            <button class="subtab-btn" onclick="switchSubPane(this, 'progressPane')"><i class="fa-solid fa-users"></i> Student Progress</button>
          </div>

          <!-- PANE 1: COURSE OVERVIEW -->
          <div class="sub-pane active" id="overviewPane">
            <div class="inner-top-3">
              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-solid fa-chart-column"></i> Course Progress Trend</div>
                </div>
                <div class="trend-wrap">
                  <div class="trend-callout">
                    <strong id="calloutWk">Week 8</strong>
                    <span id="calloutPct">Progress: 68%</span>
                  </div>
                  <canvas id="courseTrendChart"></canvas>
                </div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-regular fa-circle-check"></i> Course Completion</div>
                </div>
                <div class="comp-layout">
                  <div class="donut-wrap">
                    <canvas id="courseCompDonut"></canvas>
                    <div class="donut-center">
                      <strong id="compCenterPct">64%</strong>
                      <span>Completed</span>
                    </div>
                  </div>
                  <div class="comp-legend" id="compLegendBox"></div>
                </div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:10px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-solid fa-users-rectangle"></i> Batch-wise Performance</div>
                </div>
                <div class="bp-list" id="batchPerfBox"></div>
              </div>
            </div>

            <div class="inner-bot-2">
              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-solid fa-list-ol"></i> Module-wise Progress</div>
                </div>
                <table class="mod-table">
                  <thead>
                    <tr>
                      <th>#</th>
                      <th>Module</th>
                      <th>Students Completed</th>
                      <th>Completion %</th>
                    </tr>
                  </thead>
                  <tbody id="moduleTableBody"></tbody>
                </table>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:10px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-regular fa-lightbulb"></i> Course Insights</div>
                </div>
                <div class="insight-list" id="courseInsightsBox"></div>
                <button class="btn-risk" id="atRiskBtn" onclick="showToast(this.textContent)">
                  <i class="fa-solid fa-users"></i> View At-Risk Students (12) &gt;
                </button>
              </div>
            </div>
          </div>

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
    let allCourses = [];
    let selectedCourse = null;
    let searchTerm = '';
    let trendChart = null;
    let compChart = null;

    function switchSubPane(btn, paneId) {
      document.querySelectorAll('.subtab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      document.querySelectorAll('.sub-pane').forEach(p => p.classList.remove('active'));
      document.getElementById(paneId).classList.add('active');
    }

    function filterCourseList(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('listSearchInput').value = val;
      renderCourseList();
    }

    function renderCourseList() {
      const filtered = allCourses.filter(c => !searchTerm || c.courseName.toLowerCase().includes(searchTerm));
      document.getElementById('courseCountLbl').textContent = filtered.length;
      document.getElementById('courseListBox').innerHTML = filtered.map(c => `
        <div class="course-item ${selectedCourse && selectedCourse.courseName === c.courseName ? 'active' : ''}" onclick="selectCourseByName('${c.courseName}')">
          <div class="ci-left">
            <span class="ci-ico" style="background:${c.iconBg};color:${c.iconColor};"><i class="fa-solid ${c.iconClass}"></i></span>
            <div style="min-width:0;">
              <div class="ci-name">${c.courseName}</div>
              <div class="ci-sub">${c.studentsCount} Students</div>
            </div>
          </div>
          <span class="ci-pct">${c.progressPct}% &gt;</span>
        </div>
      `).join('');
    }

    function selectCourseByName(name) {
      const c = allCourses.find(x => x.courseName === name) || allCourses[0];
      if (!c) return;
      selectedCourse = c;
      document.getElementById('courseSelect').value = c.courseName;
      renderCourseList();
      renderSelectedCourse(c);
    }

    function renderSelectedCourse(c) {
      const hi = document.getElementById('heroIco');
      hi.style.background = c.iconBg;
      hi.style.color = c.iconColor;
      hi.innerHTML = `<i class="fa-solid ${c.iconClass}"></i>`;
      document.getElementById('heroName').textContent = c.courseName;
      document.getElementById('heroMeta').textContent = `Total Batches: ${c.totalBatches} | Total Students: ${c.studentsCount} | Duration: ${c.durationLabel} | Active Batches: ${c.activeBatchesLabel}`;

      // Line Chart
      const ctxT = document.getElementById('courseTrendChart').getContext('2d');
      if (trendChart) trendChart.destroy();
      trendChart = new Chart(ctxT, {
        type: 'line',
        data: {
          labels: c.trendLabels,
          datasets: [{
            label: 'Progress %',
            data: c.trendValues,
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
            y: { min: 0, max: 100, ticks: { callback: v => v + '%', font: { size: 9 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { font: { size: 9 } }, grid: { display: false } }
          }
        }
      });
      document.getElementById('calloutWk').textContent = c.trendLabels[c.trendLabels.length - 1] || 'Week 8';
      document.getElementById('calloutPct').textContent = `Progress: ${c.progressPct}%`;

      // Completion Donut
      const ctxD = document.getElementById('courseCompDonut').getContext('2d');
      if (compChart) compChart.destroy();
      const total = Math.max(1, c.completedCount + c.inProgressCount + c.notStartedCount);
      compChart = new Chart(ctxD, {
        type: 'doughnut',
        data: {
          labels: ['Completed', 'In Progress', 'Not Started'],
          datasets: [{
            data: [c.completedCount, c.inProgressCount, c.notStartedCount],
            backgroundColor: ['#16A34A', '#2563EB', '#F59E0B'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '72%', plugins: { legend: { display: false } } }
      });
      document.getElementById('compCenterPct').textContent = `${c.completionPct}%`;
      document.getElementById('compLegendBox').innerHTML = `
        <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#16A34A;"></span> Completed (${c.completedCount})</span><span class="leg-val">${Math.round((c.completedCount/total)*100)}%</span></div>
        <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#2563EB;"></span> In Progress (${c.inProgressCount})</span><span class="leg-val">${Math.round((c.inProgressCount/total)*100)}%</span></div>
        <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#F59E0B;"></span> Not Started (${c.notStartedCount})</span><span class="leg-val">${Math.round((c.notStartedCount/total)*100)}%</span></div>
      `;

      // Batch Performance
      document.getElementById('batchPerfBox').innerHTML = (c.batches || []).map(b => `
        <div>
          <div class="bp-top">
            <strong>${b.batchCode}</strong>
            <span style="color:var(--text-muted);font-weight:600;">${b.studentsCount} Students</span>
            <strong>${b.progressPct}%</strong>
          </div>
          <div class="bp-track"><div class="bp-fill" style="width:${b.progressPct}%;"></div></div>
        </div>
      `).join('');

      // Module-wise table
      document.getElementById('moduleTableBody').innerHTML = (c.modules || []).map(m => `
        <tr>
          <td>${m.num}</td>
          <td>${m.moduleTitle}</td>
          <td>${m.completedLabel}</td>
          <td>
            <div class="m-bar-wrap">
              <div class="m-bar-track"><div class="${m.completionPct >= 85 ? 'm-bar-g' : 'm-bar-b'}" style="width:${m.completionPct}%;"></div></div>
              <span>${m.completionPct}%</span>
            </div>
          </td>
        </tr>
      `).join('');

      // Insights
      document.getElementById('courseInsightsBox').innerHTML = (c.insights || []).map(txt => `
        <div class="insight-item">
          <span class="insight-ico"><i class="fa-solid fa-check"></i></span>
          <span>${txt}</span>
        </div>
      `).join('');
      document.getElementById('atRiskBtn').innerHTML = `<i class="fa-solid fa-users"></i> View At-Risk Students (${c.atRiskCount}) &gt;`;

      // Sub-panes
      document.getElementById('attendancePane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Course Attendance — ${c.courseName}</h4><p style="font-size:13px;color:var(--text-muted);">Average Attendance: <strong>${c.attendancePct}%</strong> across ${c.totalBatches} active batch(es) (${c.activeBatchesLabel}).</p></div>`;
      document.getElementById('assessmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assessments — ${c.courseName}</h4><p style="font-size:13px;color:var(--text-muted);">Average Assessment Score: <strong>${c.assessmentScore}%</strong> across ${c.studentsCount} learners.</p></div>`;
      document.getElementById('assignmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assignments — ${c.courseName}</h4><p style="font-size:13px;color:var(--text-muted);">Overall module assignment submission rate is consistently above <strong>92%</strong>.</p></div>`;
      document.getElementById('projectsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Capstone Projects — ${c.courseName}</h4><p style="font-size:13px;color:var(--text-muted);">Capstone Completion: <strong>${c.completionPct}%</strong> (${c.completedCount} learners completed).</p></div>`;
      document.getElementById('progressPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Student Progress Distribution — ${c.courseName}</h4><p style="font-size:13px;color:var(--text-muted);">Completed: <strong>${c.completedCount}</strong> · In Progress: <strong>${c.inProgressCount}</strong> · Not Started: <strong>${c.notStartedCount}</strong> · At Risk: <strong>${c.atRiskCount}</strong></p></div>`;
    }

    function exportCourseCSV() {
      if (!selectedCourse) return;
      const c = selectedCourse;
      const rows = [
        ['Course,Batches,Students,Duration,Avg Attendance %,Avg Assessment %,Avg Progress %,Completion %'],
        [`"${c.courseName}",${c.totalBatches},${c.studentsCount},"${c.durationLabel}",${c.attendancePct}%,${c.assessmentScore}%,${c.progressPct}%,${c.completionPct}%`]
      ];
      const csv = rows.join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `edurup-course-${c.courseName.toLowerCase().replace(/[^a-z0-9]+/g, '-')}-report.csv`;
      a.click();
      showToast(`Exported Course Report for ${c.courseName}`);
    }

    function loadCourseReports() {
      fetch('/api/admin/attendance/course-reports')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allCourses = res.courses || [];
            if (res.kpis) {
              document.getElementById('kCourses').textContent = res.kpis.totalCourses;
              document.getElementById('kEnroll').textContent = res.kpis.totalEnrollments;
              document.getElementById('kAtt').textContent = res.kpis.avgAttendance;
              document.getElementById('kAttDelta').textContent = `^ ${res.kpis.attendanceDelta}`;
              document.getElementById('kAssess').textContent = res.kpis.avgAssessment;
              document.getElementById('kProg').textContent = res.kpis.avgProgress;
              document.getElementById('kComp').textContent = res.kpis.courseCompletion;
            }
            document.getElementById('courseSelect').innerHTML =
              '<option value="All">All Courses</option>' +
              allCourses.map(c => `<option value="${c.courseName}">${c.courseName}</option>`).join('');
            if (allCourses.length) selectCourseByName(allCourses[0].courseName);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadCourseReports);
  </script>
</body>
</html>
"""

for fname in [
    'admin-attendance-course-reports.html',
    'attendance-course-reports.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-attendance-course-reports.html and alias successfully!")
