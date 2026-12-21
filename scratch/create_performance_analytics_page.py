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
  <title>Performance Analytics | Reports & Analytics | Edurup Learning</title>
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

    /* Tabs */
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
    .ki-purple { background: #F3E8FF; color: #7C3AED; }
    .ki-amber { background: #FEF3C7; color: #D97706; }

    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .kpi-val-row { display: flex; align-items: baseline; gap: 6px; margin-top: 2px; }
    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-delta { font-size: 10.5px; font-weight: 800; color: #16A34A; background: #DCFCE7; padding: 1px 6px; border-radius: 999px; }

    /* Middle & Bottom 3-Column Grids */
    .grid-mid-3 {
      display: grid;
      grid-template-columns: 1.25fr 0.95fr 0.95fr;
      gap: 14px;
      align-items: stretch;
    }
    .grid-bot-3 {
      display: grid;
      grid-template-columns: 1.15fr 1fr 0.95fr;
      gap: 14px;
      align-items: stretch;
    }
    @media (max-width: 1200px) {
      .grid-mid-3, .grid-bot-3 { grid-template-columns: 1fr; }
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
      gap: 8px;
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

    .chart-box-165 { height: 170px; position: relative; }

    /* Donut */
    .ov-layout { display: flex; align-items: center; gap: 13px; }
    .donut-wrap { position: relative; width: 118px; height: 118px; flex-shrink: 0; }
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
    .donut-center strong { font-size: 19px; font-weight: 800; line-height: 1.1; }
    .donut-center span { font-size: 9.5px; color: var(--text-muted); font-weight: 600; }

    .ov-legend { flex: 1; display: flex; flex-direction: column; gap: 7px; }
    .leg-row { display: flex; align-items: center; justify-content: space-between; font-size: 11.5px; }
    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; }

    /* Tables */
    .pa-table { width: 100%; border-collapse: collapse; font-size: 11.5px; }
    .pa-table th {
      text-align: left;
      font-size: 10.5px;
      color: var(--text-muted);
      font-weight: 700;
      padding: 6px 5px 8px;
      border-bottom: 1px solid var(--border);
    }
    .pa-table td {
      padding: 7.5px 5px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      font-weight: 600;
    }
    .pa-table tr:last-child td { border-bottom: none; }

    .c-cell { display: flex; align-items: center; gap: 8px; }
    .c-ico {
      width: 24px;
      height: 24px;
      border-radius: 7px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      flex-shrink: 0;
    }

    .bar-wrap { display: flex; align-items: center; gap: 7px; }
    .bar-track { width: 64px; height: 7px; border-radius: 999px; background: #E2E8F0; overflow: hidden; }
    .bar-fill { height: 100%; border-radius: 999px; background: #16A34A; }

    .rank-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 20px;
      height: 20px;
      border-radius: 50%;
      font-size: 10.5px;
      font-weight: 800;
      margin-right: 6px;
    }
    .rk-1 { background: #FEF3C7; color: #B45309; }
    .rk-2 { background: #E2E8F0; color: #334155; }
    .rk-3 { background: #FFEDD5; color: #C2410C; }
    .rk-n { background: #F1F5F9; color: #475569; }

    .att-pill {
      display: inline-block;
      padding: 2.5px 8px;
      border-radius: 6px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11px;
      font-weight: 800;
    }

    .insight-list { display: flex; flex-direction: column; gap: 8.5px; margin-bottom: 12px; }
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

    .btn-support {
      width: 100%;
      padding: 9px 12px;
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
    .btn-support:hover { background: #DBEAFE; }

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
      max-width: 480px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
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
        <button class="header-icon-btn" onclick="showToast('Performance analytics synced across 286 active students')" title="Notifications">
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
        <a href="admin-reports.html">Reports & Analytics</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Performance Analytics</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="page-title-text">
            <h1>Performance Analytics</h1>
            <p>Comprehensive view of student, batch and course performance across learning activities.</p>
          </div>
        </div>

        <div class="header-actions">
          <select class="hd-select" id="batchFilter" onchange="applyFilters()">
            <option value="All">All Batches</option>
            <option value="DA-06">DA-06</option>
            <option value="HR-02">HR-02</option>
            <option value="DM-08">DM-08</option>
            <option value="DS-04">DS-04</option>
            <option value="FS-03">FS-03</option>
          </select>
          <select class="hd-select" id="courseFilter" onchange="applyFilters()">
            <option value="All">All Courses</option>
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science & AI">Data Science & AI</option>
            <option value="Digital Marketing">Digital Marketing</option>
            <option value="Full Stack Development">Full Stack Development</option>
            <option value="HR Management">HR Management</option>
            <option value="Finance Analyst">Finance Analyst</option>
            <option value="Performance Marketing">Performance Marketing</option>
          </select>
          <select class="hd-select" onchange="showToast('Updated period: ' + this.value)">
            <option>Dec 1, 2026 – Dec 16, 2026</option>
            <option>Nov 15, 2026 – Nov 30, 2026</option>
            <option>Last 30 Days</option>
          </select>
          <button class="btn-primary" onclick="exportPerformanceCSV()">
            <i class="fa-solid fa-download"></i> Export
          </button>
        </div>
      </div>

      <!-- 6 TOP TABS -->
      <div class="tabs-row">
        <button class="tab-btn active" onclick="switchTopTab(this)"><i class="fa-solid fa-chart-column"></i> Performance Overview</button>
        <button class="tab-btn" onclick="window.location.href='admin-student-reports.html'"><i class="fa-regular fa-user"></i> Student Performance</button>
        <button class="tab-btn" onclick="window.location.href='admin-batch-reports.html'"><i class="fa-solid fa-users-rectangle"></i> Batch Performance</button>
        <button class="tab-btn" onclick="window.location.href='admin-course-reports.html'"><i class="fa-solid fa-graduation-cap"></i> Course Performance</button>
        <button class="tab-btn" onclick="switchTopTab(this)"><i class="fa-regular fa-file-lines"></i> Assessment Analytics</button>
        <button class="tab-btn" onclick="window.location.href='admin-custom-reports.html'"><i class="fa-solid fa-sliders"></i> Custom Analytics</button>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid-6">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl">Total Students</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kStudents">286</div></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-arrow-trend-up"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Performance</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kPerf">82%</div><span class="kpi-delta" id="kPerfDelta">^ +5%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-calendar-check"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Attendance</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kAtt">92%</div><span class="kpi-delta" id="kAttDelta">^ +4%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-layer-group"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Course Progress</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kProg">68%</div><span class="kpi-delta" id="kProgDelta">^ +7%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-trophy"></i></div>
          <div>
            <div class="kpi-lbl">Avg. Assessment Score</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kAssess">78%</div><span class="kpi-delta" id="kAssessDelta">^ +6%</span></div>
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

      <!-- MIDDLE 3 CHARTS -->
      <div class="grid-mid-3">
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-chart-column"></i> Performance Trend</div>
          </div>
          <div class="chart-box-165">
            <canvas id="perfTrendChart"></canvas>
          </div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-shield-halved"></i> Overall Performance</div>
          </div>
          <div class="ov-layout">
            <div class="donut-wrap">
              <canvas id="perfDonutChart"></canvas>
              <div class="donut-center">
                <strong id="ovPerfPct">82%</strong>
                <span>Performance</span>
              </div>
            </div>
            <div class="ov-legend" id="ovLegendBox"></div>
          </div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-chart-simple"></i> Performance Distribution</div>
          </div>
          <div class="chart-box-165">
            <canvas id="perfDistChart"></canvas>
          </div>
        </div>
      </div>

      <!-- BOTTOM 3 CARDS -->
      <div class="grid-bot-3">
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-book-open"></i> Course-wise Performance</div>
          </div>
          <table class="pa-table">
            <thead>
              <tr>
                <th>Course</th>
                <th>Students</th>
                <th>Avg. Score</th>
                <th>Progress</th>
              </tr>
            </thead>
            <tbody id="coursePerfBody"></tbody>
          </table>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-users-rectangle"></i> Batch Performance (Top 5)</div>
          </div>
          <table class="pa-table">
            <thead>
              <tr>
                <th>Batch</th>
                <th>Course</th>
                <th>Avg. Score</th>
                <th>Attendance</th>
              </tr>
            </thead>
            <tbody id="batchPerfBody"></tbody>
          </table>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-regular fa-lightbulb"></i> Key Insights</div>
          </div>
          <div class="insight-list" id="insightsBox"></div>
          <button class="btn-support" id="supportBtn" onclick="openSupportModal()">
            <i class="fa-solid fa-users"></i> View Students Needing Support (28) &gt;
          </button>
        </div>
      </div>

    </div>
  </main>

  <!-- SUPPORT STUDENTS MODAL -->
  <div class="modal-backdrop" id="supportModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Students Needing Support (&lt;60%)</h3>
        <button class="modal-close" onclick="closeModal('supportModal')">&times;</button>
      </div>
      <p style="font-size:12.5px;color:var(--text-muted);line-height:1.45;">
        28 learners across DA-06, DS-04, DM-08, and FS-03 scored below 60% or dropped below 75% progress. Mentor check-ins and remedial labs can be scheduled from Student Reports.
      </p>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="tab-btn" onclick="closeModal('supportModal')">Close</button>
        <button class="btn-primary" onclick="window.location.href='admin-attendance-student-reports.html'">Open Student Reports</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let analyticsData = null;
    let trendChart = null;
    let donutChart = null;
    let distChart = null;
    let searchTerm = '';

    function switchTopTab(btn) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      showToast('Switched view: ' + btn.textContent.trim());
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderTables();
    }

    function applyFilters() {
      renderTables();
      showToast('Applied batch & course filters');
    }

    function renderTables() {
      if (!analyticsData) return;
      const cf = document.getElementById('courseFilter').value;
      const bf = document.getElementById('batchFilter').value;

      const courses = (analyticsData.coursePerformance || []).filter(c => {
        if (cf !== 'All' && c.course !== cf) return false;
        if (searchTerm && !c.course.toLowerCase().includes(searchTerm)) return false;
        return true;
      });
      document.getElementById('coursePerfBody').innerHTML = courses.map(c => `
        <tr>
          <td>
            <div class="c-cell">
              <span class="c-ico" style="background:${c.iconBg};color:${c.iconColor};"><i class="fa-solid ${c.iconClass}"></i></span>
              <span>${c.course}</span>
            </div>
          </td>
          <td>${c.students}</td>
          <td>${c.avgScore}%</td>
          <td>
            <div class="bar-wrap">
              <div class="bar-track"><div class="bar-fill" style="width:${c.progress}%;"></div></div>
              <span>${c.progress}%</span>
            </div>
          </td>
        </tr>
      `).join('');

      const batches = (analyticsData.topBatches || []).filter(b => {
        if (bf !== 'All' && b.batch !== bf) return false;
        if (cf !== 'All' && !b.course.toLowerCase().includes(cf.split(' ')[0].toLowerCase())) return false;
        if (searchTerm && !`${b.batch} ${b.course}`.toLowerCase().includes(searchTerm)) return false;
        return true;
      });
      document.getElementById('batchPerfBody').innerHTML = batches.map(b => {
        const rkCls = b.rank === 1 ? 'rk-1' : (b.rank === 2 ? 'rk-2' : (b.rank === 3 ? 'rk-3' : 'rk-n'));
        return `
          <tr>
            <td><span class="rank-badge ${rkCls}">${b.rank}</span> <strong>${b.batch}</strong></td>
            <td>${b.course}</td>
            <td>${b.avgScore}%</td>
            <td><span class="att-pill">${b.attendance}%</span></td>
          </tr>
        `;
      }).join('');
    }

    function renderCharts(d) {
      // 1. Multi-line Trend
      const ctxT = document.getElementById('perfTrendChart').getContext('2d');
      if (trendChart) trendChart.destroy();
      const tr = d.trend;
      trendChart = new Chart(ctxT, {
        type: 'line',
        data: {
          labels: tr.labels,
          datasets: [
            { label: 'Assessment Score', data: tr.assessmentScores, borderColor: '#2563EB', backgroundColor: '#2563EB', tension: 0.3, pointRadius: 3, borderWidth: 2 },
            { label: 'Course Progress', data: tr.courseProgress, borderColor: '#8B5CF6', backgroundColor: 'rgba(139, 92, 246, 0.14)', fill: true, tension: 0.3, pointRadius: 3, borderWidth: 2 },
            { label: 'Attendance', data: tr.attendance, borderColor: '#22C55E', backgroundColor: '#22C55E', tension: 0.3, pointRadius: 3, borderWidth: 2 }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: 'top', align: 'end', labels: { boxWidth: 8, usePointStyle: true, font: { size: 10, weight: '700' } } } },
          scales: {
            y: { min: 50, max: 100, ticks: { callback: v => v + '%', font: { size: 9.5 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { maxTicksLimit: 8, font: { size: 9.5 } }, grid: { display: false } }
          }
        }
      });

      // 2. Donut
      const ctxD = document.getElementById('perfDonutChart').getContext('2d');
      if (donutChart) donutChart.destroy();
      const ob = d.overallBreakdown || [];
      donutChart = new Chart(ctxD, {
        type: 'doughnut',
        data: {
          labels: ob.map(x => x.label),
          datasets: [{ data: ob.map(x => x.pct), backgroundColor: ob.map(x => x.color), borderWidth: 0 }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '70%', plugins: { legend: { display: false } } }
      });
      document.getElementById('ovPerfPct').textContent = `${d.kpis.avgPerformance}%`;
      document.getElementById('ovLegendBox').innerHTML = ob.map(x => `
        <div class="leg-row">
          <span class="leg-lbl"><span class="leg-dot" style="background:${x.color};"></span> ${x.label}</span>
          <span class="leg-val">${x.pct}%</span>
        </div>
      `).join('');

      // 3. Distribution Bar Chart
      const ctxB = document.getElementById('perfDistChart').getContext('2d');
      if (distChart) distChart.destroy();
      const dist = d.distribution || [];
      distChart = new Chart(ctxB, {
        type: 'bar',
        data: {
          labels: dist.map(x => `${x.bucket}\n${x.sublabel}`),
          datasets: [{
            data: dist.map(x => x.pct),
            backgroundColor: dist.map(x => x.color),
            borderRadius: 6,
            barPercentage: 0.65
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { beginAtZero: true, max: 45, ticks: { callback: v => v + '%', font: { size: 9.5 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { font: { size: 9.5 } }, grid: { display: false } }
          }
        }
      });
    }

    function openSupportModal() { document.getElementById('supportModal').classList.add('open'); }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function exportPerformanceCSV() {
      if (!analyticsData) return;
      const rows = [
        'Course,Students,Avg Score %,Progress %',
        ...(analyticsData.coursePerformance || []).map(c => `"${c.course}",${c.students},${c.avgScore}%,${c.progress}%`)
      ].join('\\n');
      const blob = new Blob([rows], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'edurup-performance-analytics.csv';
      a.click();
      showToast('Exported Performance Analytics CSV');
    }

    function loadPerformanceAnalytics() {
      fetch('/api/admin/reports/performance-analytics')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.data) {
            analyticsData = res.data;
            const k = res.data.kpis;
            document.getElementById('kStudents').textContent = k.totalStudents;
            document.getElementById('kPerf').textContent = `${k.avgPerformance}%`;
            document.getElementById('kPerfDelta').textContent = `^ ${k.performanceDelta}`;
            document.getElementById('kAtt').textContent = `${k.avgAttendance}%`;
            document.getElementById('kAttDelta').textContent = `^ ${k.attendanceDelta}`;
            document.getElementById('kProg').textContent = `${k.avgCourseProgress}%`;
            document.getElementById('kProgDelta').textContent = `^ ${k.progressDelta}`;
            document.getElementById('kAssess').textContent = `${k.avgAssessmentScore}%`;
            document.getElementById('kAssessDelta').textContent = `^ ${k.assessmentDelta}`;
            document.getElementById('kComp').textContent = `${k.courseCompletion}%`;

            document.getElementById('insightsBox').innerHTML = (res.data.insights || []).map(txt => `
              <div class="insight-item">
                <span class="insight-ico"><i class="fa-solid fa-check"></i></span>
                <span>${txt}</span>
              </div>
            `).join('');
            document.getElementById('supportBtn').innerHTML = `<i class="fa-solid fa-users"></i> View Students Needing Support (${res.data.supportCount || 28}) &gt;`;

            renderCharts(res.data);
            renderTables();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadPerformanceAnalytics);
  </script>
</body>
</html>
"""

for fname in [
    'admin-performance-analytics.html',
    'admin-reports-performance.html',
    'performance-analytics.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-performance-analytics.html and aliases successfully!")
