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
  <title>Users & Access | Settings & Access | Edurup Learning</title>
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
      gap: 9px;
      flex-wrap: wrap;
    }

    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-outline:hover { background: #F8FAFC; }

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
      grid-template-columns: 1.95fr 0.95fr;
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
      padding: 16px 18px;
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
      width: 240px;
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

    .subfilter-bar {
      display: none;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 12px;
      padding: 8px 10px;
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 10px;
    }
    .subfilter-bar.show { display: flex; }

    .chip-btn {
      padding: 5px 11px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      color: var(--text-muted);
    }
    .chip-btn.active {
      background: #EFF6FF;
      border-color: #93C5FD;
      color: #1D4ED8;
    }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .ua-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .ua-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .ua-table td {
      padding: 10.5px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .user-cell {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .u-av {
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

    .u-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .u-email { font-size: 11px; color: var(--text-muted); }

    .role-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 3.5px 10px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .st-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .st-active { background: #DCFCE7; color: #15803D; }
    .st-inactive { background: #F1F5F9; color: #64748B; }
    .st-dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; }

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
    .head-link {
      font-size: 12px;
      font-weight: 700;
      color: var(--primary);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }

    .role-sum-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
    }
    .role-sum-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 6px 8px;
      border-radius: 8px;
      font-size: 12.5px;
      cursor: pointer;
      transition: background 0.12s;
    }
    .role-sum-row:hover { background: #F8FAFC; }
    .role-sum-left { display: flex; align-items: center; gap: 9px; font-weight: 600; color: var(--text-main); }
    .role-sum-left i { width: 16px; text-align: center; }
    .role-sum-count { font-weight: 800; color: var(--text-main); }

    .qa-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }
    .qa-btn {
      padding: 9px 10px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 7px;
      transition: all 0.15s;
    }
    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn i { color: var(--primary); }

    .activity-list {
      display: flex;
      flex-direction: column;
      gap: 11px;
    }
    .act-item {
      display: flex;
      align-items: flex-start;
      gap: 10px;
    }
    .act-icon {
      width: 26px;
      height: 26px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      flex-shrink: 0;
    }
    .act-txt { font-size: 12px; font-weight: 700; color: var(--text-main); line-height: 1.3; }
    .act-time { font-size: 11px; color: var(--text-muted); margin-top: 2px; }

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
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select { padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px; font-size: 12.5px; outline: none; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, batches, users..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('42 active platform accounts across 10 roles')" title="Notifications">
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
        <span class="current">Users & Access</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-users-gear"></i>
          </div>
          <div class="page-title-text">
            <h1>Users & Access</h1>
            <p>Manage platform users, roles, permissions and access control across Edurup Learning.</p>
          </div>
        </div>

        <div class="header-actions">
          <button class="btn-outline" onclick="window.location.href='admin-roles-permissions.html'">
            <i class="fa-solid fa-layer-group"></i> Manage Roles
          </button>
          <button class="btn-outline" onclick="window.location.href='admin-security.html'">
            <i class="fa-solid fa-lock"></i> Access Control
          </button>
          <button class="btn-primary" onclick="openAddUserModal()">
            <i class="fa-solid fa-plus"></i> Add User
          </button>
        </div>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotalUsers">48</div>
            <div class="kpi-lbl">Total Users</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-user-check"></i></div>
          <div>
            <div class="kpi-val" id="kpiActiveUsers">42</div>
            <div class="kpi-lbl">Active Users</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-users-slash"></i></div>
          <div>
            <div class="kpi-val" id="kpiInactiveUsers">6</div>
            <div class="kpi-lbl">Inactive Users</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-shield-halved"></i></div>
          <div>
            <div class="kpi-val" id="kpiRoles">10</div>
            <div class="kpi-lbl">User Roles</div>
          </div>
        </div>
      </div>

      <!-- WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COL -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchTab(this, 'all')">
              <i class="fa-solid fa-users"></i> All Users (<span id="tabAllCount">48</span>)
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'role')">
              <i class="fa-solid fa-user-tag"></i> By Role
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'status')">
              <i class="fa-solid fa-shield-halved"></i> By Status
            </button>
            <button class="tab-btn" onclick="switchTab(this, 'summary')">
              <i class="fa-solid fa-chart-simple"></i> Access Summary
            </button>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-users"></i> Users (<span id="tblTotalCount">48</span>)</div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search users by name, email or role..." onkeyup="onSearch(this.value)">
                </div>
                <button class="btn-filter" onclick="cycleStatusFilter()">
                  <i class="fa-solid fa-filter"></i> <span id="filterLbl">Filters</span>
                </button>
              </div>
            </div>

            <div class="subfilter-bar" id="subfilterBar"></div>

            <div class="table-wrap">
              <table class="ua-table">
                <thead>
                  <tr>
                    <th style="width:30px;"><input type="checkbox" onchange="toggleSelectAll(this.checked)"></th>
                    <th>User <i class="fa-solid fa-sort" style="font-size:10px;opacity:0.5;"></i></th>
                    <th>Role</th>
                    <th>Department</th>
                    <th>Status</th>
                    <th>Last Login</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="usersBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 7 of 48 users</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COL -->
        <div class="right-col">

          <!-- Role Summary -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:8px;">
              <div class="card-title"><i class="fa-solid fa-users-rectangle"></i> Role Summary</div>
              <a href="admin-roles-permissions.html" class="head-link">View Roles <i class="fa-solid fa-arrow-right"></i></a>
            </div>
            <div class="role-sum-list" id="roleSummaryList"></div>
          </div>

          <!-- Quick Actions -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
            </div>
            <div class="qa-grid-2">
              <button class="qa-btn" onclick="openAddUserModal()"><i class="fa-solid fa-plus"></i> Add User</button>
              <button class="qa-btn" onclick="window.location.href='admin-roles-permissions.html'"><i class="fa-solid fa-layer-group"></i> Manage Roles</button>
              <button class="qa-btn" onclick="window.location.href='admin-roles-permissions.html'"><i class="fa-solid fa-key"></i> Set Permissions</button>
              <button class="qa-btn" onclick="showToast('Bulk user CSV import template ready')"><i class="fa-solid fa-arrow-up-from-bracket"></i> Bulk Upload</button>
            </div>
          </div>

          <!-- Recent Access Activity -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:10px;">
              <div class="card-title"><i class="fa-regular fa-clock"></i> Recent Access Activity</div>
              <a href="admin-audit-logs.html" class="head-link">View Logs <i class="fa-solid fa-arrow-right"></i></a>
            </div>
            <div class="activity-list" id="recentActivityList"></div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ADD / EDIT USER MODAL -->
  <div class="modal-backdrop" id="userModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle" style="font-size:16px;font-weight:800;">Add User</h3>
        <button class="modal-close" onclick="closeModal('userModal')">&times;</button>
      </div>
      <input type="hidden" id="editUserId">
      <div class="m-field">
        <label>Full Name *</label>
        <input type="text" id="uName" placeholder="e.g., Arjun S">
      </div>
      <div class="m-field">
        <label>Email Address *</label>
        <input type="email" id="uEmail" placeholder="e.g., arjun@edurup.in">
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Role</label>
          <select id="uRole">
            <option value="Super Admin">Super Admin</option>
            <option value="Admin" selected>Admin</option>
            <option value="Trainer">Trainer</option>
            <option value="Sales Executive">Sales Executive</option>
            <option value="Mentor">Mentor</option>
            <option value="Student">Student</option>
            <option value="Company Partner">Company Partner</option>
          </select>
        </div>
        <div class="m-field">
          <label>Department</label>
          <input type="text" id="uDept" value="Academics">
        </div>
      </div>
      <div class="m-field">
        <label>Account Status</label>
        <select id="uStatus">
          <option value="Active">Active</option>
          <option value="Inactive">Inactive</option>
        </select>
      </div>
      <div style="display:flex;justify-content:space-between;gap:8px;margin-top:6px;">
        <button class="btn-filter" id="deleteUserBtn" style="display:none;color:#DC2626;border-color:#FECACA;" onclick="deleteEditingUser()">Delete</button>
        <div style="display:flex;gap:8px;margin-left:auto;">
          <button class="btn-filter" onclick="closeModal('userModal')">Cancel</button>
          <button class="btn-primary" onclick="saveUser()">Save User</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allUsers = [];
    let roleSummaryData = [];
    let activeTab = 'all';
    let roleFilter = 'All';
    let statusFilter = 'All';
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 7;

    const ROLE_META = {
      'Super Admin': { bg: '#F3E8FF', color: '#7C3AED', icon: 'fa-crown' },
      'Admin': { bg: '#DBEAFE', color: '#2563EB', icon: 'fa-shield-halved' },
      'Trainer': { bg: '#E0E7FF', color: '#4F46E5', icon: 'fa-graduation-cap' },
      'Sales Executive': { bg: '#FFEDD5', color: '#D97706', icon: 'fa-chart-simple' },
      'Mentor': { bg: '#EDE9FE', color: '#7C3AED', icon: 'fa-users' },
      'Student': { bg: '#DCFCE7', color: '#16A34A', icon: 'fa-user-graduate' },
      'Company Partner': { bg: '#E0F2FE', color: '#0284C7', icon: 'fa-building' }
    };

    function switchTab(btn, mode) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = mode;
      currentPage = 1;

      const bar = document.getElementById('subfilterBar');
      if (mode === 'role') {
        bar.classList.add('show');
        const roles = ['All', 'Super Admin', 'Admin', 'Trainer', 'Sales Executive', 'Mentor', 'Student', 'Company Partner'];
        bar.innerHTML = roles.map(r => `<button class="chip-btn ${roleFilter === r ? 'active' : ''}" onclick="setRoleFilter('${r}')">${r}</button>`).join('');
      } else if (mode === 'status') {
        bar.classList.add('show');
        bar.innerHTML = ['All', 'Active', 'Inactive'].map(s => `<button class="chip-btn ${statusFilter === s ? 'active' : ''}" onclick="setStatusFilter('${s}')">${s}</button>`).join('');
      } else if (mode === 'summary') {
        bar.classList.add('show');
        bar.innerHTML = '<span style="font-size:12px;color:var(--text-muted);font-weight:600;">42 Active • 6 Inactive • 10 Role Templates configured • 2FA enforced for Super Admin & Admin</span>';
      } else {
        roleFilter = 'All';
        statusFilter = 'All';
        bar.classList.remove('show');
      }
      renderUsers();
    }

    function setRoleFilter(r) {
      roleFilter = r;
      currentPage = 1;
      switchTab(document.querySelectorAll('.tab-btn')[1], 'role');
    }

    function setStatusFilter(s) {
      statusFilter = s;
      currentPage = 1;
      switchTab(document.querySelectorAll('.tab-btn')[2], 'status');
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      renderUsers();
    }

    function cycleStatusFilter() {
      const order = ['All', 'Active', 'Inactive'];
      statusFilter = order[(order.indexOf(statusFilter) + 1) % order.length];
      document.getElementById('filterLbl').textContent = statusFilter === 'All' ? 'Filters' : statusFilter;
      currentPage = 1;
      renderUsers();
    }

    function toggleSelectAll(checked) {
      document.querySelectorAll('.u-row-chk').forEach(c => { c.checked = checked; });
    }

    function renderUsers() {
      const filtered = allUsers.filter(u => {
        if (roleFilter !== 'All' && u.role !== roleFilter) return false;
        if (statusFilter !== 'All' && u.status !== statusFilter) return false;
        if (searchTerm) {
          const hay = `${u.name} ${u.email} ${u.role} ${u.department} ${u.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      const tbody = document.getElementById('usersBody');
      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="7" style="text-align:center;padding:24px;color:var(--text-muted);">No matching users found.</td></tr>'
        : pageRows.map(u => {
          const rm = ROLE_META[u.role] || ROLE_META['Admin'];
          const stCls = u.status === 'Active' ? 'st-active' : 'st-inactive';
          return `
            <tr>
              <td><input type="checkbox" class="u-row-chk"></td>
              <td>
                <div class="user-cell">
                  <span class="u-av" style="background:${u.avatarBg || '#DBEAFE'};color:${u.avatarColor || '#1D4ED8'};">${u.avatarCode}</span>
                  <div>
                    <div class="u-name">${u.name}</div>
                    <div class="u-email">${u.email}</div>
                  </div>
                </div>
              </td>
              <td><span class="role-pill" style="background:${rm.bg};color:${rm.color};"><i class="fa-solid ${rm.icon}"></i> ${u.role}</span></td>
              <td style="font-weight:600;">${u.department}</td>
              <td>
                <span class="st-pill ${stCls}" title="Click to toggle status" onclick="toggleUserStatus('${u._id}', '${u.status}')">
                  <span class="st-dot"></span> ${u.status}
                </span>
              </td>
              <td>
                <div style="font-weight:600;font-size:11.5px;">${u.lastLoginDate}</div>
                <div style="font-size:10.5px;color:var(--text-muted);">${u.lastLoginTime}</div>
              </td>
              <td>
                <button class="act-btn" title="Edit User" onclick="openEditUserModal('${u._id}')"><i class="fa-solid fa-pen"></i></button>
                <button class="act-btn" title="More Options" onclick="openEditUserModal('${u._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
              </td>
            </tr>
          `;
        }).join('');

      const isUnfiltered = roleFilter === 'All' && statusFilter === 'All' && !searchTerm;
      const dispTotal = isUnfiltered ? document.getElementById('kpiTotalUsers').textContent : total;
      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${dispTotal} users`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderUsers(); }

    function toggleUserStatus(id, currentStatus) {
      const nextStatus = currentStatus === 'Active' ? 'Inactive' : 'Active';
      fetch(`/api/admin/users-access/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: nextStatus })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast(res.message);
          loadUsersAccess();
        }
      });
    }

    function openAddUserModal() {
      document.getElementById('modalTitle').textContent = 'Add User';
      document.getElementById('editUserId').value = '';
      document.getElementById('uName').value = '';
      document.getElementById('uEmail').value = '';
      document.getElementById('uRole').value = 'Admin';
      document.getElementById('uDept').value = 'Academics';
      document.getElementById('uStatus').value = 'Active';
      document.getElementById('deleteUserBtn').style.display = 'none';
      document.getElementById('userModal').classList.add('open');
    }

    function openEditUserModal(id) {
      const u = allUsers.find(x => x._id === id);
      if (!u) return;
      document.getElementById('modalTitle').textContent = `Edit User – ${u.name}`;
      document.getElementById('editUserId').value = u._id;
      document.getElementById('uName').value = u.name;
      document.getElementById('uEmail').value = u.email;
      document.getElementById('uRole').value = u.role;
      document.getElementById('uDept').value = u.department;
      document.getElementById('uStatus').value = u.status;
      document.getElementById('deleteUserBtn').style.display = 'inline-flex';
      document.getElementById('userModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function saveUser() {
      const id = document.getElementById('editUserId').value;
      const payload = {
        name: document.getElementById('uName').value.trim(),
        email: document.getElementById('uEmail').value.trim(),
        role: document.getElementById('uRole').value,
        department: document.getElementById('uDept').value.trim(),
        status: document.getElementById('uStatus').value
      };
      if (!payload.name || !payload.email) {
        showToast('Name and email are required');
        return;
      }

      const url = id ? `/api/admin/users-access/${id}` : '/api/admin/users-access/create';
      const method = id ? 'PUT' : 'POST';
      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('userModal');
          showToast(res.message);
          loadUsersAccess();
        }
      });
    }

    function deleteEditingUser() {
      const id = document.getElementById('editUserId').value;
      if (!id) return;
      fetch(`/api/admin/users-access/${id}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            closeModal('userModal');
            showToast(res.message);
            loadUsersAccess();
          }
        });
    }

    function renderRoleSummary(items) {
      document.getElementById('roleSummaryList').innerHTML = (items || []).map(item => {
        const rm = ROLE_META[item.role] || ROLE_META['Admin'];
        return `
          <div class="role-sum-row" onclick="setRoleFilter('${item.role}')">
            <span class="role-sum-left"><i class="fa-solid ${rm.icon}" style="color:${rm.color};"></i> ${item.role}</span>
            <span class="role-sum-count">${item.count}</span>
          </div>
        `;
      }).join('');
    }

    function renderRecentActivity(items) {
      const box = document.getElementById('recentActivityList');
      box.innerHTML = (items || []).map(a => {
        const iconBg = a.type === 'role' ? '#FEF3C7' : '#DCFCE7';
        const iconColor = a.type === 'role' ? '#D97706' : '#16A34A';
        const iconCls = a.type === 'role' ? 'fa-key' : (a.type === 'added' ? 'fa-user-plus' : 'fa-arrow-right');
        return `
          <div class="act-item">
            <span class="act-icon" style="background:${iconBg};color:${iconColor};"><i class="fa-solid ${iconCls}"></i></span>
            <div>
              <div class="act-txt">${a.text}</div>
              <div class="act-time">${a.time}</div>
            </div>
          </div>
        `;
      }).join('');
    }

    function loadUsersAccess() {
      fetch('/api/admin/users-access')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allUsers = res.users || [];
            if (res.kpis) {
              document.getElementById('kpiTotalUsers').textContent = res.kpis.totalUsers;
              document.getElementById('kpiActiveUsers').textContent = res.kpis.activeUsers;
              document.getElementById('kpiInactiveUsers').textContent = res.kpis.inactiveUsers;
              document.getElementById('kpiRoles').textContent = res.kpis.userRoles;
              document.getElementById('tabAllCount').textContent = res.kpis.totalUsers;
              document.getElementById('tblTotalCount').textContent = res.kpis.totalUsers;
            }
            if (res.roleSummary) renderRoleSummary(res.roleSummary);
            if (res.recentActivity) renderRecentActivity(res.recentActivity);
            renderUsers();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadUsersAccess);
  </script>
</body>
</html>
"""

for fname in [
    'admin-users-access.html',
    'admin-settings-users.html',
    'users-access.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-users-access.html and aliases successfully!")
