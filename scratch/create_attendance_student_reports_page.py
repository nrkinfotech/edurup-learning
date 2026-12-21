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
  <title>Student Reports | Attendance & Reports | Edurup Learning</title>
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
      gap: 10px;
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
      padding: 8px 14px;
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

    .stu-list { display: flex; flex-direction: column; gap: 6px; }
    .stu-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8.5px 10px;
      border: 1px solid transparent;
      border-radius: 10px;
      cursor: pointer;
      transition: all 0.14s;
      gap: 8px;
    }
    .stu-item:hover { background: #F8FAFC; }
    .stu-item.active { background: #EFF6FF; border-color: #93C5FD; }
    .si-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
    .si-av {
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
    .si-name { font-size: 12.5px; font-weight: 700; color: var(--text-main); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .si-email { font-size: 10.5px; color: var(--text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

    .pg-btns { display: flex; justify-content: center; gap: 4px; margin-top: 12px; }
    .pg-btn {
      width: 26px;
      height: 26px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .pg-btn.active { background: var(--primary); border-color: var(--primary); color: #FFFFFF; }

    /* Right Hero */
    .stu-hero {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 14px;
      flex-wrap: wrap;
    }
    .hero-left { display: flex; align-items: center; gap: 13px; }
    .hero-av {
      width: 50px;
      height: 50px;
      border-radius: 50%;
      font-size: 17px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .hero-name { font-size: 18px; font-weight: 800; color: var(--text-main); }
    .hero-email { font-size: 12px; color: var(--text-muted); }
    .hero-tags {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 5px;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-muted);
    }
    .hero-tags span { display: inline-flex; align-items: center; gap: 5px; }
    .status-pill {
      padding: 4px 12px;
      border-radius: 999px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11.5px;
      font-weight: 800;
    }

    /* 5 Metric Mini Cards */
    .kpi-grid-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 10px;
      margin-bottom: 14px;
    }
    @media (max-width: 1260px) { .kpi-grid-5 { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 680px) { .kpi-grid-5 { grid-template-columns: repeat(2, 1fr); } }

    .m-card {
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 11px 12px;
      background: #FAFBFD;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .m-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }
    .m-lbl { font-size: 10.5px; color: var(--text-muted); font-weight: 600; }
    .m-val { font-size: 17px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .m-sub { font-size: 10px; color: var(--text-muted); font-weight: 600; }

    /* Subtabs */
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
    .inner-mid-grid {
      display: grid;
      grid-template-columns: 1.25fr 0.95fr;
      gap: 13px;
      margin-bottom: 13px;
    }
    .inner-bot-grid {
      display: grid;
      grid-template-columns: 1.15fr 1fr 0.9fr;
      gap: 13px;
    }
    @media (max-width: 1120px) {
      .inner-mid-grid, .inner-bot-grid { grid-template-columns: 1fr; }
    }

    .sub-card {
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
      background: #FAFBFD;
      min-width: 0;
    }

    .trend-wrap { height: 150px; position: relative; }
    .trend-callout {
      position: absolute;
      top: 0;
      right: 10px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 4px 9px;
      font-size: 10.5px;
      box-shadow: 0 4px 10px rgba(15, 23, 42, 0.06);
      pointer-events: none;
    }
    .trend-callout strong { display: block; color: var(--text-main); }

    .ov-layout { display: flex; align-items: center; gap: 15px; }
    .donut-wrap { position: relative; width: 114px; height: 114px; flex-shrink: 0; }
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

    .ov-legend { flex: 1; display: flex; flex-direction: column; gap: 7px; }
    .leg-row { display: flex; align-items: center; justify-content: space-between; font-size: 11.5px; }
    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; }

    /* Bottom 3 cards */
    .mod-list { display: flex; flex-direction: column; gap: 8px; }
    .mod-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: 11px; }
    .mod-title { font-weight: 600; color: var(--text-main); flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .bar-track { width: 64px; height: 7px; border-radius: 999px; background: #E2E8F0; overflow: hidden; flex-shrink: 0; }
    .bar-fill-g { height: 100%; border-radius: 999px; background: #16A34A; }
    .bar-fill-b { height: 100%; border-radius: 999px; background: #2563EB; }

    .act-list { display: flex; flex-direction: column; gap: 9px; }
    .act-row { display: flex; align-items: flex-start; gap: 8px; font-size: 11px; }
    .act-dot { width: 18px; height: 18px; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-size: 9.5px; flex-shrink: 0; margin-top: 1px; }
    .act-txt { font-weight: 700; color: var(--text-main); line-height: 1.3; }
    .act-time { color: var(--text-muted); font-size: 10px; }

    .hl-list { display: flex; flex-direction: column; gap: 8px; }
    .hl-row { display: flex; align-items: flex-start; gap: 7px; font-size: 11.5px; font-weight: 500; line-height: 1.35; }
    .hl-ico { width: 17px; height: 17px; border-radius: 50%; background: #DCFCE7; color: #16A34A; display: flex; align-items: center; justify-content: center; font-size: 9px; flex-shrink: 0; margin-top: 1px; }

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
          <input type="text" id="topSearchInput" placeholder="Search students, batches, courses, reports..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('48 individual student learning reports available')" title="Notifications">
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
        <span class="current">Student Reports</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-users-viewfinder"></i>
          </div>
          <div class="page-title-text">
            <h1>Student Reports</h1>
            <p>Individual student performance, attendance and learning progress.</p>
          </div>
        </div>

        <div class="header-actions">
          <div class="f-group">
            <label>Batch</label>
            <select class="hd-select" id="batchFilter" onchange="onFilterChange()">
              <option value="All">All Batches</option>
              <option value="DA-06">DA-06</option>
              <option value="DS-04">DS-04</option>
              <option value="FS-03">FS-03</option>
              <option value="HR-02">HR-02</option>
              <option value="DM-08">DM-08</option>
            </select>
          </div>
          <div class="f-group">
            <label>Course</label>
            <select class="hd-select" id="courseFilter" onchange="onFilterChange()">
              <option value="All">All Courses</option>
              <option value="Data Analytics">Data Analytics</option>
              <option value="Data Science">Data Science</option>
              <option value="Full Stack">Full Stack</option>
              <option value="HR Management">HR Management</option>
              <option value="Digital Marketing">Digital Marketing</option>
            </select>
          </div>
          <div class="f-group">
            <label>Student</label>
            <select class="hd-select" id="studentQuickSelect" onchange="if(this.value!=='All') selectStudentById(this.value)"></select>
          </div>
          <button class="btn-primary" onclick="exportStudentCSV()">
            <i class="fa-solid fa-download"></i> Export
          </button>
        </div>
      </div>

      <!-- TOP CATEGORY TABS -->
      <div class="tabs-row">
        <button class="tab-btn" onclick="window.location.href='admin-attendance-reports.html'"><i class="fa-solid fa-table-cells-large"></i> Overview</button>
        <button class="tab-btn" onclick="window.location.href='admin-attendance.html'"><i class="fa-regular fa-calendar-check"></i> Attendance</button>
        <button class="tab-btn" onclick="switchDetailPane(document.querySelectorAll('.subtab-btn')[2], 'assessmentsPane')"><i class="fa-regular fa-file-lines"></i> Assessments</button>
        <button class="tab-btn" onclick="switchDetailPane(document.querySelectorAll('.subtab-btn')[3], 'assignmentsPane')"><i class="fa-solid fa-list-check"></i> Assignments</button>
        <button class="tab-btn" onclick="switchDetailPane(document.querySelectorAll('.subtab-btn')[4], 'projectsPane')"><i class="fa-solid fa-graduation-cap"></i> Projects</button>
        <button class="tab-btn" onclick="switchDetailPane(document.querySelectorAll('.subtab-btn')[5], 'progressPane')"><i class="fa-regular fa-clock"></i> Course Progress</button>
        <button class="tab-btn active"><i class="fa-solid fa-users-rectangle"></i> Student Reports</button>
      </div>

      <!-- MASTER-DETAIL -->
      <div class="workspace-grid">

        <!-- LEFT: STUDENTS LIST -->
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-layer-group"></i> Students (<span id="stuTotalCount">48</span>)</div>
            <button style="background:none;border:none;color:var(--text-muted);cursor:pointer;" onclick="showToast('Use Batch & Course dropdowns above to filter students')"><i class="fa-solid fa-filter"></i></button>
          </div>

          <div class="mini-search">
            <i class="fa-solid fa-magnifying-glass"></i>
            <input type="text" id="listSearchInput" placeholder="Search student by name or email..." onkeyup="onSearch(this.value)">
          </div>

          <div class="stu-list" id="studentListBox"></div>

          <div class="pg-btns" id="stuPagination"></div>
        </div>

        <!-- RIGHT: SELECTED STUDENT REPORT -->
        <div class="panel-card">

          <div class="stu-hero">
            <div class="hero-left">
              <div class="hero-av" id="heroAv" style="background:#DCFCE7;color:#15803D;">AS</div>
              <div>
                <div class="hero-name" id="heroName">Arjun Sharma</div>
                <div class="hero-email" id="heroEmail">arjun.sharma@edurup.com</div>
                <div class="hero-tags">
                  <span><i class="fa-solid fa-graduation-cap" style="color:#2563EB;"></i> <span id="heroCourse">Data Analytics</span></span>
                  <span><i class="fa-solid fa-users" style="color:#2563EB;"></i> Batch: <span id="heroBatch">DA-06</span></span>
                  <span><i class="fa-regular fa-calendar" style="color:#2563EB;"></i> Joined: <span id="heroJoined">Oct 1, 2026</span></span>
                </div>
              </div>
            </div>
            <span class="status-pill" id="heroStatus">✔ Active</span>
          </div>

          <!-- 5 MINI KPIS -->
          <div class="kpi-grid-5">
            <div class="m-card">
              <div class="m-icon" style="background:#EFF6FF;color:#2563EB;"><i class="fa-regular fa-calendar-check"></i></div>
              <div>
                <div class="m-lbl">Attendance</div>
                <div class="m-val" id="kAttPct">94%</div>
                <div class="m-sub" id="kAttSub">15 / 16 Classes</div>
              </div>
            </div>
            <div class="m-card">
              <div class="m-icon" style="background:#FEF3C7;color:#D97706;"><i class="fa-solid fa-trophy"></i></div>
              <div>
                <div class="m-lbl">Assessment Score</div>
                <div class="m-val" id="kAssessPct">78%</div>
                <div class="m-sub">Avg. Score</div>
              </div>
            </div>
            <div class="m-card">
              <div class="m-icon" style="background:#F3E8FF;color:#7C3AED;"><i class="fa-solid fa-layer-group"></i></div>
              <div>
                <div class="m-lbl">Assignments</div>
                <div class="m-val" id="kAssignPct">96%</div>
                <div class="m-sub" id="kAssignSub">22 / 23 Submitted</div>
              </div>
            </div>
            <div class="m-card">
              <div class="m-icon" style="background:#DCFCE7;color:#16A34A;"><i class="fa-solid fa-cube"></i></div>
              <div>
                <div class="m-lbl">Projects</div>
                <div class="m-val" id="kProjPct">100%</div>
                <div class="m-sub" id="kProjSub">4 / 4 Completed</div>
              </div>
            </div>
            <div class="m-card">
              <div class="m-icon" style="background:#EFF6FF;color:#2563EB;"><i class="fa-regular fa-clock"></i></div>
              <div>
                <div class="m-lbl">Course Progress</div>
                <div class="m-val" id="kProgPct">68%</div>
                <div class="m-sub" id="kProgSub">5 / 8 Modules</div>
              </div>
            </div>
          </div>

          <!-- SUB-TABS -->
          <div class="subtabs-row">
            <button class="subtab-btn active" onclick="switchDetailPane(this, 'overviewPane')"><i class="fa-solid fa-graduation-cap"></i> Performance Overview</button>
            <button class="subtab-btn" onclick="switchDetailPane(this, 'attendancePane')"><i class="fa-regular fa-calendar-check"></i> Attendance</button>
            <button class="subtab-btn" onclick="switchDetailPane(this, 'assessmentsPane')"><i class="fa-regular fa-file-lines"></i> Assessments</button>
            <button class="subtab-btn" onclick="switchDetailPane(this, 'assignmentsPane')"><i class="fa-solid fa-list-check"></i> Assignments</button>
            <button class="subtab-btn" onclick="switchDetailPane(this, 'projectsPane')"><i class="fa-solid fa-diagram-project"></i> Projects</button>
            <button class="subtab-btn" onclick="switchDetailPane(this, 'progressPane')"><i class="fa-regular fa-clock"></i> Course Progress</button>
          </div>

          <!-- PANE 1: PERFORMANCE OVERVIEW -->
          <div class="sub-pane active" id="overviewPane">
            <div class="inner-mid-grid">
              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13.5px;"><i class="fa-solid fa-chart-column"></i> Learning Progress</div>
                </div>
                <div class="trend-wrap">
                  <div class="trend-callout">
                    <strong>Dec 16, 2026</strong>
                    <span id="calloutProg">Progress: 68%</span>
                  </div>
                  <canvas id="stuProgChart"></canvas>
                </div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:8px;">
                  <div class="card-title" style="font-size:13.5px;"><i class="fa-solid fa-shield-halved"></i> Overall Performance</div>
                </div>
                <div class="ov-layout">
                  <div class="donut-wrap">
                    <canvas id="stuDonutChart"></canvas>
                    <div class="donut-center">
                      <strong id="ovScore">84%</strong>
                      <span>Overall Score</span>
                    </div>
                  </div>
                  <div class="ov-legend">
                    <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#2563EB;"></span> Attendance</span><span class="leg-val" id="lgAtt">94%</span></div>
                    <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#22C55E;"></span> Assessments</span><span class="leg-val" id="lgAss">78%</span></div>
                    <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#8B5CF6;"></span> Assignments</span><span class="leg-val" id="lgAsg">96%</span></div>
                    <div class="leg-row"><span class="leg-lbl"><span class="leg-dot" style="background:#F59E0B;"></span> Projects</span><span class="leg-val" id="lgPrj">100%</span></div>
                  </div>
                </div>
              </div>
            </div>

            <div class="inner-bot-grid">
              <div class="sub-card">
                <div class="card-head" style="margin-bottom:9px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-regular fa-calendar-check"></i> Module Progress (<span id="modHdrCnt">5 / 8</span>)</div>
                </div>
                <div class="mod-list" id="modListBox"></div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:9px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-regular fa-pen-to-square"></i> Recent Activity</div>
                </div>
                <div class="act-list" id="actListBox"></div>
              </div>

              <div class="sub-card">
                <div class="card-head" style="margin-bottom:9px;">
                  <div class="card-title" style="font-size:13px;"><i class="fa-solid fa-award"></i> Highlights</div>
                </div>
                <div class="hl-list" id="hlListBox"></div>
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
    let allStudents = [];
    let selectedStudent = null;
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 8;
    let progChart = null;
    let donutChart = null;

    function switchDetailPane(btn, paneId) {
      document.querySelectorAll('.subtab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      document.querySelectorAll('.sub-pane').forEach(p => p.classList.remove('active'));
      document.getElementById(paneId).classList.add('active');
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('listSearchInput').value = val;
      currentPage = 1;
      renderStudentList();
    }

    function onFilterChange() {
      currentPage = 1;
      renderStudentList();
      const first = getFilteredStudents()[0];
      if (first) selectStudentById(first._id);
    }

    function getFilteredStudents() {
      const b = document.getElementById('batchFilter').value;
      const c = document.getElementById('courseFilter').value;
      return allStudents.filter(s => {
        if (b !== 'All' && s.batch !== b) return false;
        if (c !== 'All' && s.course !== c) return false;
        if (searchTerm) {
          const hay = `${s.name} ${s.email} ${s.batch} ${s.course}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
    }

    function renderStudentList() {
      const filtered = getFilteredStudents();
      const total = filtered.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;
      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const rows = filtered.slice(startIdx, startIdx + PAGE_SIZE);

      document.getElementById('studentListBox').innerHTML = rows.length === 0
        ? '<div style="padding:18px;text-align:center;font-size:12px;color:var(--text-muted);">No matching students</div>'
        : rows.map(s => `
          <div class="stu-item ${selectedStudent && selectedStudent._id === s._id ? 'active' : ''}" onclick="selectStudentById('${s._id}')">
            <div class="si-left">
              <span class="si-av" style="background:${s.avatarBg};color:${s.avatarColor};">${s.avatarCode}</span>
              <div style="min-width:0;">
                <div class="si-name">${s.name}</div>
                <div class="si-email">${s.email}</div>
              </div>
            </div>
            <i class="fa-solid fa-chevron-right" style="font-size:10px;color:var(--text-sub);"></i>
          </div>
        `).join('');

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('stuPagination').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderStudentList(); }

    function selectStudentById(id) {
      const s = allStudents.find(x => x._id === id) || allStudents[0];
      if (!s) return;
      selectedStudent = s;
      document.getElementById('studentQuickSelect').value = s._id;
      renderStudentList();
      renderSelectedStudent(s);
    }

    function renderSelectedStudent(s) {
      const av = document.getElementById('heroAv');
      av.textContent = s.avatarCode;
      av.style.background = s.avatarBg;
      av.style.color = s.avatarColor;
      document.getElementById('heroName').textContent = s.name;
      document.getElementById('heroEmail').textContent = s.email;
      document.getElementById('heroCourse').textContent = s.course;
      document.getElementById('heroBatch').textContent = s.batch;
      document.getElementById('heroJoined').textContent = s.joinedDate;
      document.getElementById('heroStatus').textContent = `✔ ${s.status}`;

      document.getElementById('kAttPct').textContent = `${s.attendancePct}%`;
      document.getElementById('kAttSub').textContent = s.classesAttended;
      document.getElementById('kAssessPct').textContent = `${s.assessmentScore}%`;
      document.getElementById('kAssignPct').textContent = `${s.assignmentsPct}%`;
      document.getElementById('kAssignSub').textContent = s.assignmentsSubmitted;
      document.getElementById('kProjPct').textContent = `${s.projectsPct}%`;
      document.getElementById('kProjSub').textContent = s.projectsCompleted;
      document.getElementById('kProgPct').textContent = `${s.courseProgressPct}%`;
      document.getElementById('kProgSub').textContent = s.modulesSummary;

      // Line Chart
      const ctxL = document.getElementById('stuProgChart').getContext('2d');
      if (progChart) progChart.destroy();
      progChart = new Chart(ctxL, {
        type: 'line',
        data: {
          labels: s.progressTrendLabels,
          datasets: [{
            label: 'Progress %',
            data: s.progressTrendValues,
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
            y: { min: 0, max: 100, ticks: { callback: v => v + '%', font: { size: 9.5 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { font: { size: 9.5 } }, grid: { display: false } }
          }
        }
      });
      document.getElementById('calloutProg').textContent = `Progress: ${s.courseProgressPct}%`;

      // Donut
      const ctxD = document.getElementById('stuDonutChart').getContext('2d');
      if (donutChart) donutChart.destroy();
      donutChart = new Chart(ctxD, {
        type: 'doughnut',
        data: {
          labels: ['Attendance', 'Assessments', 'Assignments', 'Projects'],
          datasets: [{
            data: [s.attendancePct, s.assessmentScore, s.assignmentsPct, s.projectsPct],
            backgroundColor: ['#2563EB', '#22C55E', '#8B5CF6', '#F59E0B'],
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '70%', plugins: { legend: { display: false } } }
      });
      document.getElementById('ovScore').textContent = `${s.overallScore}%`;
      document.getElementById('lgAtt').textContent = `${s.attendancePct}%`;
      document.getElementById('lgAss').textContent = `${s.assessmentScore}%`;
      document.getElementById('lgAsg').textContent = `${s.assignmentsPct}%`;
      document.getElementById('lgPrj').textContent = `${s.projectsPct}%`;

      // Bottom 3
      document.getElementById('modHdrCnt').textContent = s.modulesSummary.replace(' Modules', '');
      document.getElementById('modListBox').innerHTML = (s.modules || []).slice(0, 5).map(m => `
        <div class="mod-row">
          <span class="mod-title">${m.title}</span>
          <div class="bar-track"><div class="${m.pct >= 95 ? 'bar-fill-g' : 'bar-fill-b'}" style="width:${m.pct}%;"></div></div>
          <span style="font-weight:700;width:30px;text-align:right;">${m.pct}%</span>
          <i class="fa-${m.done ? 'solid fa-check' : 'regular fa-circle'}" style="color:${m.done ? '#16A34A' : '#2563EB'};font-size:11px;"></i>
        </div>
      `).join('');

      document.getElementById('actListBox').innerHTML = (s.recentActivity || []).map(a => {
        const bg = a.type === 'assign' ? '#DCFCE7' : (a.type === 'proj' ? '#EDE9FE' : '#DBEAFE');
        const clr = a.type === 'assign' ? '#16A34A' : (a.type === 'proj' ? '#7C3AED' : '#2563EB');
        const ic = a.type === 'assign' ? 'fa-check' : (a.type === 'proj' ? 'fa-cube' : 'fa-calendar-check');
        return `
          <div class="act-row">
            <span class="act-dot" style="background:${bg};color:${clr};"><i class="fa-solid ${ic}"></i></span>
            <div>
              <div class="act-txt">${a.text}</div>
              <div class="act-time">${a.time}</div>
            </div>
          </div>
        `;
      }).join('');

      document.getElementById('hlListBox').innerHTML = (s.highlights || []).map(h => `
        <div class="hl-row">
          <span class="hl-ico"><i class="fa-solid fa-check"></i></span>
          <span>${h}</span>
        </div>
      `).join('');

      // Sub-panes
      document.getElementById('attendancePane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Attendance Log — ${s.name}</h4><p style="font-size:13px;color:var(--text-muted);">Attended <strong>${s.classesAttended}</strong> (${s.attendancePct}% overall attendance in ${s.batch}).</p></div>`;
      document.getElementById('assessmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assessment Breakdown — ${s.name}</h4><p style="font-size:13px;color:var(--text-muted);">Average Assessment Score: <strong>${s.assessmentScore}%</strong> across module quizzes and evaluations.</p></div>`;
      document.getElementById('assignmentsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Assignment Tracker — ${s.name}</h4><p style="font-size:13px;color:var(--text-muted);">Submitted <strong>${s.assignmentsSubmitted}</strong> (${s.assignmentsPct}% completion).</p></div>`;
      document.getElementById('projectsPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Project Portfolio — ${s.name}</h4><p style="font-size:13px;color:var(--text-muted);">Completed <strong>${s.projectsCompleted}</strong> (${s.projectsPct}% on-time submission).</p></div>`;
      document.getElementById('progressPane').innerHTML = `<div class="sub-card"><h4 style="margin-bottom:8px;">Module Syllabus Progress — ${s.name}</h4><div class="mod-list">${(s.modules || []).map(m => `<div class="mod-row"><span class="mod-title">${m.title}</span><div class="bar-track"><div class="${m.pct>=95?'bar-fill-g':'bar-fill-b'}" style="width:${m.pct}%;"></div></div><span style="font-weight:700;">${m.pct}%</span></div>`).join('')}</div></div>`;
    }

    function exportStudentCSV() {
      if (!selectedStudent) return;
      const s = selectedStudent;
      const csv = [
        'Name,Email,Course,Batch,Joined,Status,Attendance %,Classes,Assessment Score %,Assignments %,Projects %,Course Progress %,Overall Score %',
        `"${s.name}","${s.email}","${s.course}","${s.batch}","${s.joinedDate}","${s.status}",${s.attendancePct}%,"${s.classesAttended}",${s.assessmentScore}%,${s.assignmentsPct}%,${s.projectsPct}%,${s.courseProgressPct}%,${s.overallScore}%`
      ].join('\\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `edurup-student-${s.name.toLowerCase().replace(/\s+/g, '-')}-report.csv`;
      a.click();
      showToast(`Exported report for ${s.name}`);
    }

    function loadStudentReports() {
      fetch('/api/admin/attendance/student-reports')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allStudents = res.students || [];
            if (res.totalCount) document.getElementById('stuTotalCount').textContent = res.totalCount;
            document.getElementById('studentQuickSelect').innerHTML =
              '<option value="All">All Students</option>' +
              allStudents.map(s => `<option value="${s._id}">${s.name}</option>`).join('');
            if (allStudents.length) selectStudentById(allStudents[0]._id);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadStudentReports);
  </script>
</body>
</html>
"""

for fname in [
    'admin-attendance-student-reports.html',
    'attendance-student-reports.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-attendance-student-reports.html and alias successfully!")
