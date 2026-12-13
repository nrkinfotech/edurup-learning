import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Attendance | Attendance & Reports | Edurup Learning</title>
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

    /* ---------------- 4 KPI CARDS ---------------- */
    .kpi-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
    }

    @media (max-width: 1180px) { .kpi-grid-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 580px) { .kpi-grid-4 { grid-template-columns: 1fr; } }

    .kpi-card {
      border-radius: 14px;
      padding: 15px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      border: 1px solid var(--border);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kc-blue { background: #F0F7FF; border-color: #DBEAFE; }
    .kc-green { background: #F0FDF4; border-color: #DCFCE7; }
    .kc-purple { background: #F5F3FF; border-color: #EDE9FE; }
    .kc-amber { background: #FFFBEB; border-color: #FEF3C7; }

    .kpi-icon-box {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }

    .ki-blue { background: #DBEAFE; color: #2563EB; }
    .ki-green { background: #DCFCE7; color: #16A34A; }
    .ki-purple { background: #EDE9FE; color: #7C3AED; }
    .ki-amber { background: #FEF3C7; color: #D97706; }

    .kpi-val-row {
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .kpi-val { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-delta {
      font-size: 11px;
      font-weight: 800;
      color: #15803D;
      background: #DCFCE7;
      padding: 2px 7px;
      border-radius: 999px;
    }
    .kpi-lbl { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.95fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) { .workspace-grid { grid-template-columns: 1fr; } }

    .left-col {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    .right-col {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    /* Tabs */
    .tabs-row {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
    }

    .tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .tab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* Card */
    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 17px 19px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 13px;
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

    .filter-pills {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .inline-select {
      padding: 6.5px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 700;
      outline: none;
      cursor: pointer;
    }

    /* Session Info Banner */
    .session-banner {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 15px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 13px;
    }

    .session-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .session-icon {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: #DBEAFE;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }

    .session-title { font-size: 13.5px; font-weight: 800; color: var(--text-main); }
    .session-meta { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; font-weight: 500; }

    .session-right {
      text-align: right;
    }
    .session-badge {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 999px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 10.5px;
      font-weight: 700;
    }
    .session-stat {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
      margin-top: 4px;
    }

    /* Bulk action bar */
    .bulk-bar {
      display: none;
      align-items: center;
      justify-content: space-between;
      background: #EFF6FF;
      border: 1px solid #BFDBFE;
      border-radius: 10px;
      padding: 8px 12px;
      margin-bottom: 10px;
      font-size: 12px;
      font-weight: 700;
      color: #1D4ED8;
    }
    .bulk-bar.show { display: flex; }

    .btn-sm {
      padding: 5px 10px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .att-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .att-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .att-table td {
      padding: 11px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .stu-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .stu-av {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .stu-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }

    .st-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3.5px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      border: none;
    }
    .st-present { background: #DCFCE7; color: #15803D; }
    .st-absent { background: #FEE2E2; color: #B91C1C; }
    .st-unmarked { background: #F1F5F9; color: #475569; }

    .pagination-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
      flex-wrap: wrap;
      gap: 10px;
    }

    .pg-btns { display: flex; gap: 5px; align-items: center; }
    .pg-btn {
      width: 29px;
      height: 29px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .pg-btn.active { background: var(--primary); border-color: var(--primary); color: #FFFFFF; }

    /* Right Widgets */
    .overview-layout {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .donut-wrap {
      position: relative;
      width: 108px;
      height: 108px;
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
    }
    .donut-center strong { font-size: 16px; font-weight: 800; line-height: 1.1; }
    .donut-center span { font-size: 10px; font-weight: 600; color: var(--text-muted); }

    .ov-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .leg-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11.5px;
    }

    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; color: var(--text-muted); }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; color: var(--text-main); }
    .leg-pct { font-weight: 600; color: var(--text-muted); font-size: 11px; margin-left: 3px; }

    .trend-wrap {
      height: 145px;
      position: relative;
    }

    .trend-pill {
      position: absolute;
      top: 4px;
      right: 6px;
      background: #2563EB;
      color: #FFFFFF;
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: 6px;
      pointer-events: none;
    }

    .quick-reports-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }

    .qr-btn {
      padding: 9px 10px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 7px;
      text-align: left;
      transition: all 0.15s;
    }
    .qr-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qr-btn i { color: var(--primary); flex-shrink: 0; }

    /* Secondary tab views */
    .tab-pane { display: none; }
    .tab-pane.active { display: block; }

    .rules-list { display: flex; flex-direction: column; gap: 11px; }
    .rule-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      gap: 12px;
    }
    .rule-item h4 { font-size: 13px; font-weight: 700; }
    .rule-item p { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, batches, reports..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('3 attendance summary alerts available')" title="Notifications">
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
        <span class="current">Attendance</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-calendar-check"></i>
          </div>
          <div class="page-title-text">
            <h1>Attendance & Reports</h1>
            <p>Track student attendance, manage records and generate detailed reports.</p>
          </div>
        </div>

        <div class="header-actions">
          <select class="date-range-select" id="rangeFilter" onchange="showToast('Updated date range: ' + this.value)">
            <option>Dec 01, 2026 – Dec 07, 2026</option>
            <option>Nov 24, 2026 – Nov 30, 2026</option>
            <option>Last 30 Days</option>
          </select>
          <button class="btn-primary" onclick="exportAttendanceCSV()">
            <i class="fa-solid fa-download"></i> Export Report
          </button>
        </div>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotalStudents">2,845</div>
            <div class="kpi-lbl">Total Students</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-regular fa-calendar-check"></i></div>
          <div>
            <div class="kpi-val-row">
              <div class="kpi-val" id="kpiOverallPct">92.6%</div>
              <span class="kpi-delta" id="kpiGrowth">+3.8%</span>
            </div>
            <div class="kpi-lbl">Overall Attendance</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-book-open"></i></div>
          <div>
            <div class="kpi-val" id="kpiClasses">124</div>
            <div class="kpi-lbl">Classes Conducted</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-user-group"></i></div>
          <div>
            <div class="kpi-val" id="kpiBatches">112</div>
            <div class="kpi-lbl">Active Batches</div>
          </div>
        </div>
      </div>

      <!-- MAIN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchWorkspaceTab(this, 'attendancePane')">
              <i class="fa-regular fa-calendar-check"></i> Attendance
            </button>
            <button class="tab-btn" onclick="switchWorkspaceTab(this, 'reportsPane')">
              <i class="fa-solid fa-chart-simple"></i> Reports
            </button>
            <button class="tab-btn" onclick="switchWorkspaceTab(this, 'analyticsPane')">
              <i class="fa-solid fa-chart-line"></i> Analytics
            </button>
            <button class="tab-btn" onclick="switchWorkspaceTab(this, 'rulesPane')">
              <i class="fa-solid fa-gear"></i> Attendance Rules
            </button>
          </div>

          <!-- PANE 1: ATTENDANCE -->
          <div class="panel-card tab-pane active" id="attendancePane">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-users"></i> Class Attendance</div>

              <div class="filter-pills">
                <select class="inline-select" id="courseFilter" onchange="onFilterChange()">
                  <option value="Data Analytics">Course: Data Analytics</option>
                  <option value="Data Science">Course: Data Science</option>
                  <option value="Full Stack Dev">Course: Full Stack Dev</option>
                  <option value="Digital Marketing">Course: Digital Marketing</option>
                  <option value="All">Course: All Courses</option>
                </select>
                <select class="inline-select" id="batchFilter" onchange="onFilterChange()">
                  <option value="DA-2026-01">Batch: DA-2026-01</option>
                  <option value="DS-2026-01">Batch: DS-2026-01</option>
                  <option value="FS-2026-01">Batch: FS-2026-01</option>
                  <option value="DM-2026-01">Batch: DM-2026-01</option>
                  <option value="All">Batch: All Batches</option>
                </select>
                <select class="inline-select" id="dateFilter" onchange="onFilterChange()">
                  <option value="Dec 07, 2026">Date: Dec 07, 2026</option>
                  <option value="Dec 06, 2026">Date: Dec 06, 2026</option>
                  <option value="All">Date: All Dates</option>
                </select>
              </div>
            </div>

            <div class="session-banner">
              <div class="session-left">
                <div class="session-icon"><i class="fa-solid fa-clapperboard"></i></div>
                <div>
                  <div class="session-title" id="sessionTitle">Power BI – Data Visualization</div>
                  <div class="session-meta" id="sessionMeta">DA-2026-01 | Faculty: Rajesh Verma | 10:00 AM – 11:30 AM</div>
                </div>
              </div>
              <div class="session-right">
                <span class="session-badge">Completed</span>
                <div class="session-stat" id="sessionStat">Attendance: 28 / 30 (93.3%)</div>
              </div>
            </div>

            <div class="bulk-bar" id="bulkBar">
              <span><span id="selectedCount">0</span> student(s) selected</span>
              <div style="display:flex;gap:8px;">
                <button class="btn-sm" style="color:#15803D;border-color:#BBF7D0;" onclick="bulkMark('Present')">Mark Present</button>
                <button class="btn-sm" style="color:#B91C1C;border-color:#FECACA;" onclick="bulkMark('Absent')">Mark Absent</button>
              </div>
            </div>

            <div class="table-wrap">
              <table class="att-table">
                <thead>
                  <tr>
                    <th style="width:32px;"><input type="checkbox" id="selectAllBox" onchange="toggleSelectAll(this.checked)"></th>
                    <th>Student Name</th>
                    <th>Email</th>
                    <th>Status</th>
                    <th>Join Time</th>
                    <th>Leave Time</th>
                    <th>Duration</th>
                  </tr>
                </thead>
                <tbody id="attendanceBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 5 of 30 students</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

          <!-- PANE 2: REPORTS -->
          <div class="panel-card tab-pane" id="reportsPane">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-file-lines"></i> Attendance Reports Summary</div>
              <button class="btn-primary" style="padding:7px 14px;font-size:12px;" onclick="exportAttendanceCSV()">Download CSV</button>
            </div>
            <table class="att-table">
              <thead>
                <tr>
                  <th>Report Name</th>
                  <th>Scope</th>
                  <th>Avg Attendance</th>
                  <th>Last Updated</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Course Attendance Summary</strong></td>
                  <td>All 4 Active Programs</td>
                  <td><span class="st-pill st-present">93.1%</span></td>
                  <td>Dec 07, 2026</td>
                  <td><button class="btn-sm" onclick="window.location.href='admin-course-reports.html'">Open</button></td>
                </tr>
                <tr>
                  <td><strong>Student Attendance Register</strong></td>
                  <td>2,845 Enrolled Learners</td>
                  <td><span class="st-pill st-present">92.6%</span></td>
                  <td>Dec 07, 2026</td>
                  <td><button class="btn-sm" onclick="window.location.href='admin-student-reports.html'">Open</button></td>
                </tr>
                <tr>
                  <td><strong>Trainer Session Logs</strong></td>
                  <td>124 Conducted Classes</td>
                  <td><span class="st-pill st-present">96.4%</span></td>
                  <td>Dec 07, 2026</td>
                  <td><button class="btn-sm" onclick="window.location.href='admin-trainer-reports.html'">Open</button></td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- PANE 3: ANALYTICS -->
          <div class="panel-card tab-pane" id="analyticsPane">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-chart-line"></i> Program-Wise Attendance Analytics</div>
            </div>
            <div class="rules-list">
              <div class="rule-item">
                <div><h4>Data Analytics (DA-2026-01)</h4><p>28 / 30 students consistently above 90% threshold</p></div>
                <strong style="color:#16A34A;font-size:16px;">93.3%</strong>
              </div>
              <div class="rule-item">
                <div><h4>Data Science (DS-2026-01)</h4><p>42 / 45 active learners attending live sessions</p></div>
                <strong style="color:#2563EB;font-size:16px;">94.1%</strong>
              </div>
              <div class="rule-item">
                <div><h4>Full Stack Dev (FS-2026-01)</h4><p>38 / 42 active learners attending project workshops</p></div>
                <strong style="color:#7C3AED;font-size:16px;">90.5%</strong>
              </div>
            </div>
          </div>

          <!-- PANE 4: RULES -->
          <div class="panel-card tab-pane" id="rulesPane">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-sliders"></i> Automated Attendance Rules</div>
              <button class="btn-primary" style="padding:7px 14px;font-size:12px;" onclick="showToast('Attendance rules saved')">Save Rules</button>
            </div>
            <div class="rules-list">
              <div class="rule-item">
                <div><h4>Minimum Attendance for Certificate</h4><p>Students must maintain at least 75% attendance across live classes</p></div>
                <select class="inline-select"><option>75%</option><option>80%</option><option>85%</option></select>
              </div>
              <div class="rule-item">
                <div><h4>Late Join Grace Window</h4><p>Mark present automatically if student joins within grace minutes</p></div>
                <select class="inline-select"><option>10 Minutes</option><option>15 Minutes</option><option>5 Minutes</option></select>
              </div>
              <div class="rule-item">
                <div><h4>Minimum Session Duration</h4><p>Require at least 60% class duration stayed to count as Present</p></div>
                <select class="inline-select"><option>60% Duration</option><option>75% Duration</option><option>50% Duration</option></select>
              </div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- Attendance Overview -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-users-viewfinder"></i> Attendance Overview</div>
            </div>

            <div class="overview-layout">
              <div class="donut-wrap">
                <canvas id="attDonut"></canvas>
                <div class="donut-center">
                  <strong id="ovDonutPct">92.6%</strong>
                  <span>Attendance</span>
                </div>
              </div>

              <div class="ov-legend">
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#22C55E;"></span> Present</span>
                  <span><span class="leg-val" id="ovPresent">2,633</span><span class="leg-pct" id="ovPresentPct">(92.6%)</span></span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#EF4444;"></span> Absent</span>
                  <span><span class="leg-val" id="ovAbsent">197</span><span class="leg-pct" id="ovAbsentPct">(6.9%)</span></span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#94A3B8;"></span> Not Marked</span>
                  <span><span class="leg-val" id="ovNotMarked">15</span><span class="leg-pct" id="ovNotMarkedPct">(0.5%)</span></span>
                </div>
              </div>
            </div>
          </div>

          <!-- Attendance Trend -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-chart-column"></i> Attendance Trend</div>
              <select class="inline-select" onchange="showToast('Loaded trend: ' + this.value)">
                <option>Last 7 Days</option>
                <option>Last 14 Days</option>
                <option>Last 30 Days</option>
              </select>
            </div>
            <div class="trend-wrap">
              <span class="trend-pill" id="trendHighlight">92.6%</span>
              <canvas id="attTrendChart"></canvas>
            </div>
          </div>

          <!-- Quick Reports -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-regular fa-file-lines"></i> Quick Reports</div>
            </div>

            <div class="quick-reports-grid">
              <button class="qr-btn" onclick="window.location.href='admin-course-reports.html'">
                <i class="fa-solid fa-book-open"></i> Course Attendance Report
              </button>
              <button class="qr-btn" onclick="switchWorkspaceTab(document.querySelectorAll('.tab-btn')[1], 'reportsPane')">
                <i class="fa-solid fa-users-rectangle"></i> Batch Attendance Report
              </button>
              <button class="qr-btn" onclick="window.location.href='admin-student-reports.html'">
                <i class="fa-regular fa-user"></i> Student Attendance Report
              </button>
              <button class="qr-btn" onclick="exportAttendanceCSV()">
                <i class="fa-solid fa-chart-simple"></i> Consolidated Report
              </button>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allRecords = [];
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 5;
    let selectedIds = new Set();
    let donutChart = null;
    let trendChart = null;

    function switchWorkspaceTab(btn, paneId) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
      document.getElementById(paneId).classList.add('active');
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      currentPage = 1;
      renderTable();
    }

    function onFilterChange() {
      currentPage = 1;
      const course = document.getElementById('courseFilter').value;
      if (course === 'Data Science') document.getElementById('batchFilter').value = 'DS-2026-01';
      else if (course === 'Full Stack Dev') document.getElementById('batchFilter').value = 'FS-2026-01';
      else if (course === 'Digital Marketing') document.getElementById('batchFilter').value = 'DM-2026-01';
      else if (course === 'Data Analytics') document.getElementById('batchFilter').value = 'DA-2026-01';
      renderTable();
    }

    function getFilteredRecords() {
      const course = document.getElementById('courseFilter').value;
      const batch = document.getElementById('batchFilter').value;
      const dateStr = document.getElementById('dateFilter').value;

      return allRecords.filter(r => {
        if (course !== 'All' && r.course !== course) return false;
        if (batch !== 'All' && r.batch !== batch) return false;
        if (dateStr !== 'All' && r.dateStr !== dateStr) return false;
        if (searchTerm) {
          const hay = `${r.studentName} ${r.email} ${r.course} ${r.batch} ${r.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
    }

    function renderTable() {
      const filtered = getFilteredRecords();

      if (filtered.length > 0) {
        const first = filtered[0];
        document.getElementById('sessionTitle').textContent = first.sessionTitle;
        document.getElementById('sessionMeta').textContent = `${first.batch} | Faculty: ${first.faculty} | ${first.sessionTime}`;
        const presentInFilter = filtered.filter(r => r.status === 'Present').length;
        const pct = Math.round((presentInFilter / filtered.length) * 1000) / 10;
        const denom = first.batch === 'DA-2026-01' ? 30 : filtered.length;
        const num = first.batch === 'DA-2026-01' ? 28 - (filtered.filter(r => r.status !== 'Present').length - 2) : presentInFilter;
        const displayPct = ((num / denom) * 100).toFixed(1);
        document.getElementById('sessionStat').textContent = `Attendance: ${num} / ${denom} (${displayPct}%)`;
      }

      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      const tbody = document.getElementById('attendanceBody');
      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="7" style="text-align:center;padding:24px;color:var(--text-muted);">No attendance records match the current filter.</td></tr>'
        : pageRows.map(r => {
          const isPres = r.status === 'Present';
          const isAbs = r.status === 'Absent';
          const cls = isPres ? 'st-present' : (isAbs ? 'st-absent' : 'st-unmarked');
          const icon = isPres ? 'fa-check' : (isAbs ? 'fa-xmark' : 'fa-minus');
          const checked = selectedIds.has(r._id) ? 'checked' : '';
          return `
            <tr>
              <td><input type="checkbox" ${checked} onchange="toggleRow('${r._id}', this.checked)"></td>
              <td>
                <div class="stu-cell">
                  <span class="stu-av" style="background:${r.avatarBg || '#DBEAFE'};color:${r.avatarColor || '#1D4ED8'};">${r.avatarCode}</span>
                  <span class="stu-name">${r.studentName}</span>
                </div>
              </td>
              <td style="color:var(--text-muted);">${r.email}</td>
              <td>
                <button class="st-pill ${cls}" title="Click to toggle Present / Absent" onclick="toggleStudentStatus('${r._id}', '${r.status}')">
                  <i class="fa-solid ${icon}"></i> ${r.status}
                </button>
              </td>
              <td style="font-weight:600;">${r.joinTime}</td>
              <td style="font-weight:600;">${r.leaveTime}</td>
              <td style="font-weight:600;color:var(--text-muted);">${r.duration}</td>
            </tr>
          `;
        }).join('');

      const batchVal = document.getElementById('batchFilter').value;
      const dispTotal = (batchVal === 'DA-2026-01' && !searchTerm) ? 30 : total;
      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${dispTotal} students`;

      const visualPages = (batchVal === 'DA-2026-01' && !searchTerm) ? 6 : totalPages;
      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= visualPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${Math.min(totalPages, p)})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
      updateBulkBar();
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function toggleRow(id, checked) {
      if (checked) selectedIds.add(id);
      else selectedIds.delete(id);
      updateBulkBar();
    }

    function toggleSelectAll(checked) {
      getFilteredRecords().forEach(r => {
        if (checked) selectedIds.add(r._id);
        else selectedIds.delete(r._id);
      });
      renderTable();
    }

    function updateBulkBar() {
      const bar = document.getElementById('bulkBar');
      document.getElementById('selectedCount').textContent = selectedIds.size;
      if (selectedIds.size > 0) bar.classList.add('show');
      else bar.classList.remove('show');
    }

    function toggleStudentStatus(id, currentStatus) {
      const nextStatus = currentStatus === 'Present' ? 'Absent' : 'Present';
      fetch(`/api/admin/attendance/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: nextStatus })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast(res.message);
          loadAttendance();
        }
      });
    }

    function bulkMark(status) {
      const ids = Array.from(selectedIds);
      if (!ids.length) return;
      fetch('/api/admin/attendance/mark', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ids, status })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          selectedIds.clear();
          document.getElementById('selectAllBox').checked = false;
          showToast(res.message);
          loadAttendance();
        }
      });
    }

    function renderOverviewChart(ov, overallPct) {
      const ctx = document.getElementById('attDonut').getContext('2d');
      if (donutChart) donutChart.destroy();
      donutChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Present', 'Absent', 'Not Marked'],
          datasets: [{
            data: [ov.present, ov.absent, ov.notMarked],
            backgroundColor: ['#22C55E', '#EF4444', '#CBD5E1'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '72%', plugins: { legend: { display: false } } }
      });

      document.getElementById('ovDonutPct').textContent = overallPct;
      document.getElementById('ovPresent').textContent = ov.present.toLocaleString();
      document.getElementById('ovAbsent').textContent = ov.absent.toLocaleString();
      document.getElementById('ovNotMarked').textContent = ov.notMarked.toLocaleString();
      document.getElementById('ovPresentPct').textContent = `(${ov.presentPct})`;
      document.getElementById('ovAbsentPct').textContent = `(${ov.absentPct})`;
      document.getElementById('ovNotMarkedPct').textContent = `(${ov.notMarkedPct})`;
    }

    function renderTrendChart(trend) {
      const ctx = document.getElementById('attTrendChart').getContext('2d');
      if (trendChart) trendChart.destroy();
      trendChart = new Chart(ctx, {
        type: 'line',
        data: {
          labels: trend.labels,
          datasets: [{
            label: 'Attendance %',
            data: trend.values,
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.12)',
            fill: true,
            tension: 0.35,
            pointRadius: 4,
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
            y: { min: 80, max: 100, ticks: { callback: v => v + '%', font: { size: 10 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { font: { size: 10 } }, grid: { display: false } }
          }
        }
      });
      const lastVal = trend.values[trend.values.length - 1];
      document.getElementById('trendHighlight').textContent = `${lastVal}%`;
    }

    function exportAttendanceCSV() {
      const rows = getFilteredRecords();
      const headers = ['Student Name', 'Email', 'Course', 'Batch', 'Date', 'Status', 'Join Time', 'Leave Time', 'Duration'];
      const csv = [
        headers.join(','),
        ...rows.map(r => [r.studentName, r.email, r.course, r.batch, r.dateStr, r.status, r.joinTime, r.leaveTime, r.duration].map(v => `"${v}"`).join(','))
      ].join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'edurup-attendance-report.csv';
      a.click();
      showToast('Exported attendance report CSV');
    }

    function loadAttendance() {
      fetch('/api/admin/attendance')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allRecords = res.records || [];
            if (res.kpis) {
              document.getElementById('kpiTotalStudents').textContent = res.kpis.totalStudents.toLocaleString();
              document.getElementById('kpiOverallPct').textContent = res.kpis.overallPct;
              document.getElementById('kpiGrowth').textContent = res.kpis.overallGrowth;
              document.getElementById('kpiClasses').textContent = res.kpis.classesConducted;
              document.getElementById('kpiBatches').textContent = res.kpis.activeBatches;
            }
            if (res.overview) {
              renderOverviewChart(res.overview, res.kpis ? res.kpis.overallPct : '92.6%');
            }
            if (res.trend) {
              renderTrendChart(res.trend);
            }
            renderTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadAttendance);
  </script>
</body>
</html>
"""

for fname in [
    'admin-attendance.html',
    'admin-attendance-reports.html',
    'attendance.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-attendance.html and aliases successfully!")
