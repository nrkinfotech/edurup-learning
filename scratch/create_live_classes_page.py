import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Live Classes | Learning Management | Edurup Learning</title>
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

    .title-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .date-range-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
    }

    .date-range-pill select {
      border: none;
      background: transparent;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
      outline: none;
      cursor: pointer;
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
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-left {
      display: flex;
      align-items: center;
      gap: 14px;
    }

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

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-orange { background: #FFEDD5; color: #EA580C; }

    .kpi-val { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    .kpi-delta {
      padding: 3px 8px;
      border-radius: 7px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11px;
      font-weight: 700;
    }

    .live-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #16A34A;
      box-shadow: 0 0 0 4px #DCFCE7;
    }

    /* ---------------- MAIN 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.85fr 1fr;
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

    /* Status Tabs */
    .status-tabs {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
    }

    .st-tab {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 16px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .st-tab.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* Panel Card */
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

    .table-tools {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .mini-search {
      position: relative;
      width: 210px;
    }

    .mini-search i {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .mini-search input {
      width: 100%;
      padding: 7px 10px 7px 30px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    .btn-filter {
      padding: 7px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    /* Classes Table */
    .table-wrap { overflow-x: auto; }
    .lc-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .lc-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .lc-table td {
      padding: 12px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .date-cell {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .day-blk strong { display: block; font-size: 12px; font-weight: 800; color: var(--text-main); }
    .day-blk span { font-size: 11.5px; color: var(--text-muted); font-weight: 600; }

    .time-blk {
      display: flex;
      align-items: flex-start;
      gap: 6px;
      font-size: 12px;
      color: var(--text-main);
      font-weight: 600;
    }
    .time-blk small { display: block; color: var(--text-muted); font-weight: 500; font-size: 11px; }

    .course-cell {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .c-badge-icon {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      background: #EFF6FF;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }

    .batch-pill {
      padding: 4px 10px;
      border-radius: 7px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 11px;
      font-weight: 700;
    }

    .faculty-cell {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 600;
    }

    .fac-avatar {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: linear-gradient(135deg, #60A5FA, #2563EB);
      color: #FFFFFF;
      font-size: 10.5px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .mode-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      font-weight: 600;
    }

    .btn-view-row {
      padding: 5px 12px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-view-row:hover { background: #EFF6FF; color: var(--primary); border-color: #BFDBFE; }

    /* Class Calendar 7-day Strip */
    .cal-grid-7 {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 8px;
    }

    @media (max-width: 720px) { .cal-grid-7 { grid-template-columns: repeat(4, 1fr); } }

    .cal-day-card {
      border: 1px solid var(--border-light);
      background: #FAFBFD;
      border-radius: 10px;
      padding: 10px 6px;
      text-align: center;
      cursor: pointer;
      transition: all 0.15s;
    }

    .cal-day-card.active {
      background: #EFF6FF;
      border-color: #93C5FD;
    }

    .cal-dow { font-size: 11px; color: var(--text-muted); font-weight: 600; }
    .cal-num { font-size: 16px; font-weight: 800; color: var(--text-main); margin: 2px 0 0; }
    .cal-mon { font-size: 10.5px; color: var(--text-muted); font-weight: 600; }
    .cal-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      margin: 6px auto 0;
    }

    /* Quick Actions */
    .qa-stack {
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .qa-btn {
      width: 100%;
      padding: 10px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 9px;
      transition: all 0.15s;
    }

    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn i { color: var(--primary); }

    /* Live Class Status Donut */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 18px;
    }

    .donut-box {
      position: relative;
      width: 114px;
      height: 114px;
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

    .donut-center strong { font-size: 18px; font-weight: 800; color: var(--text-main); line-height: 1.1; }
    .donut-center span { font-size: 10.5px; font-weight: 600; color: var(--text-muted); }

    .donut-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .leg-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12.5px;
    }

    .leg-lbl { display: flex; align-items: center; gap: 8px; color: var(--text-muted); font-weight: 600; }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; color: var(--text-main); }

    /* Promo Banner Card */
    .promo-card {
      background: linear-gradient(135deg, #2563EB, #1D4ED8);
      border-radius: 14px;
      padding: 18px;
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 8px 20px rgba(37, 99, 235, 0.25);
    }

    .promo-card h3 { font-size: 16px; font-weight: 800; line-height: 1.25; margin-bottom: 5px; }
    .promo-card p { font-size: 11.5px; opacity: 0.9; line-height: 1.4; margin-bottom: 12px; }

    .btn-promo {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.5);
      background: rgba(255, 255, 255, 0.15);
      color: #FFFFFF;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .promo-graphic {
      width: 66px;
      height: 66px;
      border-radius: 14px;
      background: rgba(255, 255, 255, 0.16);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 28px;
      flex-shrink: 0;
    }

    /* Modals */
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
      max-width: 500px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 10px;
    }
    .modal-head h3 { font-size: 16px; font-weight: 800; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }

    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, or anything..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('12 upcoming live classes scheduled this week')" title="Notifications">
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
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i></a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-courses.html">Learning Management</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Live Classes</span>
      </div>

      <!-- HEADER BAR -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-tower-broadcast"></i>
          </div>
          <div class="page-title-text">
            <h1>Live Classes</h1>
            <p>Schedule, manage and monitor live classes across all courses</p>
          </div>
        </div>

        <div class="title-actions">
          <div class="date-range-pill">
            <i class="fa-regular fa-calendar" style="color:var(--text-muted);"></i>
            <select onchange="showToast('Week selected: ' + this.value)">
              <option>Mon, 01 Dec 2026 - Sun, 07 Dec 2026</option>
              <option>Mon, 08 Dec 2026 - Sun, 14 Dec 2026</option>
              <option>All Upcoming Weeks</option>
            </select>
          </div>

          <button class="btn-primary" onclick="openScheduleModal()">
            <i class="fa-solid fa-plus"></i> Schedule Class
          </button>
        </div>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card">
          <div class="kpi-left">
            <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-video"></i></div>
            <div>
              <div class="kpi-val" id="kpiTotal">24</div>
              <div class="kpi-lbl">Total Classes</div>
            </div>
          </div>
          <span class="kpi-delta" id="kpiTotalDelta">+12%</span>
        </div>

        <div class="kpi-card">
          <div class="kpi-left">
            <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-circle-play"></i></div>
            <div>
              <div class="kpi-val" id="kpiOngoing">6</div>
              <div class="kpi-lbl">Ongoing Classes</div>
            </div>
          </div>
          <span class="live-dot"></span>
        </div>

        <div class="kpi-card">
          <div class="kpi-left">
            <div class="kpi-icon-box kpi-purple"><i class="fa-regular fa-calendar-check"></i></div>
            <div>
              <div class="kpi-val" id="kpiUpcoming">12</div>
              <div class="kpi-lbl">Upcoming Classes</div>
            </div>
          </div>
          <span class="kpi-delta" id="kpiUpcomingDelta">+8%</span>
        </div>

        <div class="kpi-card">
          <div class="kpi-left">
            <div class="kpi-icon-box kpi-orange"><i class="fa-solid fa-chart-column"></i></div>
            <div>
              <div class="kpi-val" id="kpiAttendance">98%</div>
              <div class="kpi-lbl">Attendance Rate</div>
            </div>
          </div>
          <span class="kpi-delta" id="kpiAttendanceDelta">+2%</span>
        </div>
      </div>

      <!-- MAIN 2-COL WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <!-- TABS -->
          <div class="status-tabs">
            <button class="st-tab active" onclick="switchTab(this, 'Upcoming')">
              <i class="fa-regular fa-calendar"></i> Upcoming (<span id="cntUpcoming">12</span>)
            </button>
            <button class="st-tab" onclick="switchTab(this, 'Ongoing')">
              <i class="fa-solid fa-tower-broadcast"></i> Ongoing (<span id="cntOngoing">6</span>)
            </button>
            <button class="st-tab" onclick="switchTab(this, 'Past')">
              <i class="fa-regular fa-clock"></i> Past Classes (<span id="cntPast">45</span>)
            </button>
            <button class="st-tab" onclick="switchTab(this, 'Recording')">
              <i class="fa-regular fa-circle-play"></i> Recordings (<span id="cntRecording">45</span>)
            </button>
          </div>

          <!-- TABLE CARD -->
          <div class="panel-card">
            <div class="card-head">
              <div class="card-title">
                <i class="fa-regular fa-calendar"></i> <span id="tableHeading">Upcoming Classes</span>
              </div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search classes..." onkeyup="onSearch(this.value)">
                </div>
                <button class="btn-filter" onclick="toggleModeFilter()">
                  <i class="fa-solid fa-filter"></i> <span id="modeFilterLabel">Filter</span>
                </button>
              </div>
            </div>

            <div class="table-wrap">
              <table class="lc-table">
                <thead>
                  <tr>
                    <th>Date & Time</th>
                    <th>Course</th>
                    <th>Batch</th>
                    <th>Faculty</th>
                    <th>Mode</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="classesTableBody"></tbody>
              </table>
            </div>
          </div>

          <!-- CLASS CALENDAR -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-regular fa-calendar-days"></i> Class Calendar</div>
              <button style="background:none;border:none;color:var(--primary);font-size:12px;font-weight:700;cursor:pointer;" onclick="selectedDay=''; renderTable()">
                View Full Calendar <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>

            <div class="cal-grid-7">
              <div class="cal-day-card active" onclick="selectCalDay(this, 'Dec 01')">
                <div class="cal-dow">Mon</div>
                <div class="cal-num">01</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#16A34A;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, 'Dec 02')">
                <div class="cal-dow">Tue</div>
                <div class="cal-num">02</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#2563EB;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, 'Dec 03')">
                <div class="cal-dow">Wed</div>
                <div class="cal-num">03</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#7C3AED;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, 'Dec 04')">
                <div class="cal-dow">Thu</div>
                <div class="cal-num">04</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#F59E0B;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, 'Dec 05')">
                <div class="cal-dow">Fri</div>
                <div class="cal-num">05</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#2563EB;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, 'Dec 06')">
                <div class="cal-dow">Sat</div>
                <div class="cal-num">06</div>
                <div class="cal-mon">Dec</div>
                <div class="cal-dot" style="background:#16A34A;"></div>
              </div>
              <div class="cal-day-card" onclick="selectCalDay(this, '')">
                <div class="cal-dow">Sun</div>
                <div class="cal-num">07</div>
                <div class="cal-mon">Dec</div>
              </div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- QUICK ACTIONS -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
            </div>

            <div class="qa-stack">
              <button class="qa-btn" onclick="openScheduleModal()">
                <i class="fa-regular fa-calendar-plus"></i> Schedule a Class
              </button>
              <button class="qa-btn" onclick="switchTab(document.querySelectorAll('.st-tab')[3], 'Recording')">
                <i class="fa-solid fa-cloud-arrow-up"></i> Upload Recording
              </button>
              <button class="qa-btn" onclick="showToast('Class notes attachment dialog opened')">
                <i class="fa-regular fa-file-lines"></i> Add Class Notes
              </button>
              <button class="qa-btn" onclick="window.location.href='admin-course-reports.html'">
                <i class="fa-solid fa-chart-column"></i> View Reports
              </button>
            </div>
          </div>

          <!-- LIVE CLASS STATUS -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-regular fa-circle-dot"></i> Live Class Status</div>
            </div>

            <div class="donut-layout">
              <div class="donut-box">
                <canvas id="liveStatusDonut"></canvas>
                <div class="donut-center">
                  <strong id="onTrackPct">76%</strong>
                  <span>On Track</span>
                </div>
              </div>

              <div class="donut-legend">
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#16A34A;"></span> On Time</span>
                  <span class="leg-val" id="legOnTime">18</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#F59E0B;"></span> Delayed</span>
                  <span class="leg-val" id="legDelayed">3</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#CBD5E1;"></span> Missed</span>
                  <span class="leg-val" id="legMissed">1</span>
                </div>
              </div>
            </div>
          </div>

          <!-- PROMO BANNER -->
          <div class="promo-card">
            <div>
              <h3>Live Learning Made Better</h3>
              <p>Engage with students through interactive live classes.</p>
              <button class="btn-promo" onclick="showToast('Live Classroom & Attendance Guide opened')">
                Learn More <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
            <div class="promo-graphic">
              <i class="fa-solid fa-graduation-cap"></i>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- SCHEDULE CLASS MODAL -->
  <div class="modal-backdrop" id="scheduleModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Schedule a Live Class</h3>
        <button class="modal-close" onclick="closeModal('scheduleModal')">&times;</button>
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Course *</label>
          <input type="text" id="mCourse" placeholder="e.g., Data Analytics" value="Data Analytics">
        </div>
        <div class="m-field">
          <label>Topic *</label>
          <input type="text" id="mTopic" placeholder="e.g., Power Query Deep Dive">
        </div>
        <div class="m-field">
          <label>Day Label</label>
          <select id="mDay">
            <option>Mon</option>
            <option>Tue</option>
            <option>Wed</option>
            <option>Thu</option>
            <option selected>Fri</option>
            <option>Sat</option>
          </select>
        </div>
        <div class="m-field">
          <label>Date Label</label>
          <input type="text" id="mDate" value="Dec 05">
        </div>
        <div class="m-field">
          <label>Time Range</label>
          <input type="text" id="mTime" value="07:00 PM - 08:00 PM">
        </div>
        <div class="m-field">
          <label>Batch Code</label>
          <input type="text" id="mBatch" value="DA-2026-01">
        </div>
        <div class="m-field">
          <label>Faculty Name</label>
          <input type="text" id="mFaculty" value="Priya Sharma">
        </div>
        <div class="m-field">
          <label>Mode</label>
          <select id="mMode">
            <option value="Google Meet">Google Meet</option>
            <option value="Zoom">Zoom</option>
          </select>
        </div>
      </div>
      <div class="m-field">
        <label>Meeting Join Link</label>
        <input type="text" id="mLink" value="https://meet.google.com/edu-live-2026">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-filter" onclick="closeModal('scheduleModal')">Cancel</button>
        <button class="btn-primary" onclick="submitSchedule()">Schedule Class</button>
      </div>
    </div>
  </div>

  <!-- VIEW CLASS MODAL -->
  <div class="modal-backdrop" id="viewModal">
    <div class="modal-card" style="max-width:440px;">
      <div class="modal-head">
        <h3>Live Class Details</h3>
        <button class="modal-close" onclick="closeModal('viewModal')">&times;</button>
      </div>
      <div id="viewBody" style="font-size:13px;line-height:1.6;"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-filter" onclick="closeModal('viewModal')">Close</button>
        <button class="btn-primary" id="btnCopyJoin">Copy Join Link</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allClasses = [];
    let activeTab = 'Upcoming';
    let searchTerm = '';
    let modeFilter = 'All';
    let selectedDay = '';
    let statusChart = null;

    function getInitials(name) {
      return (name || 'ED').split(' ').map(p => p[0]).join('').slice(0, 2).toUpperCase();
    }

    function getModeBadge(mode) {
      if (mode === 'Zoom') {
        return `<span class="mode-pill"><i class="fa-solid fa-video" style="color:#2563EB;"></i> Zoom</span>`;
      }
      return `<span class="mode-pill"><i class="fa-solid fa-video" style="color:#16A34A;"></i> Google Meet</span>`;
    }

    function switchTab(btn, tab) {
      document.querySelectorAll('.st-tab').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = tab;
      selectedDay = '';
      document.getElementById('tableHeading').textContent =
        tab === 'Past' ? 'Past Classes' : (tab === 'Recording' ? 'Class Recordings' : `${tab} Classes`);
      renderTable();
    }

    function selectCalDay(el, dateLabel) {
      document.querySelectorAll('.cal-day-card').forEach(c => c.classList.remove('active'));
      el.classList.add('active');
      selectedDay = dateLabel;
      renderTable();
      if (dateLabel) showToast(`Filtered calendar for ${dateLabel}`);
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      renderTable();
    }

    function toggleModeFilter() {
      const order = ['All', 'Google Meet', 'Zoom'];
      modeFilter = order[(order.indexOf(modeFilter) + 1) % order.length];
      document.getElementById('modeFilterLabel').textContent = modeFilter === 'All' ? 'Filter' : modeFilter;
      renderTable();
    }

    function renderTable() {
      const rows = allClasses.filter(c => {
        if (c.tabStatus !== activeTab) return false;
        if (selectedDay && c.dateLabel !== selectedDay) return false;
        if (modeFilter !== 'All' && c.mode !== modeFilter) return false;
        if (searchTerm) {
          const hay = `${c.course} ${c.topic} ${c.batch} ${c.faculty} ${c.mode} ${c.dateLabel}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      const tbody = document.getElementById('classesTableBody');
      if (rows.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted);">No live classes found for this selection.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(c => `
        <tr>
          <td>
            <div class="date-cell">
              <div class="day-blk">
                <strong>${c.dayLabel}</strong>
                <span>${c.dateLabel}</span>
              </div>
              <div class="time-blk">
                <i class="fa-regular fa-clock" style="color:var(--text-muted);margin-top:2px;"></i>
                <div>
                  ${c.timeRange}
                  <small>${c.durationLabel}</small>
                </div>
              </div>
            </div>
          </td>
          <td>
            <div class="course-cell">
              <div class="c-badge-icon"><i class="fa-solid ${c.courseIcon || 'fa-laptop'}" style="color:${c.courseColor || '#2563EB'};"></i></div>
              <div><strong>${c.course}</strong> <span style="color:var(--text-muted);font-weight:500;">${c.topic}</span></div>
            </div>
          </td>
          <td><span class="batch-pill">${c.batch}</span></td>
          <td>
            <div class="faculty-cell">
              <span class="fac-avatar">${getInitials(c.faculty)}</span>
              <span>${c.faculty}</span>
            </div>
          </td>
          <td>${getModeBadge(c.mode)}</td>
          <td>
            <button class="btn-view-row" onclick="viewClass('${c._id}')">View</button>
            <button style="background:none;border:none;color:var(--text-muted);cursor:pointer;margin-left:4px;" onclick="viewClass('${c._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
          </td>
        </tr>
      `).join('');
    }

    function renderDonut(bd) {
      const ctx = document.getElementById('liveStatusDonut').getContext('2d');
      if (statusChart) statusChart.destroy();
      statusChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['On Time', 'Delayed', 'Missed'],
          datasets: [{
            data: [bd.onTime, bd.delayed, bd.missed],
            backgroundColor: ['#16A34A', '#F59E0B', '#CBD5E1'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '72%', plugins: { legend: { display: false } } }
      });

      document.getElementById('onTrackPct').textContent = `${bd.onTrackPct}%`;
      document.getElementById('legOnTime').textContent = bd.onTime;
      document.getElementById('legDelayed').textContent = bd.delayed;
      document.getElementById('legMissed').textContent = bd.missed;
    }

    function viewClass(id) {
      const c = allClasses.find(x => x._id === id);
      if (!c) return;
      document.getElementById('viewBody').innerHTML = `
        <div style="font-size:15px;font-weight:800;margin-bottom:8px;">${c.course} ${c.topic}</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;background:#F8FAFC;padding:12px;border-radius:10px;border:1px solid var(--border-light);">
          <div><strong>Schedule:</strong> ${c.dayLabel}, ${c.dateLabel}</div>
          <div><strong>Time:</strong> ${c.timeRange}</div>
          <div><strong>Batch:</strong> ${c.batch}</div>
          <div><strong>Faculty:</strong> ${c.faculty}</div>
          <div><strong>Mode:</strong> ${c.mode}</div>
          <div><strong>Attendance:</strong> ${c.attendancePct}%</div>
        </div>
        <div style="margin-top:10px;font-size:12px;color:var(--text-muted);">
          Join Link: <a href="${c.meetingLink || '#'}" target="_blank" style="color:var(--primary);font-weight:600;">${c.meetingLink || 'https://meet.google.com/edu-live'}</a>
        </div>
      `;
      document.getElementById('btnCopyJoin').onclick = () => {
        navigator.clipboard?.writeText(c.meetingLink || '');
        showToast('Join link copied to clipboard');
      };
      document.getElementById('viewModal').classList.add('open');
    }

    function openScheduleModal() { document.getElementById('scheduleModal').classList.add('open'); }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function submitSchedule() {
      const course = document.getElementById('mCourse').value.trim();
      const topic = document.getElementById('mTopic').value.trim();
      if (!course || !topic) {
        showToast('Please enter course and topic');
        return;
      }

      fetch('/api/admin/learning/live-classes/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          course,
          topic,
          dayLabel: document.getElementById('mDay').value,
          dateLabel: document.getElementById('mDate').value.trim(),
          timeRange: document.getElementById('mTime').value.trim(),
          batch: document.getElementById('mBatch').value.trim(),
          faculty: document.getElementById('mFaculty').value.trim(),
          mode: document.getElementById('mMode').value,
          meetingLink: document.getElementById('mLink').value.trim(),
          tabStatus: 'Upcoming'
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('scheduleModal');
          showToast(res.message);
          loadLiveClasses();
        }
      });
    }

    function loadLiveClasses() {
      fetch('/api/admin/learning/live-classes')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allClasses = res.classes || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalClasses;
              document.getElementById('kpiOngoing').textContent = res.kpis.ongoingClasses;
              document.getElementById('kpiUpcoming').textContent = res.kpis.upcomingClasses;
              document.getElementById('kpiAttendance').textContent = res.kpis.attendanceRate;
            }
            if (res.tabCounts) {
              document.getElementById('cntUpcoming').textContent = res.tabCounts.Upcoming;
              document.getElementById('cntOngoing').textContent = res.tabCounts.Ongoing;
              document.getElementById('cntPast').textContent = res.tabCounts.Past;
              document.getElementById('cntRecording').textContent = res.tabCounts.Recording;
            }
            if (res.statusBreakdown) renderDonut(res.statusBreakdown);
            renderTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadLiveClasses);
  </script>
</body>
</html>
"""

for fname in [
    'admin-live-classes.html',
    'admin-learning-live-classes.html',
    'learning-live-classes.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-live-classes.html and aliases successfully!")
