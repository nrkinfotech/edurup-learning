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
  <title>Applications | Companies & Mentors | Edurup Learning</title>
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
      gap: 13px;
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
    .ki-red { background: #FEE2E2; color: #DC2626; }

    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; margin-top: 2px; }

    /* Tabs + Add Application */
    .tabs-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }
    .tabs-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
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

    /* Filter Toolbar */
    .filter-toolbar {
      display: grid;
      grid-template-columns: 1.4fr 1fr 1fr 1fr 1.1fr;
      gap: 10px;
      align-items: end;
    }
    @media (max-width: 1120px) { .filter-toolbar { grid-template-columns: 1fr 1fr; } }
    .f-group { display: flex; flex-direction: column; gap: 3px; }
    .f-group label { font-size: 10.5px; font-weight: 700; color: var(--text-muted); }
    .mini-search { position: relative; }
    .mini-search i { position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: var(--text-sub); font-size: 12px; }
    .mini-search input, .f-select {
      width: 100%;
      padding: 8px 11px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      font-size: 12px;
      font-weight: 600;
      outline: none;
    }
    .mini-search input { padding-left: 31px; }

    /* Master-Detail */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.45fr 0.95fr;
      gap: 15px;
      align-items: start;
    }
    @media (max-width: 1180px) { .workspace-grid { grid-template-columns: 1fr; } }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px 17px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      min-width: 0;
    }

    .table-wrap { overflow-x: auto; }
    .ap-table { width: 100%; border-collapse: collapse; font-size: 12px; text-align: left; }
    .ap-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 8px 7px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }
    .ap-table tbody tr { cursor: pointer; transition: background 0.12s; }
    .ap-table tbody tr:hover { background: #F8FAFC; }
    .ap-table tbody tr.selected-row { background: #EFF6FF; }
    .ap-table td {
      padding: 10px 7px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .app-cell { display: flex; align-items: center; gap: 9px; }
    .app-av {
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
    .app-name { font-weight: 700; font-size: 12.5px; color: var(--text-main); }
    .app-email { font-size: 10.5px; color: var(--text-muted); }

    .type-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .tp-comp { background: #DBEAFE; color: #1D4ED8; }
    .tp-men { background: #F3E8FF; color: #7C3AED; }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .st-approved { background: #DCFCE7; color: #15803D; }
    .st-review { background: #FEF3C7; color: #B45309; }
    .st-shortlisted { background: #F3E8FF; color: #7C3AED; }
    .st-rejected { background: #FEE2E2; color: #DC2626; }

    .pagination-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 13px;
      font-size: 12px;
      color: var(--text-muted);
      flex-wrap: wrap;
      gap: 10px;
    }
    .pg-btns { display: flex; gap: 4px; align-items: center; }
    .pg-btn {
      width: 28px;
      height: 28px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .pg-btn.active { background: var(--primary); border-color: var(--primary); color: #FFFFFF; }

    /* Right Detail Card */
    .det-hero {
      display: flex;
      align-items: flex-start;
      gap: 12px;
      margin-bottom: 12px;
    }
    .det-av {
      width: 54px;
      height: 54px;
      border-radius: 50%;
      font-size: 18px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .det-top-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 6px;
    }
    .det-name { font-size: 17px; font-weight: 800; color: var(--text-main); }
    .det-contact-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 5px 10px;
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 600;
    }
    .det-contact-grid div { display: flex; align-items: center; gap: 6px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .det-contact-grid i { color: #2563EB; width: 12px; }

    .subtabs-row {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }
    .subtab-btn {
      padding: 6.5px 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .subtab-btn.active { background: var(--primary); border-color: var(--primary); color: #FFFFFF; }

    .det-kv-list { display: flex; flex-direction: column; gap: 9px; margin-bottom: 14px; }
    .det-kv {
      display: grid;
      grid-template-columns: 145px 1fr;
      gap: 8px;
      font-size: 12px;
      align-items: start;
    }
    .det-k { color: var(--text-muted); font-weight: 600; display: flex; align-items: center; gap: 7px; }
    .det-v { color: var(--text-main); font-weight: 600; line-height: 1.4; }
    .tag-wrap { display: flex; flex-wrap: wrap; gap: 5px; }
    .exp-tag {
      padding: 2.5px 8px;
      border-radius: 6px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 10.5px;
      font-weight: 700;
    }

    .det-actions {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
      padding-top: 12px;
      border-top: 1px solid var(--border-light);
    }
    .act-action-btn {
      padding: 8px 6px;
      border-radius: 9px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      border: 1px solid transparent;
    }
    .ab-approve { background: #DCFCE7; color: #15803D; border-color: #BBF7D0; }
    .ab-shortlist { background: #F3E8FF; color: #7C3AED; border-color: #DDD6FE; }
    .ab-info { background: #EFF6FF; color: #1D4ED8; border-color: #BFDBFE; }
    .ab-reject { background: #FEE2E2; color: #DC2626; border-color: #FECACA; }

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
      max-width: 500px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 11px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 4px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select, .m-field textarea {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
      font-family: inherit;
    }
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
          <input type="text" id="topSearchInput" placeholder="Search companies, mentors, applications..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('38 partner & mentor applications under review')" title="Notifications">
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
        <span class="current">Applications</span>
      </div>

      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-chart-simple"></i>
        </div>
        <div class="page-title-text">
          <h1>Applications</h1>
          <p>Manage and review applications from companies for partnerships and professionals for mentorship.</p>
        </div>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid-6">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl">Total Applications</div>
            <div class="kpi-val" id="kTotal">128</div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-check"></i></div>
          <div>
            <div class="kpi-lbl">Approved</div>
            <div class="kpi-val" id="kApproved">46</div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-regular fa-clock"></i></div>
          <div>
            <div class="kpi-lbl">Under Review</div>
            <div class="kpi-val" id="kReview">38</div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-list-ul"></i></div>
          <div>
            <div class="kpi-lbl">Shortlisted</div>
            <div class="kpi-val" id="kShort">18</div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-red"><i class="fa-solid fa-xmark"></i></div>
          <div>
            <div class="kpi-lbl">Rejected</div>
            <div class="kpi-val" id="kReject">14</div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-handshake"></i></div>
          <div>
            <div class="kpi-lbl">Active Partnerships</div>
            <div class="kpi-val" id="kPartner">22</div>
          </div>
        </div>
      </div>

      <!-- TABS + CTA -->
      <div class="tabs-bar">
        <div class="tabs-row">
          <button class="tab-btn active" onclick="switchTab(this, 'All')">
            <i class="fa-solid fa-table-cells-large"></i> All Applications (<span id="tAll">128</span>)
          </button>
          <button class="tab-btn" onclick="switchTab(this, 'Company')">
            <i class="fa-regular fa-building"></i> Company Applications (<span id="tComp">56</span>)
          </button>
          <button class="tab-btn" onclick="switchTab(this, 'Mentor')">
            <i class="fa-solid fa-users"></i> Mentor Applications (<span id="tMen">72</span>)
          </button>
        </div>
        <button class="btn-primary" onclick="openAddModal()">
          <i class="fa-solid fa-plus"></i> Add Application
        </button>
      </div>

      <!-- FILTER BAR -->
      <div class="filter-toolbar">
        <div class="mini-search">
          <i class="fa-solid fa-magnifying-glass"></i>
          <input type="text" id="tableSearchInput" placeholder="Search by name, company, email..." onkeyup="onSearch(this.value)">
        </div>
        <div class="f-group">
          <label>Application Type</label>
          <select class="f-select" id="typeFilter" onchange="onFilterChange()">
            <option value="All">All Types</option>
            <option value="Company">Company</option>
            <option value="Mentor">Mentor</option>
          </select>
        </div>
        <div class="f-group">
          <label>Status</label>
          <select class="f-select" id="statusFilter" onchange="onFilterChange()">
            <option value="All">All Statuses</option>
            <option value="Approved">Approved</option>
            <option value="Under Review">Under Review</option>
            <option value="Shortlisted">Shortlisted</option>
            <option value="Rejected">Rejected</option>
          </select>
        </div>
        <div class="f-group">
          <label>Industry / Expertise</label>
          <select class="f-select" id="indFilter" onchange="onFilterChange()">
            <option value="All">All</option>
            <option value="IT Services">IT Services</option>
            <option value="Data Science">Data Science, AI</option>
            <option value="Digital Marketing">Digital Marketing</option>
            <option value="Software Development">Software Development</option>
            <option value="Data Analytics">Data Analytics</option>
          </select>
        </div>
        <div class="f-group">
          <label>Date Range</label>
          <select class="f-select" onchange="showToast('Date range: ' + this.value)">
            <option>Dec 1, 2026 – Dec 16, 2026</option>
            <option>Last 30 Days</option>
          </select>
        </div>
      </div>

      <!-- MASTER-DETAIL -->
      <div class="workspace-grid">

        <!-- LEFT TABLE -->
        <div class="panel-card">
          <div class="table-wrap">
            <table class="ap-table">
              <thead>
                <tr>
                  <th style="width:28px;"><input type="checkbox" onchange="toggleSelectAll(this.checked)"></th>
                  <th>Applicant / Company</th>
                  <th>Type</th>
                  <th>Industry / Expertise</th>
                  <th>Applied On</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody id="appsBody"></tbody>
            </table>
          </div>
          <div class="pagination-row">
            <div id="pgSummary">Showing 1 – 8 of 128 applications</div>
            <div class="pg-btns" id="pgControls"></div>
          </div>
        </div>

        <!-- RIGHT DETAIL -->
        <div class="panel-card" id="detailCard"></div>

      </div>

    </div>
  </main>

  <!-- ADD APPLICATION MODAL -->
  <div class="modal-backdrop" id="addModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Add Company / Mentor Application</h3>
        <button class="modal-close" onclick="closeModal('addModal')">&times;</button>
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Application Type</label>
          <select id="aType">
            <option value="Mentor">Mentor Application</option>
            <option value="Company">Company Application</option>
          </select>
        </div>
        <div class="m-field">
          <label>Applicant / Company Name *</label>
          <input type="text" id="aName" placeholder="e.g., Anik Dasgupta">
        </div>
        <div class="m-field">
          <label>Email *</label>
          <input type="email" id="aEmail" placeholder="name@company.com">
        </div>
        <div class="m-field">
          <label>Phone</label>
          <input type="text" id="aPhone" value="+91 98765 43210">
        </div>
        <div class="m-field">
          <label>Industry / Expertise</label>
          <input type="text" id="aInd" value="Data Science, AI">
        </div>
        <div class="m-field">
          <label>Current Company / Designation</label>
          <input type="text" id="aComp" value="Senior Data Scientist · Flipkart">
        </div>
      </div>
      <div class="m-field">
        <label>About / Proposal</label>
        <textarea rows="3" id="aProposal" placeholder="Short partnership or mentorship proposal..."></textarea>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:4px;">
        <button class="tab-btn" style="padding:8px 14px;" onclick="closeModal('addModal')">Cancel</button>
        <button class="btn-primary" onclick="saveNewApplication()">Submit Application</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allApps = [];
    let selectedId = null;
    let activeTab = 'All';
    let detailTab = 'details';
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 8;

    function switchTab(btn, type) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeTab = type;
      document.getElementById('typeFilter').value = type;
      currentPage = 1;
      renderTable();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      renderTable();
    }

    function onFilterChange() {
      activeTab = document.getElementById('typeFilter').value;
      currentPage = 1;
      renderTable();
    }

    function toggleSelectAll(checked) {
      document.querySelectorAll('.ap-chk').forEach(c => { c.checked = checked; });
    }

    function statusClass(s) {
      if (s === 'Approved') return 'st-approved';
      if (s === 'Shortlisted') return 'st-shortlisted';
      if (s === 'Rejected') return 'st-rejected';
      return 'st-review';
    }

    function getFilteredApps() {
      const tf = document.getElementById('typeFilter').value;
      const sf = document.getElementById('statusFilter').value;
      const indf = document.getElementById('indFilter').value;
      return allApps.filter(a => {
        if (tf !== 'All' && a.type !== tf) return false;
        if (sf !== 'All' && a.status !== sf) return false;
        if (indf !== 'All' && !a.industryOrExpertise.toLowerCase().includes(indf.toLowerCase())) return false;
        if (searchTerm) {
          const hay = `${a.name} ${a.email} ${a.company} ${a.industryOrExpertise} ${a.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
    }

    function selectApp(id) {
      selectedId = id;
      renderTable();
    }

    function setDetailTab(tab) {
      detailTab = tab;
      const current = allApps.find(x => x._id === selectedId);
      if (current) renderDetails(current);
    }

    function renderDetails(a) {
      const card = document.getElementById('detailCard');
      if (!a) {
        card.innerHTML = '<div style="padding:20px;color:var(--text-muted);font-size:12.5px;">Select an application row to view details.</div>';
        return;
      }

      let bodyHtml = '';
      if (detailTab === 'docs') {
        bodyHtml = `<div class="det-kv-list">${(a.documents || ['Profile.pdf']).map(d => `<div class="det-kv"><span class="det-k"><i class="fa-regular fa-file-pdf"></i> Document</span><span class="det-v">${d}</span></div>`).join('')}</div>`;
      } else if (detailTab === 'notes') {
        bodyHtml = `<div class="det-kv-list"><div class="det-kv"><span class="det-k"><i class="fa-regular fa-note-sticky"></i> Notes</span><span class="det-v">${a.internalNotes || 'No internal notes added yet.'}</span></div></div>`;
      } else if (detailTab === 'activity') {
        bodyHtml = `<div class="det-kv-list"><div class="det-kv"><span class="det-k"><i class="fa-regular fa-clock"></i> Applied</span><span class="det-v">${a.appliedOn} — Application received</span></div><div class="det-kv"><span class="det-k"><i class="fa-solid fa-check-double"></i> Status</span><span class="det-v">Currently marked as <strong>${a.status}</strong></span></div></div>`;
      } else {
        bodyHtml = `
          <div class="det-kv-list">
            <div class="det-kv"><span class="det-k"><i class="fa-solid fa-user-tie"></i> Current Designation</span><span class="det-v">${a.designation}</span></div>
            <div class="det-kv"><span class="det-k"><i class="fa-regular fa-building"></i> Current Company</span><span class="det-v">${a.company}</span></div>
            <div class="det-kv"><span class="det-k"><i class="fa-solid fa-briefcase"></i> Total Experience</span><span class="det-v">${a.experience}</span></div>
            <div class="det-kv">
              <span class="det-k"><i class="fa-solid fa-chart-simple"></i> Areas of Expertise</span>
              <span class="det-v tag-wrap">${(a.expertiseTags || []).map(t => `<span class="exp-tag">${t}</span>`).join('')}</span>
            </div>
            <div class="det-kv"><span class="det-k"><i class="fa-regular fa-calendar"></i> Availability</span><span class="det-v">${a.availability}</span></div>
            <div class="det-kv"><span class="det-k"><i class="fa-regular fa-file-lines"></i> About / Proposal</span><span class="det-v">${a.proposal}</span></div>
          </div>
        `;
      }

      const typeBadgeCls = a.type === 'Company' ? 'tp-comp' : 'tp-men';
      card.innerHTML = `
        <div class="det-hero">
          <span class="det-av" style="background:${a.avatarBg};color:${a.avatarColor};">${a.avatarCode}</span>
          <div style="flex:1;min-width:0;">
            <div class="det-top-row">
              <div class="det-name">${a.name}</div>
              <span class="type-pill ${typeBadgeCls}">${a.type} Application</span>
            </div>
            <div class="det-contact-grid">
              <div><i class="fa-regular fa-envelope"></i> ${a.email}</div>
              <div><i class="fa-solid fa-phone"></i> ${a.phone}</div>
              <div><i class="fa-solid fa-location-dot"></i> ${a.location}</div>
              <div><i class="fa-brands fa-linkedin"></i> ${a.profileUrl}</div>
            </div>
          </div>
        </div>

        <div class="subtabs-row">
          <button class="subtab-btn ${detailTab === 'details' ? 'active' : ''}" onclick="setDetailTab('details')"><i class="fa-regular fa-id-card"></i> Application Details</button>
          <button class="subtab-btn ${detailTab === 'docs' ? 'active' : ''}" onclick="setDetailTab('docs')"><i class="fa-regular fa-file-lines"></i> Documents (${(a.documents || []).length})</button>
          <button class="subtab-btn ${detailTab === 'notes' ? 'active' : ''}" onclick="setDetailTab('notes')"><i class="fa-regular fa-note-sticky"></i> Internal Notes</button>
          <button class="subtab-btn ${detailTab === 'activity' ? 'active' : ''}" onclick="setDetailTab('activity')"><i class="fa-solid fa-clock-rotate-left"></i> Activity</button>
        </div>

        ${bodyHtml}

        <div class="det-actions">
          <button class="act-action-btn ab-approve" onclick="updateStatus('${a._id}', 'Approved')"><i class="fa-solid fa-check"></i> Approve</button>
          <button class="act-action-btn ab-shortlist" onclick="updateStatus('${a._id}', 'Shortlisted')"><i class="fa-regular fa-bookmark"></i> Shortlist</button>
          <button class="act-action-btn ab-info" onclick="showToast('Information request sent to ${a.email}')"><i class="fa-regular fa-circle-question"></i> Request Info</button>
          <button class="act-action-btn ab-reject" onclick="updateStatus('${a._id}', 'Rejected')"><i class="fa-regular fa-circle-xmark"></i> Reject</button>
        </div>
      `;
    }

    function renderTable() {
      const filtered = getFilteredApps();
      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const rows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      if (!selectedId || !filtered.some(x => x._id === selectedId)) {
        selectedId = rows.length > 1 ? rows[1]._id : (rows.length ? rows[0]._id : null);
      }

      document.getElementById('appsBody').innerHTML = rows.length === 0
        ? '<tr><td colspan="6" style="text-align:center;padding:24px;color:var(--text-muted);">No matching applications found.</td></tr>'
        : rows.map(a => {
          const isSel = a._id === selectedId;
          return `
            <tr class="${isSel ? 'selected-row' : ''}" onclick="selectApp('${a._id}')">
              <td><input type="checkbox" class="ap-chk" ${isSel ? 'checked' : ''} onclick="event.stopPropagation()"></td>
              <td>
                <div class="app-cell">
                  <span class="app-av" style="background:${a.avatarBg};color:${a.avatarColor};">${a.avatarCode}</span>
                  <div>
                    <div class="app-name">${a.name}</div>
                    <div class="app-email">${a.email}</div>
                  </div>
                </div>
              </td>
              <td><span class="type-pill ${a.type === 'Company' ? 'tp-comp' : 'tp-men'}">${a.type}</span></td>
              <td style="font-weight:600;">${a.industryOrExpertise}</td>
              <td style="font-weight:600;color:var(--text-muted);">${a.appliedOn}</td>
              <td><span class="st-pill ${statusClass(a.status)}">${a.status}</span></td>
            </tr>
          `;
        }).join('');

      const active = filtered.find(x => x._id === selectedId) || null;
      renderDetails(active);

      const isDefault = document.getElementById('typeFilter').value === 'All' && document.getElementById('statusFilter').value === 'All' && document.getElementById('indFilter').value === 'All' && !searchTerm;
      const dispTotal = isDefault ? document.getElementById('kTotal').textContent : total;
      document.getElementById('pgSummary').textContent = `Showing ${total ? startIdx + 1 : 0} – ${startIdx + rows.length} of ${dispTotal} applications`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function updateStatus(id, status) {
      fetch(`/api/admin/company-mentor-applications/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast(res.message);
          loadApplications();
        }
      });
    }

    function openAddModal() {
      document.getElementById('aName').value = '';
      document.getElementById('aEmail').value = '';
      document.getElementById('aProposal').value = '';
      document.getElementById('addModal').classList.add('open');
    }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function saveNewApplication() {
      const name = document.getElementById('aName').value.trim();
      const email = document.getElementById('aEmail').value.trim();
      if (!name || !email) {
        showToast('Applicant name and email are required');
        return;
      }
      const compText = document.getElementById('aComp').value.trim();
      const parts = compText.split('·').map(s => s.trim());
      fetch('/api/admin/company-mentor-applications/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          type: document.getElementById('aType').value,
          name,
          email,
          phone: document.getElementById('aPhone').value.trim(),
          industryOrExpertise: document.getElementById('aInd').value.trim(),
          designation: parts[0] || 'Applicant',
          company: parts[1] || name,
          proposal: document.getElementById('aProposal').value.trim()
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('addModal');
          selectedId = res.application._id;
          showToast(res.message);
          loadApplications();
        }
      });
    }

    function loadApplications() {
      fetch('/api/admin/company-mentor-applications')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allApps = res.applications || [];
            if (res.kpis) {
              document.getElementById('kTotal').textContent = res.kpis.totalApplications;
              document.getElementById('kApproved').textContent = res.kpis.approved;
              document.getElementById('kReview').textContent = res.kpis.underReview;
              document.getElementById('kShort').textContent = res.kpis.shortlisted;
              document.getElementById('kReject').textContent = res.kpis.rejected;
              document.getElementById('kPartner').textContent = res.kpis.activePartnerships;
              document.getElementById('tAll').textContent = res.kpis.totalApplications;
              document.getElementById('tComp').textContent = res.kpis.companyApplications;
              document.getElementById('tMen').textContent = res.kpis.mentorApplications;
            }
            renderTable();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadApplications);
  </script>
</body>
</html>
"""

for fname in [
    'admin-companies-applications.html',
    'companies-applications.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-companies-applications.html and alias successfully!")
