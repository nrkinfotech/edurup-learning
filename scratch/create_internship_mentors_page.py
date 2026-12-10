import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Internship Management – Mentors | Edurup Learning</title>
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

    .kpi-val { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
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
      padding: 9px 16px;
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

    .f-select {
      padding: 7px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
      cursor: pointer;
    }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .men-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12.5px;
      text-align: left;
    }

    .men-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .men-table td {
      padding: 12px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .men-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .men-avatar {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      font-size: 12px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .men-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .men-mail { font-size: 11px; color: var(--text-muted); }

    .dom-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 11px;
      font-weight: 700;
    }
    .st-active { background: #DCFCE7; color: #15803D; }
    .st-leave { background: #FEF3C7; color: #B45309; }
    .st-inactive { background: #F1F5F9; color: #475569; }

    .act-btn {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 13px;
      padding: 3px 5px;
    }
    .act-btn:hover { color: var(--primary); }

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
    .insights-layout {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }

    .insights-legend {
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

    .leg-lbl { display: flex; align-items: center; gap: 8px; font-weight: 600; color: var(--text-muted); }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; color: var(--text-main); }

    .donut-wrap {
      position: relative;
      width: 98px;
      height: 98px;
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
    .donut-center strong { font-size: 15px; font-weight: 800; line-height: 1.1; }
    .donut-center span { font-size: 10px; font-weight: 600; color: var(--text-muted); }

    .qa-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 9px;
    }

    .qa-btn {
      padding: 10px 9px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
    }
    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn i { color: var(--primary); }

    .promo-card {
      background: linear-gradient(135deg, #F5F3FF, #EFF6FF);
      border: 1px solid #DDD6FE;
      border-radius: 14px;
      padding: 17px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .promo-card h3 { font-size: 14px; font-weight: 800; color: #1E1B4B; margin-bottom: 4px; }
    .promo-card p { font-size: 11.5px; color: #4C1D95; opacity: 0.85; line-height: 1.4; margin-bottom: 11px; }

    .btn-purple {
      padding: 6px 14px;
      border: none;
      border-radius: 999px;
      background: #7C3AED;
      color: #FFFFFF;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .promo-graphic {
      width: 66px;
      height: 66px;
      border-radius: 14px;
      background: #FFFFFF;
      border: 1px solid #E0E7FF;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #7C3AED;
      font-size: 26px;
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
      max-width: 470px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select { padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px; font-size: 12.5px; outline: none; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, internships..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('3 mentor evaluation alerts pending review')" title="Notifications">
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
        <a href="admin-internships.html">Internship Management</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Mentors</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-user-tie"></i>
          </div>
          <div class="page-title-text">
            <h1>Internship Management – Mentors</h1>
            <p>Manage industry mentors, assign interns, track mentoring and evaluations.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openAddMentorModal()">
          <i class="fa-solid fa-plus"></i> Add Mentor
        </button>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotal">24</div>
            <div class="kpi-lbl">Total Mentors</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-briefcase"></i></div>
          <div>
            <div class="kpi-val" id="kpiActive">18</div>
            <div class="kpi-lbl">Active Mentors</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-user-plus"></i></div>
          <div>
            <div class="kpi-val" id="kpiInterns">120</div>
            <div class="kpi-lbl">Assigned Interns</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-shield-halved"></i></div>
          <div>
            <div class="kpi-val" id="kpiEngagement">92%</div>
            <div class="kpi-lbl">Mentor Engagement</div>
          </div>
        </div>
      </div>

      <!-- MAIN 2-COL WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchTab(this, 'Mentors')">
              <i class="fa-solid fa-users"></i> Mentors (<span id="tabCntMentors">24</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Assignments')">
              <i class="fa-solid fa-briefcase"></i> Assignments
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Sessions')">
              <i class="fa-regular fa-comment-dots"></i> Mentor Sessions
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Evaluations')">
              <i class="fa-regular fa-clipboard"></i> Evaluations
            </button>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-regular fa-folder-open"></i> <span id="tableHeading">Mentors</span></div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search mentors..." onkeyup="onSearch(this.value)">
                </div>
                <select class="f-select" id="filterStatus" onchange="applyFilters()">
                  <option value="All Status">All Status</option>
                  <option value="Active">Active</option>
                  <option value="On Leave">On Leave</option>
                  <option value="Inactive">Inactive</option>
                </select>
              </div>
            </div>

            <div class="table-wrap">
              <table class="men-table">
                <thead id="tableHeadRow"></thead>
                <tbody id="mentorsTableBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 5 of 24 mentors</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- Mentor Insights -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-chart-column"></i> Mentor Insights</div>
            </div>

            <div class="insights-layout">
              <div class="insights-legend">
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#16A34A;"></span> Active</span>
                  <span class="leg-val" id="insActive">18</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#F59E0B;"></span> On Leave</span>
                  <span class="leg-val" id="insLeave">2</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#CBD5E1;"></span> Inactive</span>
                  <span class="leg-val" id="insInactive">4</span>
                </div>
              </div>

              <div class="donut-wrap">
                <canvas id="mentorDonut"></canvas>
                <div class="donut-center">
                  <strong id="insPct">75%</strong>
                  <span>Active</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Quick Actions -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
            </div>

            <div class="qa-grid-2">
              <button class="qa-btn" onclick="openAddMentorModal()"><i class="fa-solid fa-user-plus"></i> Add Mentor</button>
              <button class="qa-btn" onclick="switchTab(document.querySelectorAll('.tab-btn')[1], 'Assignments')"><i class="fa-solid fa-users"></i> Assign Interns</button>
              <button class="qa-btn" onclick="switchTab(document.querySelectorAll('.tab-btn')[2], 'Sessions')"><i class="fa-regular fa-calendar-check"></i> Schedule Session</button>
              <button class="qa-btn" onclick="window.location.href='admin-internship-reports.html'"><i class="fa-solid fa-chart-column"></i> View Reports</button>
            </div>
          </div>

          <!-- Promo Card -->
          <div class="promo-card">
            <div>
              <h3><i class="fa-solid fa-graduation-cap" style="color:#7C3AED;"></i> Manage Industry Mentors</h3>
              <p>Guide interns, review projects and ensure career-ready outcomes.</p>
              <button class="btn-purple" onclick="showToast('Mentor onboarding & evaluation SLA guide opened')">
                Learn More <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
            <div class="promo-graphic">
              <i class="fa-solid fa-laptop-code"></i>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ADD / EDIT MENTOR MODAL -->
  <div class="modal-backdrop" id="mentorModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle" style="font-size:16px;font-weight:800;">Add Mentor</h3>
        <button class="modal-close" onclick="closeModal('mentorModal')">&times;</button>
      </div>
      <input type="hidden" id="editMentorId">
      <div class="f-grid-2">
        <div class="m-field">
          <label>Full Name *</label>
          <input type="text" id="mName" placeholder="e.g., Rajesh Verma">
        </div>
        <div class="m-field">
          <label>Email *</label>
          <input type="email" id="mEmail" placeholder="name@nrkinfotech.com">
        </div>
        <div class="m-field">
          <label>Expertise / Domain</label>
          <select id="mDomain">
            <option>Data Analytics</option>
            <option>Data Science</option>
            <option>Digital Marketing</option>
            <option>Full Stack Development</option>
            <option>AI / ML</option>
            <option>HR Management</option>
            <option>Sales & Marketing</option>
          </select>
        </div>
        <div class="m-field">
          <label>Status</label>
          <select id="mStatus">
            <option value="Active">Active</option>
            <option value="On Leave">On Leave</option>
            <option value="Inactive">Inactive</option>
          </select>
        </div>
        <div class="m-field">
          <label>Assigned Interns</label>
          <input type="number" id="mInterns" value="10">
        </div>
        <div class="m-field">
          <label>Active Projects</label>
          <input type="number" id="mProjects" value="2">
        </div>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="f-select" onclick="closeModal('mentorModal')">Cancel</button>
        <button class="btn-primary" onclick="saveMentorForm()">Save Mentor</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allMentors = [];
    let filteredMentors = [];
    let activeTab = 'Mentors';
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 5;
    let donutChart = null;

    const DOMAIN_STYLES = {
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#F3E8FF;color:#7C3AED;',
      'Digital Marketing': 'background:#FFEDD5;color:#C2410C;',
      'Full Stack Development': 'background:#DBEAFE;color:#1D4ED8;',
      'AI / ML': 'background:#EDE9FE;color:#6D28D9;',
      'HR Management': 'background:#DCFCE7;color:#15803D;',
      'Sales & Marketing': 'background:#FEF3C7;color:#B45309;'
    };

    function getStatusBadge(st) {
      if (st === 'On Leave') return '<span class="st-pill st-leave">On Leave</span>';
      if (st === 'Inactive') return '<span class="st-pill st-inactive">Inactive</span>';
      return '<span class="st-pill st-active">Active</span>';
    }

    function switchTab(btn, tab) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = tab;
      document.getElementById('tableHeading').textContent =
        tab === 'Sessions' ? 'Mentor Sessions' : tab;
      currentPage = 1;
      renderTable();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      applyFilters();
    }

    function applyFilters() {
      const st = document.getElementById('filterStatus').value;
      filteredMentors = allMentors.filter(m => {
        if (st !== 'All Status' && m.status !== st) return false;
        if (searchTerm) {
          const hay = `${m.name} ${m.email} ${m.domain} ${m.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
      renderTable();
    }

    function renderTable() {
      const thead = document.getElementById('tableHeadRow');
      const tbody = document.getElementById('mentorsTableBody');
      const total = filteredMentors.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;

      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filteredMentors.slice(startIdx, startIdx + PAGE_SIZE);

      if (activeTab === 'Assignments') {
        thead.innerHTML = '<tr><th>Mentor</th><th>Domain</th><th>Assigned Interns</th><th>Active Projects</th><th>Status</th><th>Action</th></tr>';
      } else if (activeTab === 'Sessions') {
        thead.innerHTML = '<tr><th>Mentor</th><th>Domain</th><th>Next Session</th><th>Status</th><th>Action</th></tr>';
      } else if (activeTab === 'Evaluations') {
        thead.innerHTML = '<tr><th>Mentor</th><th>Domain</th><th>Avg Rating</th><th>Interns Reviewed</th><th>Status</th></tr>';
      } else {
        thead.innerHTML = '<tr><th>Mentor</th><th>Expertise / Domain</th><th style="text-align:center;">Assigned Interns</th><th style="text-align:center;">Active Projects</th><th>Status</th><th>Actions</th></tr>';
      }

      if (pageRows.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted);">No mentors match your filters.</td></tr>';
      } else {
        tbody.innerHTML = pageRows.map(m => {
          const mentorCell = `
            <div class="men-cell">
              <span class="men-avatar" style="background:${m.avatarBg || '#DBEAFE'};color:${m.avatarColor || '#1D4ED8'};">${m.initials}</span>
              <div>
                <div class="men-name">${m.name}</div>
                <div class="men-mail">${m.email}</div>
              </div>
            </div>
          `;
          const domPill = `<span class="dom-pill" style="${DOMAIN_STYLES[m.domain] || 'background:#EFF6FF;color:#2563EB;'}">${m.domain}</span>`;

          if (activeTab === 'Sessions') {
            return `<tr><td>${mentorCell}</td><td>${domPill}</td><td><strong>${m.nextSession || 'Tomorrow, 05:00 PM'}</strong></td><td>${getStatusBadge(m.status)}</td><td><button class="act-btn" onclick="showToast('Joined session queue for ${m.name}')"><i class="fa-solid fa-video"></i></button></td></tr>`;
          }
          if (activeTab === 'Evaluations') {
            return `<tr><td>${mentorCell}</td><td>${domPill}</td><td><strong>${m.evaluationScore || '4.8 / 5.0'}</strong></td><td>${m.assignedInterns}</td><td>${getStatusBadge(m.status)}</td></tr>`;
          }
          return `
            <tr>
              <td>${mentorCell}</td>
              <td>${domPill}</td>
              <td style="text-align:center;"><strong>${m.assignedInterns}</strong></td>
              <td style="text-align:center;"><strong>${m.activeProjects}</strong></td>
              <td>${getStatusBadge(m.status)}</td>
              <td>
                <button class="act-btn" title="Inspect" onclick="openEditMentorModal('${m._id}')"><i class="fa-regular fa-eye"></i></button>
                <button class="act-btn" title="Edit" onclick="openEditMentorModal('${m._id}')"><i class="fa-solid fa-pen"></i></button>
                <button class="act-btn" title="More" onclick="openEditMentorModal('${m._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
              </td>
            </tr>
          `;
        }).join('');
      }

      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${total} mentors`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function renderDonut(ins) {
      const ctx = document.getElementById('mentorDonut').getContext('2d');
      if (donutChart) donutChart.destroy();
      donutChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Active', 'On Leave', 'Inactive'],
          datasets: [{
            data: [ins.active, ins.onLeave, ins.inactive],
            backgroundColor: ['#16A34A', '#F59E0B', '#CBD5E1'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '70%', plugins: { legend: { display: false } } }
      });

      document.getElementById('insActive').textContent = ins.active;
      document.getElementById('insLeave').textContent = ins.onLeave;
      document.getElementById('insInactive').textContent = ins.inactive;
      document.getElementById('insPct').textContent = `${ins.activePct}%`;
    }

    function openAddMentorModal() {
      document.getElementById('modalTitle').textContent = 'Add Mentor';
      document.getElementById('editMentorId').value = '';
      document.getElementById('mName').value = '';
      document.getElementById('mEmail').value = '';
      document.getElementById('mDomain').value = 'Data Analytics';
      document.getElementById('mStatus').value = 'Active';
      document.getElementById('mInterns').value = 8;
      document.getElementById('mProjects').value = 2;
      document.getElementById('mentorModal').classList.add('open');
    }

    function openEditMentorModal(id) {
      const m = allMentors.find(x => x._id === id);
      if (!m) return;
      document.getElementById('modalTitle').textContent = `Edit Mentor – ${m.name}`;
      document.getElementById('editMentorId').value = m._id;
      document.getElementById('mName').value = m.name;
      document.getElementById('mEmail').value = m.email;
      document.getElementById('mDomain').value = m.domain;
      document.getElementById('mStatus').value = m.status;
      document.getElementById('mInterns').value = m.assignedInterns;
      document.getElementById('mProjects').value = m.activeProjects;
      document.getElementById('mentorModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function saveMentorForm() {
      const id = document.getElementById('editMentorId').value;
      const payload = {
        name: document.getElementById('mName').value.trim(),
        email: document.getElementById('mEmail').value.trim(),
        domain: document.getElementById('mDomain').value,
        status: document.getElementById('mStatus').value,
        assignedInterns: Number(document.getElementById('mInterns').value) || 0,
        activeProjects: Number(document.getElementById('mProjects').value) || 0
      };
      if (!payload.name) {
        showToast('Mentor name is required');
        return;
      }

      const url = id ? `/api/admin/internships/mentors/${id}` : '/api/admin/internships/mentors/create';
      const method = id ? 'PUT' : 'POST';

      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('mentorModal');
          showToast(res.message);
          loadMentors();
        }
      });
    }

    function loadMentors() {
      fetch('/api/admin/internships/mentors')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allMentors = res.mentors || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalMentors;
              document.getElementById('kpiActive').textContent = res.kpis.activeMentors;
              document.getElementById('kpiInterns').textContent = res.kpis.assignedInterns;
              document.getElementById('kpiEngagement').textContent = res.kpis.engagementRate;
              document.getElementById('tabCntMentors').textContent = res.kpis.totalMentors;
            }
            if (res.insights) renderDonut(res.insights);
            applyFilters();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadMentors);
  </script>
</body>
</html>
"""

for fname in ['admin-mentors.html', 'admin-internship-mentors.html']:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-mentors.html and admin-internship-mentors.html successfully!")
