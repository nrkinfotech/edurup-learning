import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Internships | Internship Management | Edurup Learning</title>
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

    /* ---------------- WORKSPACE SPLIT (MAIN + RIGHT INSPECTOR) ---------------- */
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
      padding: 14px 16px;
      display: flex;
      align-items: center;
      gap: 13px;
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
    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }

    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 11.5px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* ---------------- FILTER & TABLE CARD ---------------- */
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
      min-width: 170px;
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
      font-size: 12.5px;
      background: #FAFBFD;
      outline: none;
    }

    .f-select {
      padding: 8px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
      cursor: pointer;
    }

    .btn-reset {
      padding: 8px 14px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-reset:hover { background: #F8FAFC; }

    /* Table */
    .table-wrap { overflow-x: auto; }
    .int-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .int-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 7px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .int-table td {
      padding: 11px 7px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .int-table tbody tr { cursor: pointer; transition: background 0.12s; }
    .int-table tbody tr:hover { background: #F8FAFC; }
    .int-table tbody tr.selected-row { background: #EFF6FF; }

    .track-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .st-published { background: #DCFCE7; color: #15803D; }
    .st-upcoming { background: #DBEAFE; color: #1D4ED8; }
    .st-draft { background: #FEF3C7; color: #B45309; }

    .act-icon {
      background: none;
      border: none;
      color: #2563EB;
      cursor: pointer;
      font-size: 13px;
      padding: 3px 4px;
    }
    .act-del {
      background: none;
      border: none;
      color: #EF4444;
      cursor: pointer;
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

    .pg-btns { display: flex; gap: 6px; align-items: center; }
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

    /* ---------------- RIGHT DRAWER: EDIT INTERNSHIP ---------------- */
    .drawer-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
      display: flex;
      flex-direction: column;
      gap: 11px;
    }

    .drawer-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
    }

    .drawer-head h2 { font-size: 16px; font-weight: 800; color: var(--text-main); }
    .drawer-head p { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }
    .drawer-close { background: none; border: none; font-size: 17px; color: var(--text-muted); cursor: pointer; }

    .f-group { display: flex; flex-direction: column; gap: 4px; }
    .f-group label { font-size: 11.5px; font-weight: 700; color: var(--text-main); }
    .f-group label span.req { color: #EF4444; }

    .f-input, .f-textarea {
      width: 100%;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      color: var(--text-main);
      font-weight: 500;
      outline: none;
      background: #FFFFFF;
    }

    .editor-box {
      border: 1px solid var(--border);
      border-radius: 9px;
      overflow: hidden;
    }

    .editor-tb {
      display: flex;
      gap: 10px;
      padding: 6px 10px;
      background: #FAFBFD;
      border-bottom: 1px solid var(--border-light);
      font-size: 12px;
      color: var(--text-muted);
    }

    .editor-tb button {
      background: none;
      border: none;
      cursor: pointer;
      color: var(--text-muted);
      font-weight: 700;
    }

    .editor-box textarea {
      width: 100%;
      border: none;
      padding: 8px 10px;
      font-size: 12px;
      line-height: 1.45;
      resize: vertical;
      min-height: 68px;
      outline: none;
    }

    .char-cnt {
      text-align: right;
      font-size: 10px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }

    .proj-row {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 6px;
    }

    .proj-num { font-size: 11.5px; font-weight: 700; color: var(--text-muted); width: 14px; }
    .proj-row input {
      flex: 1;
      padding: 6.5px 9px;
      border: 1px solid var(--border);
      border-radius: 7px;
      font-size: 12px;
      outline: none;
    }

    .btn-add-proj {
      padding: 6px 11px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      align-self: flex-start;
    }

    .show-toggle-row {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 4px 0;
    }

    .toggle-switch {
      position: relative;
      width: 38px;
      height: 21px;
      flex-shrink: 0;
      display: inline-block;
    }
    .toggle-switch input { opacity: 0; width: 0; height: 0; }
    .toggle-slider {
      position: absolute;
      cursor: pointer;
      inset: 0;
      background: #CBD5E1;
      border-radius: 999px;
      transition: 0.2s;
    }
    .toggle-slider::before {
      position: absolute;
      content: "";
      height: 15px;
      width: 15px;
      left: 3px;
      bottom: 3px;
      background: #FFFFFF;
      border-radius: 50%;
      transition: 0.2s;
    }
    .toggle-switch input:checked + .toggle-slider { background: #1D4ED8; }
    .toggle-switch input:checked + .toggle-slider::before { transform: translateX(17px); }

    .drawer-foot {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding-top: 8px;
      border-top: 1px solid var(--border-light);
    }

    .btn-del-outline {
      padding: 8px 12px;
      border: 1px solid #FECACA;
      border-radius: 8px;
      background: #FEF2F2;
      color: #DC2626;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-cancel-sm {
      padding: 8px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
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
          <input type="text" id="topSearchInput" placeholder="Search students, courses, internships..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('8 internship programs active (124 enrolled students)')" title="Notifications">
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

    <!-- SPLIT WORKSPACE -->
    <div class="split-shell">

      <!-- LEFT AREA -->
      <div class="left-main">

        <div class="breadcrumbs">
          <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i> Dashboard</a>
          <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
          <a href="admin-internships.html">Internship Management</a>
          <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
          <span class="current">Internships</span>
        </div>

        <div class="header-title-bar">
          <div class="page-title-text">
            <h1>Internships</h1>
            <p>Create and manage internship programs for your students.</p>
          </div>
          <button class="btn-primary" onclick="startNewInternship()">
            <i class="fa-solid fa-plus"></i> Add Internship
          </button>
        </div>

        <!-- 4 KPI CARDS -->
        <div class="kpi-grid-4">
          <div class="kpi-card">
            <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-briefcase"></i></div>
            <div>
              <div class="kpi-val" id="kpiTotal">8</div>
              <div class="kpi-lbl">Total Internships</div>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-users"></i></div>
            <div>
              <div class="kpi-val" id="kpiEnrolled">124</div>
              <div class="kpi-lbl">Total Enrolled</div>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-circle-check"></i></div>
            <div>
              <div class="kpi-val" id="kpiCompleted">96</div>
              <div class="kpi-lbl">Completed</div>
            </div>
          </div>

          <div class="kpi-card">
            <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-clock"></i></div>
            <div>
              <div class="kpi-val" id="kpiOngoing">18</div>
              <div class="kpi-lbl">Ongoing</div>
            </div>
          </div>
        </div>

        <!-- TABLE CARD -->
        <div class="panel-card">
          <div class="filters-bar">
            <div class="search-mini">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="tableSearchInput" placeholder="Search internships..." onkeyup="onSearch(this.value)">
            </div>

            <select class="f-select" id="filterTrack" onchange="applyFilters()">
              <option value="All Tracks">All Tracks</option>
              <option value="Data Analytics">Data Analytics</option>
              <option value="Data Science">Data Science</option>
              <option value="AI / ML">AI / ML</option>
              <option value="Digital Marketing">Digital Marketing</option>
              <option value="Full Stack">Full Stack</option>
              <option value="HR">HR</option>
              <option value="Sales & Marketing">Sales & Marketing</option>
              <option value="Entrepreneurship">Entrepreneurship</option>
            </select>

            <select class="f-select" id="filterStatus" onchange="applyFilters()">
              <option value="All Status">All Status</option>
              <option value="Published">Published</option>
              <option value="Upcoming">Upcoming</option>
              <option value="Draft">Draft</option>
            </select>

            <select class="f-select" id="filterDuration" onchange="applyFilters()">
              <option value="All Duration">All Duration</option>
              <option value="6 Months">6 Months</option>
              <option value="3 Months">3 Months</option>
              <option value="4 Months">4 Months</option>
            </select>

            <button class="btn-reset" onclick="resetFilters()">Reset</button>
          </div>

          <div class="table-wrap">
            <table class="int-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="document.querySelectorAll('.r-chk').forEach(c=>c.checked=this.checked)"></th>
                  <th>#</th>
                  <th>Internship Title</th>
                  <th>Track</th>
                  <th>Duration</th>
                  <th>Start Date</th>
                  <th>Enrolled</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="internshipsBody"></tbody>
            </table>
          </div>

          <div class="pagination-row">
            <div id="pgSummary">Showing 1 to 8 of 8 internships</div>
            <div class="pg-btns">
              <button class="pg-btn"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="pg-btn active">1</button>
              <button class="pg-btn"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

      </div>

      <!-- RIGHT PANEL: EDIT / CREATE INTERNSHIP -->
      <div class="drawer-card">
        <div class="drawer-head">
          <div>
            <h2 id="drawerTitle">Edit Internship</h2>
            <p id="drawerSub">Update internship details, duration, projects and settings.</p>
          </div>
          <button class="drawer-close" onclick="startNewInternship()" title="Reset to New">&times;</button>
        </div>

        <input type="hidden" id="editId">

        <div class="f-group">
          <label>Internship Title <span class="req">*</span></label>
          <input type="text" class="f-input" id="fTitle" value="Data Analytics Internship">
        </div>

        <div class="f-group">
          <label>Track <span class="req">*</span></label>
          <select class="f-select" id="fTrack">
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science">Data Science</option>
            <option value="AI / ML">AI / ML</option>
            <option value="Digital Marketing">Digital Marketing</option>
            <option value="Full Stack">Full Stack</option>
            <option value="HR">HR</option>
            <option value="Sales & Marketing">Sales & Marketing</option>
            <option value="Entrepreneurship">Entrepreneurship</option>
          </select>
        </div>

        <div class="f-group">
          <label>Description <span class="req">*</span></label>
          <div class="editor-box">
            <div class="editor-tb">
              <button type="button">B</button>
              <button type="button" style="font-style:italic;">I</button>
              <button type="button" style="text-decoration:underline;">U</button>
              <button type="button"><i class="fa-solid fa-list-ul"></i></button>
              <button type="button"><i class="fa-solid fa-link"></i></button>
            </div>
            <textarea id="fDesc" maxlength="1000" onkeyup="updateCounts()"></textarea>
          </div>
          <div class="char-cnt" id="descCnt">0 / 1000 characters</div>
        </div>

        <div class="f-grid-2">
          <div class="f-group">
            <label>Duration <span class="req">*</span></label>
            <select class="f-select" id="fDuration">
              <option value="6 Months">6 Months</option>
              <option value="4 Months">4 Months</option>
              <option value="3 Months">3 Months</option>
            </select>
          </div>
          <div class="f-group">
            <label>Start Date <span class="req">*</span></label>
            <input type="text" class="f-input" id="fStartDate" value="01 Nov 2025">
          </div>
        </div>

        <div class="f-group">
          <label>Key Highlights</label>
          <textarea class="f-textarea" rows="4" id="fHighlights" maxlength="5000" onkeyup="updateCounts()"></textarea>
          <div class="char-cnt" id="highCnt">0 / 5000 characters</div>
        </div>

        <div class="f-group">
          <label>Projects (Optional)</label>
          <div id="projectsContainer"></div>
          <button type="button" class="btn-add-proj" onclick="addProjectField()">+ Add Project</button>
        </div>

        <div style="font-size:12px;font-weight:800;margin-top:2px;">Settings</div>
        <div class="f-grid-2">
          <div class="f-group">
            <label>Status <span class="req">*</span></label>
            <select class="f-select" id="fStatus">
              <option value="Published">Published</option>
              <option value="Upcoming">Upcoming</option>
              <option value="Draft">Draft</option>
            </select>
          </div>
          <div class="f-group">
            <label>Enrollment Limit (Optional)</label>
            <input type="number" class="f-input" id="fLimit" value="50">
          </div>
        </div>

        <div class="show-toggle-row">
          <label class="toggle-switch">
            <input type="checkbox" id="fShowStudents" checked>
            <span class="toggle-slider"></span>
          </label>
          <div>
            <div style="font-size:12px;font-weight:700;">Show to Students</div>
            <div style="font-size:10px;color:var(--text-muted);">Visible in student portal for enrollment</div>
          </div>
        </div>

        <div class="drawer-foot">
          <button type="button" class="btn-del-outline" id="btnDrawerDelete" onclick="deleteSelected()">
            <i class="fa-regular fa-trash-can"></i> Delete
          </button>
          <div style="display:flex;gap:8px;">
            <button type="button" class="btn-cancel-sm" onclick="cancelEdit()">Cancel</button>
            <button type="button" class="btn-primary" style="padding:8px 14px;font-size:12px;" id="btnSaveForm" onclick="saveInternship()">Update Internship</button>
          </div>
        </div>

      </div>

    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allInternships = [];
    let filteredInternships = [];
    let selectedId = null;
    let searchTerm = '';

    const TRACK_STYLES = {
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#F3E8FF;color:#7C3AED;',
      'AI / ML': 'background:#FCE7F3;color:#BE185D;',
      'Digital Marketing': 'background:#FEF3C7;color:#B45309;',
      'Full Stack': 'background:#FEE2E2;color:#B91C1C;',
      'HR': 'background:#DCFCE7;color:#15803D;',
      'Sales & Marketing': 'background:#E0E7FF;color:#3730A3;',
      'Entrepreneurship': 'background:#CCFBF1;color:#0F766E;'
    };

    function getStatusClass(st) {
      if (st === 'Upcoming') return 'st-upcoming';
      if (st === 'Draft') return 'st-draft';
      return 'st-published';
    }

    function updateCounts() {
      document.getElementById('descCnt').textContent = `${document.getElementById('fDesc').value.length} / 1000 characters`;
      document.getElementById('highCnt').textContent = `${document.getElementById('fHighlights').value.length} / 5000 characters`;
    }

    function renderProjectsInputs(arr) {
      const cont = document.getElementById('projectsContainer');
      const items = (arr && arr.length) ? arr : [''];
      cont.innerHTML = items.map((p, i) => `
        <div class="proj-row">
          <span class="proj-num">${i + 1}.</span>
          <input type="text" class="proj-inp" value="${p.replace(/"/g, '&quot;')}">
          <button type="button" class="act-del" onclick="this.parentElement.remove(); renumberProjects();"><i class="fa-regular fa-trash-can"></i></button>
        </div>
      `).join('');
    }

    function renumberProjects() {
      document.querySelectorAll('#projectsContainer .proj-num').forEach((el, i) => {
        el.textContent = `${i + 1}.`;
      });
    }

    function addProjectField() {
      const cont = document.getElementById('projectsContainer');
      const idx = cont.children.length + 1;
      const div = document.createElement('div');
      div.className = 'proj-row';
      div.innerHTML = `
        <span class="proj-num">${idx}.</span>
        <input type="text" class="proj-inp" placeholder="Project title">
        <button type="button" class="act-del" onclick="this.parentElement.remove(); renumberProjects();"><i class="fa-regular fa-trash-can"></i></button>
      `;
      cont.appendChild(div);
    }

    function populateDrawer(item) {
      if (!item) return;
      selectedId = item._id;
      document.getElementById('drawerTitle').textContent = 'Edit Internship';
      document.getElementById('drawerSub').textContent = 'Update internship details, duration, projects and settings.';
      document.getElementById('btnSaveForm').textContent = 'Update Internship';
      document.getElementById('btnDrawerDelete').style.display = '';

      document.getElementById('editId').value = item._id;
      document.getElementById('fTitle').value = item.title || '';
      document.getElementById('fTrack').value = item.track || 'Data Analytics';
      document.getElementById('fDesc').value = item.description || '';
      document.getElementById('fDuration').value = item.duration || '6 Months';
      document.getElementById('fStartDate').value = item.startDate || '';
      document.getElementById('fHighlights').value = item.highlights || '';
      document.getElementById('fStatus').value = item.status || 'Published';
      document.getElementById('fLimit').value = item.enrollmentLimit || 50;
      document.getElementById('fShowStudents').checked = !!item.showToStudents;
      renderProjectsInputs(item.projects || []);
      updateCounts();
      renderTable();
    }

    function startNewInternship() {
      selectedId = null;
      document.getElementById('drawerTitle').textContent = 'Add Internship';
      document.getElementById('drawerSub').textContent = 'Create a new internship track and publish to students.';
      document.getElementById('btnSaveForm').textContent = 'Create Internship';
      document.getElementById('btnDrawerDelete').style.display = 'none';

      document.getElementById('editId').value = '';
      document.getElementById('fTitle').value = '';
      document.getElementById('fTrack').value = 'Data Analytics';
      document.getElementById('fDesc').value = '';
      document.getElementById('fDuration').value = '6 Months';
      document.getElementById('fStartDate').value = '01 Dec 2026';
      document.getElementById('fHighlights').value = '• Real-world industry projects\\n• Mentor guidance\\n• Certificates on completion\\n• Placement assistance';
      document.getElementById('fStatus').value = 'Published';
      document.getElementById('fLimit').value = 50;
      document.getElementById('fShowStudents').checked = true;
      renderProjectsInputs(['Capstone Industry Project']);
      updateCounts();
      renderTable();
    }

    function cancelEdit() {
      if (allInternships.length) populateDrawer(allInternships[0]);
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      applyFilters();
    }

    function resetFilters() {
      searchTerm = '';
      document.getElementById('topSearchInput').value = '';
      document.getElementById('tableSearchInput').value = '';
      document.getElementById('filterTrack').value = 'All Tracks';
      document.getElementById('filterStatus').value = 'All Status';
      document.getElementById('filterDuration').value = 'All Duration';
      applyFilters();
    }

    function applyFilters() {
      const trk = document.getElementById('filterTrack').value;
      const st = document.getElementById('filterStatus').value;
      const dur = document.getElementById('filterDuration').value;

      filteredInternships = allInternships.filter(item => {
        if (trk !== 'All Tracks' && item.track !== trk) return false;
        if (st !== 'All Status' && item.status !== st) return false;
        if (dur !== 'All Duration' && item.duration !== dur) return false;
        if (searchTerm) {
          const hay = `${item.title} ${item.track} ${item.status} ${item.description}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
      renderTable();
    }

    function renderTable() {
      const tbody = document.getElementById('internshipsBody');
      if (filteredInternships.length === 0) {
        tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;padding:24px;color:var(--text-muted);">No internship programs found.</td></tr>';
        document.getElementById('pgSummary').textContent = 'Showing 0 internships';
        return;
      }

      tbody.innerHTML = filteredInternships.map((item, idx) => `
        <tr class="${item._id === selectedId ? 'selected-row' : ''}" onclick="selectRow('${item._id}')">
          <td onclick="event.stopPropagation()"><input type="checkbox" class="r-chk"></td>
          <td>${idx + 1}</td>
          <td><strong>${item.title}</strong></td>
          <td><span class="track-pill" style="${TRACK_STYLES[item.track] || 'background:#EFF6FF;color:#2563EB;'}">${item.track}</span></td>
          <td>${item.duration}</td>
          <td>${item.startDate}</td>
          <td>${item.enrolled}</td>
          <td><span class="st-pill ${getStatusClass(item.status)}">${item.status}</span></td>
          <td onclick="event.stopPropagation()">
            <button class="act-icon" title="View & Edit" onclick="selectRow('${item._id}')"><i class="fa-regular fa-eye"></i></button>
            <button class="act-icon" title="Edit" onclick="selectRow('${item._id}')"><i class="fa-solid fa-pen"></i></button>
            <button class="act-icon" title="Duplicate" onclick="duplicateItem('${item._id}')"><i class="fa-regular fa-copy"></i></button>
            <button class="act-del" title="Delete" onclick="deleteById('${item._id}')"><i class="fa-regular fa-trash-can"></i></button>
          </td>
        </tr>
      `).join('');

      document.getElementById('pgSummary').textContent =
        `Showing 1 to ${filteredInternships.length} of ${filteredInternships.length} internships`;
    }

    function selectRow(id) {
      const found = allInternships.find(i => i._id === id);
      if (found) populateDrawer(found);
    }

    function saveInternship() {
      const id = document.getElementById('editId').value;
      const projects = Array.from(document.querySelectorAll('.proj-inp')).map(i => i.value.trim()).filter(Boolean);
      const payload = {
        title: document.getElementById('fTitle').value.trim(),
        track: document.getElementById('fTrack').value,
        description: document.getElementById('fDesc').value.trim(),
        duration: document.getElementById('fDuration').value,
        startDate: document.getElementById('fStartDate').value.trim(),
        highlights: document.getElementById('fHighlights').value,
        projects,
        status: document.getElementById('fStatus').value,
        enrollmentLimit: Number(document.getElementById('fLimit').value) || 50,
        showToStudents: document.getElementById('fShowStudents').checked
      };

      if (!payload.title) {
        showToast('Internship Title is required');
        return;
      }

      const url = id ? `/api/admin/internships/${id}` : '/api/admin/internships';
      const method = id ? 'PUT' : 'POST';

      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast(res.message);
          loadInternships(res.internship ? res.internship._id : id);
        } else {
          showToast(res.message || 'Error saving internship');
        }
      });
    }

    function duplicateItem(id) {
      fetch(`/api/admin/internships/${id}/duplicate`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            loadInternships(res.internship ? res.internship._id : null);
          }
        });
    }

    function deleteById(id) {
      fetch(`/api/admin/internships/${id}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            if (selectedId === id) selectedId = null;
            loadInternships();
          }
        });
    }

    function deleteSelected() {
      if (selectedId) deleteById(selectedId);
    }

    function loadInternships(keepId) {
      fetch('/api/admin/internships')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allInternships = res.internships || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalInternships;
              document.getElementById('kpiEnrolled').textContent = res.kpis.totalEnrolled;
              document.getElementById('kpiCompleted').textContent = res.kpis.completed;
              document.getElementById('kpiOngoing').textContent = res.kpis.ongoing;
            }
            applyFilters();
            const target = keepId ? allInternships.find(i => i._id === keepId) : (allInternships[0] || null);
            if (target) populateDrawer(target);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', () => loadInternships());
  </script>
</body>
</html>
"""

with open('admin-internships.html', 'w', encoding='utf-8') as f:
    f.write(HTML_CONTENT)

print("Generated admin-internships.html successfully!")
