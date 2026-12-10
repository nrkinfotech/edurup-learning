import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Partnerships | Companies & Mentors | Edurup Learning</title>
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

    /* Table */
    .table-wrap { overflow-x: auto; }
    .pt-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .pt-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .pt-table td {
      padding: 12px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .comp-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .comp-logo {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .comp-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .comp-loc { font-size: 11px; color: var(--text-muted); }

    .ind-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .ptype-cell {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
    }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .st-active { background: #DCFCE7; color: #15803D; }
    .st-prog { background: #FEF3C7; color: #B45309; }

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
    .qa-stack {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .qa-btn {
      width: 100%;
      padding: 9.5px 13px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 10px;
      transition: all 0.15s;
    }
    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn i { color: var(--primary); width: 16px; text-align: center; }

    .overview-layout {
      display: flex;
      align-items: center;
      gap: 15px;
    }

    .donut-wrap {
      position: relative;
      width: 104px;
      height: 104px;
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
      gap: 8px;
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
      color: #2563EB;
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
      max-width: 480px;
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, companies, mentors..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('12 partnership requests awaiting review')" title="Notifications">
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
        <a href="admin-companies.html">Companies & Mentors</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Partnerships</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-handshake"></i>
          </div>
          <div class="page-title-text">
            <h1>Companies & Mentors – Partnerships</h1>
            <p>Manage company partnerships, industry mentors, MoUs and collaboration programs.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openAddModal('Company')">
          <i class="fa-solid fa-plus"></i> Add Partnership
        </button>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-building"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotal">250+</div>
            <div class="kpi-lbl">Total Partners</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-val" id="kpiCompanies">180</div>
            <div class="kpi-lbl">Company Partners</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-regular fa-user"></i></div>
          <div>
            <div class="kpi-val" id="kpiMentors">70</div>
            <div class="kpi-lbl">Mentor Partners</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-regular fa-handshake"></i></div>
          <div>
            <div class="kpi-val" id="kpiCollabs">28</div>
            <div class="kpi-lbl">Active Collaborations</div>
          </div>
        </div>
      </div>

      <!-- MAIN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchTab(this, 'Company')">
              <i class="fa-regular fa-building"></i> Company Partners (<span id="cntCompany">180</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Mentor')">
              <i class="fa-solid fa-users"></i> Mentor Partners (<span id="cntMentor">70</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'Request')">
              <i class="fa-regular fa-envelope-open"></i> Partnership Requests (<span id="cntRequest">12</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'MoU')">
              <i class="fa-regular fa-file-lines"></i> MoUs & Agreements (<span id="cntMoU">28</span>)
            </button>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-regular fa-building"></i> <span id="tableHeading">Company Partners</span></div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search companies..." onkeyup="onSearch(this.value)">
                </div>
                <button class="btn-filter" onclick="cycleStatusFilter()">
                  <i class="fa-solid fa-filter"></i> <span id="filterLbl">Filter</span>
                </button>
              </div>
            </div>

            <div class="table-wrap">
              <table class="pt-table">
                <thead>
                  <tr>
                    <th>Company</th>
                    <th>Industry</th>
                    <th>Partnership Type</th>
                    <th>Status</th>
                    <th>Opportunities</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="partnersBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 5 of 180 partners</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- Quick Actions -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
            </div>

            <div class="qa-stack">
              <button class="qa-btn" onclick="openAddModal('Company')"><i class="fa-regular fa-building"></i> Add Company Partner</button>
              <button class="qa-btn" onclick="openAddModal('Mentor')"><i class="fa-solid fa-user-plus"></i> Add Mentor Partner</button>
              <button class="qa-btn" onclick="openAddModal('MoU')"><i class="fa-regular fa-file-lines"></i> Create MoU / Agreement</button>
              <button class="qa-btn" onclick="window.location.href='admin-partner-requests.html'"><i class="fa-regular fa-envelope"></i> Track Partnership Requests</button>
            </div>
          </div>

          <!-- Partnership Overview -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-chart-pie"></i> Partnership Overview</div>
            </div>

            <div class="overview-layout">
              <div class="donut-wrap">
                <canvas id="partnerDonut"></canvas>
                <div class="donut-center">
                  <strong id="ovTotal">250+</strong>
                  <span>Partners</span>
                </div>
              </div>

              <div class="ov-legend">
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#16A34A;"></span> Company Partners</span>
                  <span class="leg-val" id="ovComp">180</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#7C3AED;"></span> Mentor Partners</span>
                  <span class="leg-val" id="ovMen">70</span>
                </div>
                <div class="leg-row">
                  <span class="leg-lbl"><span class="leg-dot" style="background:#2563EB;"></span> Active Collaborations</span>
                  <span class="leg-val" id="ovCollab">28</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Promo Banner -->
          <div class="promo-card">
            <div>
              <h3><i class="fa-regular fa-handshake" style="color:#7C3AED;"></i> Grow Industry Partnerships</h3>
              <p>Build strong hiring and internship pipelines with leading companies and industry experts.</p>
              <button class="btn-purple" onclick="window.location.href='admin-internship-postings.html'">
                Explore Opportunities <i class="fa-solid fa-arrow-right"></i>
              </button>
            </div>
            <div class="promo-graphic">
              <i class="fa-solid fa-city"></i>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ADD / EDIT MODAL -->
  <div class="modal-backdrop" id="partnerModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle" style="font-size:16px;font-weight:800;">Add Partnership</h3>
        <button class="modal-close" onclick="closeModal('partnerModal')">&times;</button>
      </div>
      <input type="hidden" id="editId">
      <div class="f-grid-2">
        <div class="m-field">
          <label>Partner Type</label>
          <select id="pTabType">
            <option value="Company">Company Partner</option>
            <option value="Mentor">Mentor Partner</option>
            <option value="Request">Partnership Request</option>
            <option value="MoU">MoU / Agreement</option>
          </select>
        </div>
        <div class="m-field">
          <label>Status</label>
          <select id="pStatus">
            <option value="Active">Active</option>
            <option value="In Progress">In Progress</option>
            <option value="Pending">Pending</option>
            <option value="Signed">Signed</option>
          </select>
        </div>
      </div>
      <div class="m-field">
        <label>Company / Partner Name *</label>
        <input type="text" id="pName" placeholder="e.g., Flipkart or Infosys Limited">
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Location / Role</label>
          <input type="text" id="pSubtitle" value="Bengaluru, India">
        </div>
        <div class="m-field">
          <label>Industry / Domain</label>
          <input type="text" id="pIndustry" value="IT Services">
        </div>
        <div class="m-field">
          <label>Partnership Type</label>
          <input type="text" id="pType" value="Hiring & Internship">
        </div>
        <div class="m-field">
          <label>Opportunities</label>
          <input type="text" id="pOpp" value="Internships • Placements">
        </div>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-filter" onclick="closeModal('partnerModal')">Cancel</button>
        <button class="btn-primary" onclick="savePartner()">Save Partnership</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allRecords = [];
    let activeTab = 'Company';
    let searchTerm = '';
    let statusFilter = 'All';
    let currentPage = 1;
    const PAGE_SIZE = 5;
    let ovDonut = null;

    const IND_STYLES = {
      'IT Services': 'background:#DBEAFE;color:#1D4ED8;',
      'Consulting': 'background:#EDE9FE;color:#6D28D9;',
      'E-commerce': 'background:#DBEAFE;color:#1D4ED8;',
      'Technology': 'background:#E0F2FE;color:#0369A1;',
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#F3E8FF;color:#7C3AED;',
      'FinTech': 'background:#DCFCE7;color:#15803D;'
    };

    function switchTab(btn, tab) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = tab;
      currentPage = 1;
      document.getElementById('tableHeading').textContent =
        tab === 'Company' ? 'Company Partners'
        : (tab === 'Mentor' ? 'Mentor Partners'
        : (tab === 'Request' ? 'Partnership Requests' : 'MoUs & Agreements'));
      renderTable();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      renderTable();
    }

    function cycleStatusFilter() {
      const order = ['All', 'Active', 'In Progress', 'Pending', 'Signed'];
      statusFilter = order[(order.indexOf(statusFilter) + 1) % order.length];
      document.getElementById('filterLbl').textContent = statusFilter === 'All' ? 'Filter' : statusFilter;
      currentPage = 1;
      renderTable();
    }

    function renderTable() {
      const filtered = allRecords.filter(r => {
        if (r.tabType !== activeTab) return false;
        if (statusFilter !== 'All' && r.status !== statusFilter) return false;
        if (searchTerm) {
          const hay = `${r.name} ${r.subtitle} ${r.industry} ${r.partnershipType} ${r.opportunities}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      const tbody = document.getElementById('partnersBody');
      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted);">No matching partnership records found.</td></tr>'
        : pageRows.map(r => `
          <tr>
            <td>
              <div class="comp-cell">
                <span class="comp-logo" style="background:${r.logoBg || '#EFF6FF'};color:${r.logoColor || '#2563EB'};">${r.logoCode}</span>
                <div>
                  <div class="comp-name">${r.name}</div>
                  <div class="comp-loc">${r.subtitle}</div>
                </div>
              </div>
            </td>
            <td><span class="ind-pill" style="${IND_STYLES[r.industry] || 'background:#EFF6FF;color:#2563EB;'}">${r.industry}</span></td>
            <td><span class="ptype-cell"><i class="fa-solid fa-briefcase" style="color:var(--text-muted);font-size:11px;"></i> ${r.partnershipType}</span></td>
            <td><span class="st-pill ${r.status === 'Active' || r.status === 'Signed' ? 'st-active' : 'st-prog'}">${r.status}</span></td>
            <td style="font-weight:600;">${r.opportunities}</td>
            <td>
              <button class="act-btn" title="View" onclick="openEditModal('${r._id}')"><i class="fa-regular fa-eye"></i></button>
              <button class="act-btn" title="Edit" onclick="openEditModal('${r._id}')"><i class="fa-solid fa-pen"></i></button>
              <button class="act-btn" title="More" onclick="openEditModal('${r._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
            </td>
          </tr>
        `).join('');

      const dispTotal = activeTab === 'Company' ? document.getElementById('cntCompany').textContent : total;
      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${dispTotal} partners`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function renderOverviewDonut(kpis) {
      const ctx = document.getElementById('partnerDonut').getContext('2d');
      if (ovDonut) ovDonut.destroy();
      ovDonut = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Company Partners', 'Mentor Partners', 'Active Collaborations'],
          datasets: [{
            data: [kpis.companyPartners, kpis.mentorPartners, kpis.activeCollaborations],
            backgroundColor: ['#16A34A', '#7C3AED', '#2563EB'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '70%', plugins: { legend: { display: false } } }
      });

      document.getElementById('ovTotal').textContent = kpis.totalPartnersLabel;
      document.getElementById('ovComp').textContent = kpis.companyPartners;
      document.getElementById('ovMen').textContent = kpis.mentorPartners;
      document.getElementById('ovCollab').textContent = kpis.activeCollaborations;
    }

    function openAddModal(tabType) {
      document.getElementById('modalTitle').textContent = 'Add Partnership';
      document.getElementById('editId').value = '';
      document.getElementById('pTabType').value = tabType || 'Company';
      document.getElementById('pStatus').value = 'Active';
      document.getElementById('pName').value = '';
      document.getElementById('pSubtitle').value = 'Bengaluru, India';
      document.getElementById('pIndustry').value = 'IT Services';
      document.getElementById('pType').value = tabType === 'Mentor' ? 'Industry Mentor' : 'Hiring & Internship';
      document.getElementById('pOpp').value = 'Internships • Placements';
      document.getElementById('partnerModal').classList.add('open');
    }

    function openEditModal(id) {
      const r = allRecords.find(x => x._id === id);
      if (!r) return;
      document.getElementById('modalTitle').textContent = `Edit – ${r.name}`;
      document.getElementById('editId').value = r._id;
      document.getElementById('pTabType').value = r.tabType;
      document.getElementById('pStatus').value = r.status;
      document.getElementById('pName').value = r.name;
      document.getElementById('pSubtitle').value = r.subtitle;
      document.getElementById('pIndustry').value = r.industry;
      document.getElementById('pType').value = r.partnershipType;
      document.getElementById('pOpp').value = r.opportunities;
      document.getElementById('partnerModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function savePartner() {
      const id = document.getElementById('editId').value;
      const payload = {
        tabType: document.getElementById('pTabType').value,
        status: document.getElementById('pStatus').value,
        name: document.getElementById('pName').value.trim(),
        subtitle: document.getElementById('pSubtitle').value.trim(),
        industry: document.getElementById('pIndustry').value.trim(),
        partnershipType: document.getElementById('pType').value.trim(),
        opportunities: document.getElementById('pOpp').value.trim()
      };
      if (!payload.name) {
        showToast('Partner name is required');
        return;
      }

      const url = id ? `/api/admin/partnerships/${id}` : '/api/admin/partnerships/create';
      const method = id ? 'PUT' : 'POST';

      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('partnerModal');
          showToast(res.message);
          loadPartnerships();
        }
      });
    }

    function loadPartnerships() {
      fetch('/api/admin/partnerships')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allRecords = res.records || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalPartnersLabel;
              document.getElementById('kpiCompanies').textContent = res.kpis.companyPartners;
              document.getElementById('kpiMentors').textContent = res.kpis.mentorPartners;
              document.getElementById('kpiCollabs').textContent = res.kpis.activeCollaborations;
              renderOverviewDonut(res.kpis);
            }
            if (res.tabCounts) {
              document.getElementById('cntCompany').textContent = res.tabCounts.Company;
              document.getElementById('cntMentor').textContent = res.tabCounts.Mentor;
              document.getElementById('cntRequest').textContent = res.tabCounts.Request;
              document.getElementById('cntMoU').textContent = res.tabCounts.MoU;
            }
            renderTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadPartnerships);
  </script>
</body>
</html>
"""

for fname in [
    'admin-partnerships.html',
    'admin-companies-partnerships.html',
    'partnerships.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-partnerships.html and aliases successfully!")
