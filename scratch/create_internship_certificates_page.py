import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Certificates | Internship Management | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Great+Vibes&display=swap" rel="stylesheet">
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

    /* ---------------- WORKSPACE SPLIT ---------------- */
    .split-shell {
      display: grid;
      grid-template-columns: 1fr 375px;
      gap: 18px;
      padding: 18px 24px 48px;
      max-width: 1620px;
      margin: 0 auto;
      width: 100%;
      align-items: start;
    }

    @media (max-width: 1260px) { .split-shell { grid-template-columns: 1fr; } }

    .left-main {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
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
      gap: 14px;
      flex-wrap: wrap;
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
      gap: 12px;
    }

    @media (max-width: 900px) { .kpi-grid-4 { grid-template-columns: repeat(2, 1fr); } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 15px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-icon-box {
      width: 42px;
      height: 42px;
      border-radius: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      flex-shrink: 0;
    }

    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-red { background: #FEE2E2; color: #DC2626; }

    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }
    .kpi-pct {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 7px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }

    /* ---------------- TABLE CARD ---------------- */
    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .filters-bar {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 14px;
    }

    .search-mini {
      position: relative;
      flex: 1;
      min-width: 185px;
    }

    .search-mini i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .search-mini input {
      width: 100%;
      padding: 8px 11px 8px 32px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    .f-select, .btn-date-pick {
      padding: 8px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
      cursor: pointer;
    }

    .table-wrap { overflow-x: auto; }
    .cert-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .cert-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 7px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .cert-table td {
      padding: 10px 7px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .cert-table tbody tr { cursor: pointer; transition: background 0.12s; }
    .cert-table tbody tr:hover { background: #F8FAFC; }
    .cert-table tbody tr.selected-row { background: #EFF6FF; }

    .st-cell {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .st-avatar {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .st-name { font-weight: 700; font-size: 12px; color: var(--text-main); }
    .st-mail { font-size: 10.5px; color: var(--text-muted); }

    .prog-pill {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .prog-sub { font-size: 10.5px; color: var(--text-muted); margin-top: 2px; }

    .st-badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .sb-issued { background: #DCFCE7; color: #15803D; }
    .sb-pending { background: #FEF3C7; color: #B45309; }
    .sb-not { background: #FEE2E2; color: #DC2626; }

    .act-btn {
      background: none;
      border: none;
      color: #2563EB;
      cursor: pointer;
      font-size: 13px;
      padding: 3px 4px;
    }

    .act-muted {
      background: none;
      border: none;
      color: #CBD5E1;
      cursor: default;
      font-size: 13px;
      padding: 3px 4px;
    }

    .pagination-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
    }

    .pg-btns { display: flex; gap: 5px; align-items: center; }
    .pg-btn {
      width: 28px;
      height: 28px;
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

    /* ---------------- RIGHT COLUMN: PREVIEW + ISSUE + SETTINGS ---------------- */
    .right-col {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .side-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .side-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
    }
    .side-head h3 { font-size: 14.5px; font-weight: 800; color: var(--text-main); }

    /* Certificate Graphic Preview */
    .cert-frame {
      position: relative;
      background: linear-gradient(135deg, #FFFFFF 0%, #FFFDF7 100%);
      border: 2px solid #1E293B;
      border-radius: 6px;
      padding: 16px 14px 12px;
      text-align: center;
      overflow: hidden;
      box-shadow: inset 0 0 0 3px #E2E8F0, 0 4px 12px rgba(15, 23, 42, 0.08);
    }

    .cert-frame::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      width: 48px;
      height: 48px;
      background: linear-gradient(135deg, #0F172A 45%, #D97706 45%, #D97706 55%, transparent 55%);
    }

    .cert-frame::after {
      content: "";
      position: absolute;
      bottom: 0;
      right: 0;
      width: 48px;
      height: 48px;
      background: linear-gradient(315deg, #0F172A 45%, #D97706 45%, #D97706 55%, transparent 55%);
    }

    .cert-brand {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      font-weight: 800;
      color: #0F172A;
      margin-bottom: 6px;
    }

    .cert-brand-dot {
      width: 18px;
      height: 18px;
      border-radius: 5px;
      background: #2563EB;
      color: #FFFFFF;
      font-size: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .cert-h {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.7px;
      color: #0F172A;
    }

    .cert-sub { font-size: 9px; color: var(--text-muted); margin: 4px 0 2px; }

    .cert-recipient {
      font-family: 'Great Vibes', 'Playfair Display', cursive;
      font-size: 24px;
      color: #0F172A;
      line-height: 1.15;
      margin: 2px 0 4px;
    }

    .cert-body {
      font-size: 8.5px;
      color: #475569;
      line-height: 1.45;
      max-width: 270px;
      margin: 0 auto 10px;
    }

    .cert-foot {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      padding: 0 12px;
      margin-top: 6px;
    }

    .cert-seal {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: radial-gradient(circle, #FCD34D 0%, #D97706 100%);
      border: 2px solid #92400E;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #FFFFFF;
      font-size: 11px;
    }

    .cert-sign { font-size: 8px; color: #334155; }
    .cert-sign strong { display: block; font-family: 'Great Vibes', cursive; font-size: 13px; color: #0F172A; }

    /* Issue Form */
    .f-group { display: flex; flex-direction: column; gap: 4px; margin-bottom: 10px; }
    .f-group label { font-size: 11.5px; font-weight: 700; color: var(--text-main); }
    .f-input, .f-select-full, .f-textarea {
      width: 100%;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      color: var(--text-main);
      outline: none;
      background: #FFFFFF;
    }

    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }

    .btn-issue-full {
      width: 100%;
      padding: 10px;
      border: none;
      border-radius: 9px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* Settings Shortcut Card */
    .settings-link-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      cursor: pointer;
      text-decoration: none;
      color: inherit;
    }
    .settings-link-card:hover { background: #F8FAFC; }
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
        <button class="header-icon-btn" onclick="showToast('92 internship certificates issued, 24 pending approval')" title="Notifications">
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

    <!-- SPLIT SHELL -->
    <div class="split-shell">

      <!-- LEFT AREA -->
      <div class="left-main">

        <div class="breadcrumbs">
          <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i> Dashboard</a>
          <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
          <a href="admin-internships.html">Internship Management</a>
          <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
          <span class="current">Certificates</span>
        </div>

        <div class="header-title-bar">
          <div class="page-title-text">
            <h1>Certificates</h1>
            <p>Manage and issue internship certificates for students.</p>
          </div>
          <button class="btn-primary" onclick="focusIssueForm()">
            <i class="fa-solid fa-plus"></i> Issue Certificate
          </button>
        </div>

        <!-- 4 KPI CARDS -->
        <div class="kpi-grid-4">
          <div class="kpi-card">
            <div class="kpi-icon-box kpi-purple"><i class="fa-regular fa-file-lines"></i></div>
            <div>
              <div class="kpi-val" id="kpiTotal">128</div>
              <div class="kpi-lbl">Total Certificates</div>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
            <div>
              <div class="kpi-val" id="kpiIssued">92</div>
              <div class="kpi-lbl">Issued</div>
              <span class="kpi-pct" style="background:#DCFCE7;color:#15803D;" id="kpiIssuedPct">72%</span>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-clock"></i></div>
            <div>
              <div class="kpi-val" id="kpiPending">24</div>
              <div class="kpi-lbl">Pending</div>
              <span class="kpi-pct" style="background:#FEF3C7;color:#B45309;" id="kpiPendingPct">19%</span>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-red"><i class="fa-regular fa-circle-xmark"></i></div>
            <div>
              <div class="kpi-val" id="kpiNotElig">12</div>
              <div class="kpi-lbl">Not Eligible</div>
              <span class="kpi-pct" style="background:#FEE2E2;color:#DC2626;" id="kpiNotEligPct">9%</span>
            </div>
          </div>
        </div>

        <!-- TABLE CARD -->
        <div class="panel-card">
          <div class="filters-bar">
            <div class="search-mini">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="tableSearchInput" placeholder="Search by student name, email..." onkeyup="onSearch(this.value)">
            </div>

            <select class="f-select" id="filterProgram" onchange="applyFilters()">
              <option value="All Internship Programs">All Internship Programs</option>
              <option value="Data Analytics Internship">Data Analytics Internship</option>
              <option value="Data Science Internship">Data Science Internship</option>
              <option value="AI & ML Internship">AI & ML Internship</option>
              <option value="Digital Marketing Internship">Digital Marketing Internship</option>
              <option value="Full Stack Development Internship">Full Stack Development Internship</option>
              <option value="HR Management Internship">HR Management Internship</option>
              <option value="Sales & Marketing Internship">Sales & Marketing Internship</option>
              <option value="Entrepreneurship Internship">Entrepreneurship Internship</option>
            </select>

            <select class="f-select" id="filterStatus" onchange="applyFilters()">
              <option value="All Status">All Status</option>
              <option value="Issued">Issued</option>
              <option value="Pending">Pending</option>
              <option value="Not Eligible">Not Eligible</option>
            </select>

            <button class="btn-date-pick" onclick="showToast('Showing completion dates Mar–Apr 2026')">
              <i class="fa-regular fa-calendar" style="margin-right:5px;color:var(--text-muted);"></i> Select Date Range
            </button>
          </div>

          <div class="table-wrap">
            <table class="cert-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="document.querySelectorAll('.c-chk').forEach(c=>c.checked=this.checked)"></th>
                  <th>#</th>
                  <th>Student</th>
                  <th>Internship Program</th>
                  <th>Duration</th>
                  <th>Completion Date</th>
                  <th>Certificate No.</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="certsBody"></tbody>
            </table>
          </div>

          <div class="pagination-row">
            <div id="pgSummary">Showing 1 to 10 of 128 certificates</div>
            <div class="pg-btns" id="pgControls"></div>
          </div>
        </div>

      </div>

      <!-- RIGHT COLUMN -->
      <div class="right-col">

        <!-- CERTIFICATE PREVIEW -->
        <div class="side-card">
          <div class="side-head">
            <h3>Certificate Preview</h3>
            <button style="background:none;border:none;color:var(--text-muted);font-size:16px;cursor:pointer;" onclick="showToast('Preview reset to selected certificate')">&times;</button>
          </div>

          <div class="cert-frame">
            <div class="cert-brand">
              <span class="cert-brand-dot">E</span>
              Edurup Learning
            </div>
            <div class="cert-h">INTERNSHIP CERTIFICATE</div>
            <div class="cert-sub">This is to certify that</div>
            <div class="cert-recipient" id="prevName">Rahul Sharma</div>
            <div class="cert-body" id="prevBody">
              has successfully completed a 6-month Internship Program in
              <strong>Data Analytics</strong> from 01 Nov 2025 to 30 Apr 2026.<br>
              During this internship, he/she has demonstrated dedication, practical skills and a strong understanding of real-world projects.
            </div>
            <div class="cert-foot">
              <div class="cert-sign">
                <span id="prevDate" style="font-weight:700;">30 April 2026</span>
                <div style="font-size:7px;color:var(--text-muted);">Date</div>
              </div>
              <div class="cert-seal"><i class="fa-solid fa-award"></i></div>
              <div class="cert-sign">
                <strong>Sirija Devi</strong>
                <div style="font-size:7px;color:var(--text-muted);">Founder, Edurup Learning</div>
              </div>
            </div>
          </div>
        </div>

        <!-- ISSUE CERTIFICATE FORM -->
        <div class="side-card" id="issueFormCard">
          <div class="side-head">
            <h3>Issue Certificate</h3>
            <i class="fa-solid fa-chevron-up" style="font-size:12px;color:var(--text-muted);"></i>
          </div>

          <div class="f-group">
            <label>Student</label>
            <select class="f-select-full" id="issStudent">
              <option value="Rahul Sharma|rahul.sharma@gmail.com">Rahul Sharma (rahul.sharma@gmail.com)</option>
              <option value="Priya Nair|priya.nair@gmail.com">Priya Nair (priya.nair@gmail.com)</option>
              <option value="Amit Kumar|amit.kumar@gmail.com">Amit Kumar (amit.kumar@gmail.com)</option>
              <option value="Sneha Reddy|sneha.reddy@gmail.com">Sneha Reddy (sneha.reddy@gmail.com)</option>
              <option value="Aditya Patel|aditya.patel@gmail.com">Aditya Patel (aditya.patel@gmail.com)</option>
            </select>
          </div>

          <div class="f-group">
            <label>Internship Program</label>
            <select class="f-select-full" id="issProgram">
              <option value="Data Analytics Internship">Data Analytics Internship</option>
              <option value="Data Science Internship">Data Science Internship</option>
              <option value="AI & ML Internship">AI & ML Internship</option>
              <option value="Digital Marketing Internship">Digital Marketing Internship</option>
              <option value="Full Stack Development Internship">Full Stack Development Internship</option>
              <option value="HR Management Internship">HR Management Internship</option>
            </select>
          </div>

          <div class="f-grid-2">
            <div class="f-group">
              <label>Completion Date</label>
              <input type="text" class="f-input" id="issDate" value="30 Apr 2026">
            </div>
            <div class="f-group">
              <label>Certificate Number</label>
              <input type="text" class="f-input" id="issCertNo" value="EDU/DA/2026/001">
            </div>
          </div>

          <div class="f-group">
            <label>Remarks (Optional)</label>
            <textarea class="f-textarea" rows="2" id="issRemarks" maxlength="200" placeholder="Add any additional remarks..." onkeyup="document.getElementById('remCnt').textContent=this.value.length+'/200'"></textarea>
            <div style="text-align:right;font-size:10px;color:var(--text-muted);" id="remCnt">0/200</div>
          </div>

          <button type="button" class="btn-issue-full" onclick="submitIssue()">
            <i class="fa-regular fa-paper-plane"></i> Issue Certificate
          </button>
        </div>

        <!-- CERTIFICATE SETTINGS LINK -->
        <a href="admin-certificates-settings.html" class="settings-link-card">
          <div style="display:flex;align-items:center;gap:12px;">
            <div style="width:36px;height:36px;border-radius:10px;background:#EFF6FF;color:#2563EB;display:flex;align-items:center;justify-content:center;font-size:16px;">
              <i class="fa-solid fa-gear"></i>
            </div>
            <div>
              <div style="font-size:13px;font-weight:800;color:var(--text-main);">Certificate Settings</div>
              <div style="font-size:11px;color:var(--text-muted);">Manage certificate template, numbering format and other settings.</div>
            </div>
          </div>
          <i class="fa-solid fa-chevron-right" style="font-size:12px;color:var(--text-muted);"></i>
        </a>

      </div>

    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allCerts = [];
    let filteredCerts = [];
    let selectedCertId = null;
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 10;

    const TRACK_STYLES = {
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#F3E8FF;color:#7C3AED;',
      'AI & ML': 'background:#FCE7F3;color:#BE185D;',
      'Digital Marketing': 'background:#DBEAFE;color:#1D4ED8;',
      'Full Stack': 'background:#EDE9FE;color:#6D28D9;',
      'HR Management': 'background:#DBEAFE;color:#1D4ED8;',
      'Sales & Marketing': 'background:#E0E7FF;color:#3730A3;',
      'Entrepreneurship': 'background:#DBEAFE;color:#1D4ED8;'
    };

    function getStatusBadge(st) {
      if (st === 'Pending') return '<span class="st-badge sb-pending">Pending</span>';
      if (st === 'Not Eligible') return '<span class="st-badge sb-not">Not Eligible</span>';
      return '<span class="st-badge sb-issued">Issued</span>';
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      applyFilters();
    }

    function applyFilters() {
      const prog = document.getElementById('filterProgram').value;
      const st = document.getElementById('filterStatus').value;

      filteredCerts = allCerts.filter(c => {
        if (prog !== 'All Internship Programs' && c.program !== prog) return false;
        if (st !== 'All Status' && c.status !== st) return false;
        if (searchTerm) {
          const hay = `${c.studentName} ${c.studentEmail} ${c.program} ${c.certificateNo} ${c.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
      renderTable();
    }

    function selectCert(id) {
      selectedCertId = id;
      const c = allCerts.find(x => x._id === id);
      if (!c) return;

      document.getElementById('prevName').textContent = c.studentName;
      document.getElementById('prevBody').innerHTML = `
        has successfully completed a 6-month Internship Program in
        <strong>${c.trackLabel}</strong> ending ${c.completionDate}.<br>
        During this internship, he/she has demonstrated dedication, practical skills and a strong understanding of real-world projects.
      `;
      document.getElementById('prevDate').textContent = c.completionDate;

      document.getElementById('issProgram').value = c.program;
      document.getElementById('issDate').value = c.completionDate;
      document.getElementById('issCertNo').value = c.certificateNo;
      renderTable();
    }

    function renderTable() {
      const tbody = document.getElementById('certsBody');
      const total = filteredCerts.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;

      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filteredCerts.slice(startIdx, startIdx + PAGE_SIZE);

      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="9" style="text-align:center;padding:24px;color:var(--text-muted);">No internship certificates match your filters.</td></tr>'
        : pageRows.map((c, idx) => {
            const [bg, col] = (c.avatarColor || '#DBEAFE|#1D4ED8').split('|');
            const secondAct = c.status === 'Issued'
              ? `<button class="act-btn" title="Download PDF" onclick="showToast('Downloading ${c.certificateNo}.pdf')"><i class="fa-solid fa-download"></i></button>`
              : (c.status === 'Pending'
                  ? `<button class="act-btn" title="Issue Now" onclick="quickIssue('${c._id}')"><i class="fa-regular fa-paper-plane"></i></button>`
                  : `<button class="act-muted" title="Not Eligible"><i class="fa-solid fa-ban"></i></button>`);
            return `
              <tr class="${c._id === selectedCertId ? 'selected-row' : ''}" onclick="selectCert('${c._id}')">
                <td onclick="event.stopPropagation()"><input type="checkbox" class="c-chk"></td>
                <td>${startIdx + idx + 1}</td>
                <td>
                  <div class="st-cell">
                    <span class="st-avatar" style="background:${bg};color:${col};">${c.initials}</span>
                    <div>
                      <div class="st-name">${c.studentName}</div>
                      <div class="st-mail">${c.studentEmail}</div>
                    </div>
                  </div>
                </td>
                <td>
                  <span class="prog-pill" style="${TRACK_STYLES[c.trackLabel] || 'background:#EFF6FF;color:#2563EB;'}">${c.trackLabel}</span>
                  <div class="prog-sub">${c.duration}</div>
                </td>
                <td>${c.duration}</td>
                <td>${c.completionDate}</td>
                <td><strong>${c.certificateNo}</strong></td>
                <td>${getStatusBadge(c.status)}</td>
                <td onclick="event.stopPropagation()">
                  <button class="act-btn" title="Preview" onclick="selectCert('${c._id}')"><i class="fa-regular fa-eye"></i></button>
                  ${secondAct}
                  <button class="act-btn" style="color:var(--text-muted);" onclick="selectCert('${c._id}')"><i class="fa-solid fa-ellipsis-vertical"></i></button>
                </td>
              </tr>
            `;
          }).join('');

      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} to ${startIdx + pageRows.length} of 128 certificates`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function focusIssueForm() {
      document.getElementById('issCertNo').value = `EDU/DA/2026/0${Math.floor(13 + Math.random() * 80)}`;
      document.getElementById('issueFormCard').scrollIntoView({ behavior: 'smooth', block: 'center' });
      document.getElementById('issStudent').focus();
    }

    function submitIssue() {
      const [studentName, studentEmail] = document.getElementById('issStudent').value.split('|');
      fetch('/api/admin/internships/certificates/issue', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          studentName,
          studentEmail,
          program: document.getElementById('issProgram').value,
          completionDate: document.getElementById('issDate').value.trim(),
          certificateNo: document.getElementById('issCertNo').value.trim(),
          remarks: document.getElementById('issRemarks').value.trim()
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast(res.message);
          loadCertificates(res.certificate ? res.certificate._id : null);
        }
      });
    }

    function quickIssue(id) {
      fetch(`/api/admin/internships/certificates/${id}/issue`, { method: 'PUT' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            loadCertificates(id);
          }
        });
    }

    function loadCertificates(keepId) {
      fetch('/api/admin/internships/certificates')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allCerts = res.certificates || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalCertificates;
              document.getElementById('kpiIssued').textContent = res.kpis.issued;
              document.getElementById('kpiIssuedPct').textContent = res.kpis.issuedPct;
              document.getElementById('kpiPending').textContent = res.kpis.pending;
              document.getElementById('kpiPendingPct').textContent = res.kpis.pendingPct;
              document.getElementById('kpiNotElig').textContent = res.kpis.notEligible;
              document.getElementById('kpiNotEligPct').textContent = res.kpis.notEligiblePct;
            }
            applyFilters();
            const target = keepId ? allCerts.find(c => c._id === keepId) : (allCerts[0] || null);
            if (target) selectCert(target._id);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', () => loadCertificates());
  </script>
</body>
</html>
"""

for fname in [
    'admin-internship-certificates.html',
    'admin-internships-certificates.html',
    'internship-certificates.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-internship-certificates.html and aliases successfully!")
