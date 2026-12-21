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
  <title>Audit Logs | Settings & Access | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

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

    .kpi-val { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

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

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 2.25fr 0.95fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1260px) { .workspace-grid { grid-template-columns: 1fr; } }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      min-width: 0;
    }

    /* Filter Toolbar */
    .filter-toolbar {
      display: flex;
      align-items: center;
      gap: 9px;
      flex-wrap: wrap;
      margin-bottom: 13px;
    }

    .mini-search {
      position: relative;
      flex: 1;
      min-width: 210px;
    }

    .mini-search i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .mini-search input {
      width: 100%;
      padding: 8px 10px 8px 32px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    .filter-select {
      padding: 7.5px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      outline: none;
      cursor: pointer;
    }

    .btn-clear {
      padding: 7.5px 12px;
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
    .btn-clear:hover { background: #F8FAFC; }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .al-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .al-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .al-table tbody tr {
      cursor: pointer;
      transition: background 0.12s;
    }
    .al-table tbody tr:hover { background: #F8FAFC; }
    .al-table tbody tr.selected-row { background: #EFF6FF; }

    .al-table td {
      padding: 10.5px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
    }

    .dt-main { font-weight: 700; font-size: 11.5px; color: var(--text-main); white-space: nowrap; }
    .dt-time { font-size: 10.5px; color: var(--text-muted); white-space: nowrap; }

    .user-cell {
      display: flex;
      align-items: center;
      gap: 9px;
      white-space: nowrap;
    }

    .u-av {
      width: 31px;
      height: 31px;
      border-radius: 50%;
      font-size: 10.5px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .u-name { font-weight: 700; font-size: 12px; color: var(--text-main); }
    .u-email { font-size: 10.5px; color: var(--text-muted); }

    .act-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3.5px 9px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      white-space: nowrap;
    }
    .act-create { background: #DCFCE7; color: #15803D; }
    .act-update { background: #DBEAFE; color: #1D4ED8; }
    .act-permission { background: #F3E8FF; color: #7C3AED; }
    .act-delete { background: #FEE2E2; color: #DC2626; }
    .act-login { background: #E0F2FE; color: #0369A1; }
    .act-system { background: #EDE9FE; color: #6D28D9; }

    .details-cell {
      font-size: 11.5px;
      color: var(--text-main);
      font-weight: 500;
      min-width: 170px;
      max-width: 230px;
      line-height: 1.35;
    }

    .ip-cell {
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-muted);
      white-space: nowrap;
    }

    .st-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3.5px 10px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      white-space: nowrap;
    }
    .st-success { background: #DCFCE7; color: #15803D; }
    .st-failed { background: #FEE2E2; color: #DC2626; }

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

    /* Log Details Right Card */
    .details-head {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 12px;
    }
    .details-head i { color: var(--primary); }

    .ld-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .ld-row {
      display: grid;
      grid-template-columns: 92px 1fr;
      align-items: center;
      gap: 10px;
      font-size: 12px;
    }
    .ld-label {
      color: var(--text-muted);
      font-weight: 600;
    }
    .ld-val {
      color: var(--text-main);
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 7px;
      line-height: 1.35;
    }
    .ld-val i { color: var(--text-muted); width: 14px; text-align: center; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, batches, users, logs..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Audit trail monitoring active (all events logged)')" title="Notifications">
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
        <a href="admin-general-settings.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Audit Logs</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-clipboard"></i>
          </div>
          <div class="page-title-text">
            <h1>Audit Logs</h1>
            <p>Track and monitor all important activities, changes and access events across Edurup Learning.</p>
          </div>
        </div>

        <div class="header-actions">
          <select class="date-range-select" onchange="showToast('Date filter: ' + this.value)">
            <option>Dec 01, 2026 – Dec 07, 2026</option>
            <option>Nov 24, 2026 – Nov 30, 2026</option>
            <option>Last 30 Days</option>
          </select>
          <button class="btn-primary" onclick="exportLogsCSV()">
            <i class="fa-solid fa-download"></i> Export Logs
          </button>
        </div>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-layer-group"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotal">2,845</div>
            <div class="kpi-lbl">Total Activities</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-regular fa-user"></i></div>
          <div>
            <div class="kpi-val" id="kpiLogins">312</div>
            <div class="kpi-lbl">User Logins</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-regular fa-pen-to-square"></i></div>
          <div>
            <div class="kpi-val" id="kpiData">468</div>
            <div class="kpi-lbl">Data Changes</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-shield-halved"></i></div>
          <div>
            <div class="kpi-val" id="kpiPerms">18</div>
            <div class="kpi-lbl">Permission Changes</div>
          </div>
        </div>
      </div>

      <!-- 6 TABS -->
      <div class="tabs-row">
        <button class="tab-btn active" onclick="switchCategory(this, 'All')">
          <i class="fa-solid fa-list-ul"></i> All Logs
        </button>
        <button class="tab-btn" onclick="switchCategory(this, 'Login Activity')">
          <i class="fa-solid fa-arrow-right-to-bracket"></i> Login Activity
        </button>
        <button class="tab-btn" onclick="switchCategory(this, 'Data Changes')">
          <i class="fa-solid fa-database"></i> Data Changes
        </button>
        <button class="tab-btn" onclick="switchCategory(this, 'User & Access')">
          <i class="fa-solid fa-users"></i> User & Access
        </button>
        <button class="tab-btn" onclick="switchCategory(this, 'Permission Changes')">
          <i class="fa-solid fa-shield-halved"></i> Permission Changes
        </button>
        <button class="tab-btn" onclick="switchCategory(this, 'System Activity')">
          <i class="fa-solid fa-gear"></i> System Activity
        </button>
      </div>

      <!-- WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT: AUDIT LOGS TABLE -->
        <div class="panel-card">
          <div class="filter-toolbar">
            <div class="mini-search">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="tableSearchInput" placeholder="Search by user, action, module or details..." onkeyup="onSearch(this.value)">
            </div>
            <select class="filter-select" id="userFilter" onchange="onFilterChange()">
              <option value="All">All Users</option>
            </select>
            <select class="filter-select" id="moduleFilter" onchange="onFilterChange()">
              <option value="All">All Modules</option>
            </select>
            <select class="filter-select" id="actionFilter" onchange="onFilterChange()">
              <option value="All">All Actions</option>
              <option value="Create">Create</option>
              <option value="Update">Update</option>
              <option value="Permission">Permission</option>
              <option value="Delete">Delete</option>
              <option value="Login">Login</option>
              <option value="System">System</option>
            </select>
            <select class="filter-select" id="statusFilter" onchange="onFilterChange()">
              <option value="All">All Status</option>
              <option value="Success">Success</option>
              <option value="Failed">Failed</option>
            </select>
            <button class="btn-clear" onclick="clearFilters()">
              <i class="fa-solid fa-filter-circle-xmark"></i> Clear Filters
            </button>
          </div>

          <div class="table-wrap">
            <table class="al-table">
              <thead>
                <tr>
                  <th>Date & Time</th>
                  <th>User</th>
                  <th>Action</th>
                  <th>Module</th>
                  <th>Details</th>
                  <th>IP Address</th>
                  <th>Status</th>
                  <th></th>
                </tr>
              </thead>
              <tbody id="logsBody"></tbody>
            </table>
          </div>

          <div class="pagination-row">
            <div id="pgSummary">Showing 1 – 7 of 2,845 logs</div>
            <div class="pg-btns" id="pgControls"></div>
          </div>
        </div>

        <!-- RIGHT: LOG DETAILS -->
        <div class="panel-card">
          <div class="details-head">
            <i class="fa-regular fa-file-lines"></i> Log Details
          </div>
          <div class="ld-list" id="logDetailsBody"></div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allLogs = [];
    let activeCategory = 'All';
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 7;
    let selectedLogId = null;

    function actionMeta(action) {
      if (action === 'Create') return { cls: 'act-create', icon: 'fa-plus', label: 'Create' };
      if (action === 'Update') return { cls: 'act-update', icon: 'fa-pen', label: 'Update' };
      if (action === 'Permission') return { cls: 'act-permission', icon: 'fa-shield-halved', label: 'Permission' };
      if (action === 'Delete') return { cls: 'act-delete', icon: 'fa-trash-can', label: 'Delete' };
      if (action === 'Login') return { cls: 'act-login', icon: 'fa-arrow-right-to-bracket', label: 'Login' };
      return { cls: 'act-system', icon: 'fa-gear', label: 'System' };
    }

    function switchCategory(btn, cat) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeCategory = cat;
      currentPage = 1;
      renderLogs();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      renderLogs();
    }

    function onFilterChange() {
      currentPage = 1;
      renderLogs();
    }

    function clearFilters() {
      searchTerm = '';
      document.getElementById('topSearchInput').value = '';
      document.getElementById('tableSearchInput').value = '';
      document.getElementById('userFilter').value = 'All';
      document.getElementById('moduleFilter').value = 'All';
      document.getElementById('actionFilter').value = 'All';
      document.getElementById('statusFilter').value = 'All';
      switchCategory(document.querySelector('.tab-btn'), 'All');
    }

    function getFilteredLogs() {
      const u = document.getElementById('userFilter').value;
      const m = document.getElementById('moduleFilter').value;
      const a = document.getElementById('actionFilter').value;
      const s = document.getElementById('statusFilter').value;

      return allLogs.filter(l => {
        if (activeCategory !== 'All' && l.category !== activeCategory) return false;
        if (u !== 'All' && l.userName !== u) return false;
        if (m !== 'All' && l.module !== m) return false;
        if (a !== 'All' && l.action !== a) return false;
        if (s !== 'All' && l.status !== s) return false;
        if (searchTerm) {
          const hay = `${l.userName} ${l.userEmail} ${l.action} ${l.module} ${l.details} ${l.ipAddress}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
    }

    function selectLog(id) {
      selectedLogId = id;
      renderLogs();
    }

    function renderDetails(log) {
      const box = document.getElementById('logDetailsBody');
      if (!log) {
        box.innerHTML = '<div style="color:var(--text-muted);font-size:12px;">Select any log entry to inspect full details.</div>';
        return;
      }
      const am = actionMeta(log.action);
      const stCls = log.status === 'Success' ? 'st-success' : 'st-failed';
      const stIcon = log.status === 'Success' ? 'fa-check' : 'fa-xmark';
      box.innerHTML = `
        <div class="ld-row">
          <div class="ld-label">Action</div>
          <div class="ld-val"><span class="act-pill ${am.cls}"><i class="fa-solid ${am.icon}"></i> ${am.label}</span></div>
        </div>
        <div class="ld-row">
          <div class="ld-label">User</div>
          <div class="ld-val">
            <div class="user-cell">
              <span class="u-av" style="background:${log.avatarBg || '#DBEAFE'};color:${log.avatarColor || '#1D4ED8'};">${log.avatarCode}</span>
              <div>
                <div class="u-name">${log.userName}</div>
                <div class="u-email">${log.userEmail}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Date & Time</div>
          <div class="ld-val"><i class="fa-regular fa-calendar"></i> ${log.dateLabel}, ${log.timeLabel}</div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Module</div>
          <div class="ld-val"><i class="fa-solid fa-layer-group"></i> ${log.module}</div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Details</div>
          <div class="ld-val"><i class="fa-regular fa-file-lines"></i> <span>${log.details}</span></div>
        </div>
        <div class="ld-row">
          <div class="ld-label">IP Address</div>
          <div class="ld-val"><i class="fa-solid fa-location-dot"></i> ${log.ipAddress}</div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Device</div>
          <div class="ld-val"><i class="fa-solid fa-desktop"></i> ${log.device}</div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Browser</div>
          <div class="ld-val"><i class="fa-solid fa-globe"></i> ${log.browser}</div>
        </div>
        <div class="ld-row">
          <div class="ld-label">Status</div>
          <div class="ld-val"><span class="st-pill ${stCls}"><i class="fa-solid ${stIcon}"></i> ${log.status}</span></div>
        </div>
      `;
    }

    function renderLogs() {
      const filtered = getFilteredLogs();
      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      if (!selectedLogId || !filtered.some(x => x._id === selectedLogId)) {
        selectedLogId = pageRows.length ? pageRows[0]._id : null;
      }

      const tbody = document.getElementById('logsBody');
      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching audit log entries found.</td></tr>'
        : pageRows.map(l => {
          const am = actionMeta(l.action);
          const stCls = l.status === 'Success' ? 'st-success' : 'st-failed';
          const stIcon = l.status === 'Success' ? 'fa-check' : 'fa-xmark';
          const isSel = l._id === selectedLogId ? 'selected-row' : '';
          return `
            <tr class="${isSel}" onclick="selectLog('${l._id}')">
              <td>
                <div class="dt-main">${l.dateLabel}</div>
                <div class="dt-time">${l.timeLabel}</div>
              </td>
              <td>
                <div class="user-cell">
                  <span class="u-av" style="background:${l.avatarBg || '#DBEAFE'};color:${l.avatarColor || '#1D4ED8'};">${l.avatarCode}</span>
                  <div>
                    <div class="u-name">${l.userName}</div>
                    <div class="u-email">${l.userEmail}</div>
                  </div>
                </div>
              </td>
              <td><span class="act-pill ${am.cls}"><i class="fa-solid ${am.icon}"></i> ${am.label}</span></td>
              <td style="font-weight:600;white-space:nowrap;">${l.module}</td>
              <td><div class="details-cell">${l.details}</div></td>
              <td><span class="ip-cell">${l.ipAddress}</span></td>
              <td><span class="st-pill ${stCls}"><i class="fa-solid ${stIcon}"></i> ${l.status}</span></td>
              <td><i class="fa-solid fa-ellipsis-vertical" style="color:var(--text-muted);"></i></td>
            </tr>
          `;
        }).join('');

      const activeLog = filtered.find(x => x._id === selectedLogId) || null;
      renderDetails(activeLog);

      const isDefaultView = activeCategory === 'All' && !searchTerm
        && document.getElementById('userFilter').value === 'All'
        && document.getElementById('moduleFilter').value === 'All'
        && document.getElementById('actionFilter').value === 'All'
        && document.getElementById('statusFilter').value === 'All';

      const dispTotal = isDefaultView ? document.getElementById('kpiTotal').textContent : total;
      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${dispTotal} logs`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderLogs(); }

    function populateFilterOptions(logs) {
      const users = [...new Set(logs.map(l => l.userName))];
      const mods = [...new Set(logs.map(l => l.module))];
      const uSel = document.getElementById('userFilter');
      const mSel = document.getElementById('moduleFilter');
      uSel.innerHTML = '<option value="All">All Users</option>' + users.map(u => `<option value="${u}">${u}</option>`).join('');
      mSel.innerHTML = '<option value="All">All Modules</option>' + mods.map(m => `<option value="${m}">${m}</option>`).join('');
    }

    function exportLogsCSV() {
      const rows = getFilteredLogs();
      const headers = ['Date', 'Time', 'User', 'Email', 'Action', 'Module', 'Details', 'IP Address', 'Device', 'Browser', 'Status'];
      const csv = [
        headers.join(','),
        ...rows.map(r => [r.dateLabel, r.timeLabel, r.userName, r.userEmail, r.action, r.module, r.details, r.ipAddress, r.device, r.browser, r.status].map(v => `"${v}"`).join(','))
      ].join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'edurup-audit-logs.csv';
      a.click();
      showToast('Exported audit logs CSV');
    }

    function loadAuditLogs() {
      fetch('/api/admin/audit-logs')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allLogs = res.logs || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalActivities.toLocaleString();
              document.getElementById('kpiLogins').textContent = res.kpis.userLogins.toLocaleString();
              document.getElementById('kpiData').textContent = res.kpis.dataChanges.toLocaleString();
              document.getElementById('kpiPerms').textContent = res.kpis.permissionChanges.toLocaleString();
            }
            populateFilterOptions(allLogs);
            renderLogs();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadAuditLogs);
  </script>
</body>
</html>
"""

for fname in [
    'admin-audit-logs.html',
    'admin-settings-audit-logs.html',
    'audit-logs.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-audit-logs.html and aliases successfully!")
