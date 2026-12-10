import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Task Templates | Tasks & Projects | Edurup Learning</title>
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
      grid-template-columns: 1.9fr 1fr;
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
    .tpl-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .tpl-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
      background: #FAFBFD;
      white-space: nowrap;
    }

    .tpl-table td {
      padding: 11px 8px;
      border-bottom: 1px solid var(--border-light);
      vertical-align: middle;
      white-space: nowrap;
    }

    .tpl-table tbody tr { cursor: pointer; transition: background 0.12s; }
    .tpl-table tbody tr:hover { background: #F8FAFC; }
    .tpl-table tbody tr.selected-row { background: #EFF6FF; }

    .cat-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .type-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 9px;
      border-radius: 6px;
      background: #F1F5F9;
      color: #334155;
      font-size: 11px;
      font-weight: 700;
    }

    .type-pill.proj {
      background: #EDE9FE;
      color: #6D28D9;
    }

    .st-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .st-active { background: #DCFCE7; color: #15803D; }
    .st-draft { background: #FEF3C7; color: #B45309; }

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

    /* Right Preview Card */
    .preview-banner {
      background: #FAFBFD;
      border: 1px solid var(--border-light);
      border-radius: 11px;
      padding: 13px;
      margin-bottom: 13px;
    }

    .prev-top-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 5px;
    }

    .prev-top-row h3 { font-size: 14.5px; font-weight: 800; color: var(--text-main); }
    .prev-desc { font-size: 12px; color: var(--text-muted); line-height: 1.45; }

    .meta-kv-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 12px;
    }

    .meta-kv {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }

    .meta-k { color: var(--text-muted); font-weight: 600; display: inline-flex; align-items: center; gap: 7px; }
    .meta-v { font-weight: 700; color: var(--text-main); display: inline-flex; align-items: center; gap: 5px; }

    .tags-wrap { display: flex; flex-wrap: wrap; gap: 5px; justify-content: flex-end; }
    .tag-chip {
      padding: 2px 8px;
      border-radius: 6px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 10.5px;
      font-weight: 700;
    }

    .checklist-title {
      font-size: 13px;
      font-weight: 800;
      margin-bottom: 9px;
    }

    .checklist-stack {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 14px;
    }

    .chk-row {
      display: flex;
      align-items: center;
      gap: 9px;
      font-size: 12px;
      font-weight: 500;
      color: var(--text-main);
      cursor: pointer;
    }

    .btn-view-full {
      width: 100%;
      padding: 9px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--primary);
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
    }
    .btn-view-full:hover { background: #EFF6FF; }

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
      max-width: 490px;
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
    .m-field input, .m-field select, .m-field textarea { padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px; font-size: 12.5px; outline: none; }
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
        <button class="header-icon-btn" onclick="showToast('24 reusable task & project templates ready')" title="Notifications">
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
        <a href="admin-tasks.html">Tasks & Projects</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Task Templates</span>
      </div>

      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-layer-group"></i>
          </div>
          <div class="page-title-text">
            <h1>Task Templates</h1>
            <p>Create and manage reusable task templates for courses, projects and internships.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openCreateModal()">
          <i class="fa-solid fa-plus"></i> Create Task Template
        </button>
      </div>

      <!-- 4 KPI CARDS -->
      <div class="kpi-grid-4">
        <div class="kpi-card kc-blue">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-layer-group"></i></div>
          <div>
            <div class="kpi-val" id="kpiTotal">24</div>
            <div class="kpi-lbl">Total Templates</div>
          </div>
        </div>

        <div class="kpi-card kc-green">
          <div class="kpi-icon-box ki-green"><i class="fa-solid fa-circle-play"></i></div>
          <div>
            <div class="kpi-val" id="kpiActive">12</div>
            <div class="kpi-lbl">Active Templates</div>
          </div>
        </div>

        <div class="kpi-card kc-purple">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-border-all"></i></div>
          <div>
            <div class="kpi-val" id="kpiCourse">4</div>
            <div class="kpi-lbl">Course Templates</div>
          </div>
        </div>

        <div class="kpi-card kc-amber">
          <div class="kpi-icon-box ki-amber"><i class="fa-solid fa-briefcase"></i></div>
          <div>
            <div class="kpi-val" id="kpiInternship">8</div>
            <div class="kpi-lbl">Internship Templates</div>
          </div>
        </div>
      </div>

      <!-- WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COLUMN -->
        <div class="left-col">

          <div class="tabs-row">
            <button class="tab-btn active" onclick="switchScope(this, 'All')">
              <i class="fa-solid fa-layer-group"></i> All Templates (<span id="cntAll">24</span>)
            </button>
            <button class="tab-btn" onclick="switchScope(this, 'Course')">
              <i class="fa-solid fa-book-open"></i> Course Tasks (<span id="cntCourse">8</span>)
            </button>
            <button class="tab-btn" onclick="switchScope(this, 'Project')">
              <i class="fa-solid fa-code"></i> Project Tasks (<span id="cntProject">6</span>)
            </button>
            <button class="tab-btn" onclick="switchScope(this, 'Internship')">
              <i class="fa-solid fa-briefcase"></i> Internship Tasks (<span id="cntInternship">10</span>)
            </button>
          </div>

          <div class="panel-card">
            <div class="card-head">
              <div class="card-title"><i class="fa-solid fa-layer-group"></i> Task Templates</div>

              <div class="table-tools">
                <div class="mini-search">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search templates..." onkeyup="onSearch(this.value)">
                </div>
                <select class="f-select" id="filterCategory" onchange="applyFilters()">
                  <option value="All Categories">All Categories</option>
                  <option value="Data Analytics">Data Analytics</option>
                  <option value="Data Science">Data Science</option>
                  <option value="Digital Marketing">Digital Marketing</option>
                  <option value="Full Stack Dev">Full Stack Dev</option>
                  <option value="HR Management">HR Management</option>
                </select>
              </div>
            </div>

            <div class="table-wrap">
              <table class="tpl-table">
                <thead>
                  <tr>
                    <th><input type="checkbox" onclick="document.querySelectorAll('.t-chk').forEach(c=>c.checked=this.checked)"></th>
                    <th>Template Name</th>
                    <th>Category</th>
                    <th>Type</th>
                    <th>Estimated Time</th>
                    <th style="text-align:center;">Usage</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="templatesBody"></tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="pgSummary">Showing 1 – 8 of 24 templates</div>
              <div class="pg-btns" id="pgControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COLUMN: TEMPLATE PREVIEW -->
        <div class="panel-card">
          <div class="card-head" style="margin-bottom:10px;">
            <div class="card-title"><i class="fa-regular fa-eye"></i> Template Preview</div>
          </div>

          <div class="preview-banner">
            <div class="prev-top-row">
              <h3 id="prevName">Power BI Dashboard Build</h3>
              <span class="type-pill proj" id="prevType"><i class="fa-solid fa-code"></i> Project</span>
            </div>
            <div class="prev-desc" id="prevDesc">Build an interactive Power BI dashboard using real-world data.</div>
          </div>

          <div class="meta-kv-list">
            <div class="meta-kv">
              <span class="meta-k"><i class="fa-solid fa-folder-open"></i> Category</span>
              <span class="meta-v" id="prevCategory">Data Analytics</span>
            </div>
            <div class="meta-kv">
              <span class="meta-k"><i class="fa-regular fa-clock"></i> Estimated Time</span>
              <span class="meta-v" id="prevTime">2 Days</span>
            </div>
            <div class="meta-kv">
              <span class="meta-k"><i class="fa-solid fa-signal"></i> Difficulty</span>
              <span class="meta-v" id="prevDiff">Intermediate</span>
            </div>
            <div class="meta-kv">
              <span class="meta-k"><i class="fa-solid fa-tag"></i> Tags</span>
              <div class="tags-wrap" id="prevTags"></div>
            </div>
          </div>

          <div class="checklist-title">Task Checklist (Sample)</div>
          <div class="checklist-stack" id="prevChecklist"></div>

          <button type="button" class="btn-view-full" onclick="openFullModal()">
            <i class="fa-regular fa-eye"></i> View Full Template
          </button>
        </div>

      </div>
    </div>
  </main>

  <!-- CREATE / EDIT MODAL -->
  <div class="modal-backdrop" id="tplModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle" style="font-size:16px;font-weight:800;">Create Task Template</h3>
        <button class="modal-close" onclick="closeModal('tplModal')">&times;</button>
      </div>
      <input type="hidden" id="editTplId">
      <div class="m-field">
        <label>Template Name *</label>
        <input type="text" id="mName" placeholder="e.g., Power BI Dashboard Build">
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Category</label>
          <select id="mCategory">
            <option>Data Analytics</option>
            <option>Data Science</option>
            <option>Digital Marketing</option>
            <option>Full Stack Dev</option>
            <option>HR Management</option>
          </select>
        </div>
        <div class="m-field">
          <label>Type</label>
          <select id="mType">
            <option value="Task">Task</option>
            <option value="Project">Project</option>
          </select>
        </div>
        <div class="m-field">
          <label>Scope</label>
          <select id="mScope">
            <option value="Course">Course Tasks</option>
            <option value="Project">Project Tasks</option>
            <option value="Internship">Internship Tasks</option>
          </select>
        </div>
        <div class="m-field">
          <label>Estimated Time</label>
          <input type="text" id="mTime" value="4 Hours">
        </div>
        <div class="m-field">
          <label>Difficulty</label>
          <select id="mDiff">
            <option>Beginner</option>
            <option selected>Intermediate</option>
            <option>Advanced</option>
          </select>
        </div>
        <div class="m-field">
          <label>Status</label>
          <select id="mStatus">
            <option value="Active">Active</option>
            <option value="Draft">Draft</option>
          </select>
        </div>
      </div>
      <div class="m-field">
        <label>Description</label>
        <textarea rows="3" id="mDesc" placeholder="Instructions & expected deliverables"></textarea>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="f-select" onclick="closeModal('tplModal')">Cancel</button>
        <button class="btn-primary" onclick="saveTemplateForm()">Save Template</button>
      </div>
    </div>
  </div>

  <!-- VIEW FULL MODAL -->
  <div class="modal-backdrop" id="fullModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Full Template Specification</h3>
        <button class="modal-close" onclick="closeModal('fullModal')">&times;</button>
      </div>
      <div id="fullBody" style="font-size:13px;line-height:1.6;"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="f-select" onclick="closeModal('fullModal')">Close</button>
        <button class="btn-primary" onclick="closeModal('fullModal'); window.location.href='admin-assign-tasks.html';">Use in Assign Tasks</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allTemplates = [];
    let filteredTemplates = [];
    let selectedScope = 'All';
    let selectedId = null;
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 8;

    const CAT_STYLES = {
      'Data Analytics': 'background:#DBEAFE;color:#1D4ED8;',
      'Data Science': 'background:#F3E8FF;color:#7C3AED;',
      'Digital Marketing': 'background:#FFEDD5;color:#C2410C;',
      'Full Stack Dev': 'background:#DBEAFE;color:#1D4ED8;',
      'HR Management': 'background:#DCFCE7;color:#15803D;',
      'Sales & Marketing': 'background:#FEF3C7;color:#B45309;'
    };

    function switchScope(btn, scope) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      selectedScope = scope;
      currentPage = 1;
      applyFilters();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      applyFilters();
    }

    function applyFilters() {
      const cat = document.getElementById('filterCategory').value;
      filteredTemplates = allTemplates.filter(t => {
        if (selectedScope !== 'All' && t.scope !== selectedScope) return false;
        if (cat !== 'All Categories' && t.category !== cat) return false;
        if (searchTerm) {
          const hay = `${t.name} ${t.category} ${t.type} ${t.status} ${(t.tags || []).join(' ')}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });
      renderTable();
    }

    function selectTemplate(id) {
      selectedId = id;
      const t = allTemplates.find(x => x._id === id);
      if (!t) return;

      document.getElementById('prevName').textContent = t.name;
      const typeEl = document.getElementById('prevType');
      typeEl.className = `type-pill ${t.type === 'Project' ? 'proj' : ''}`;
      typeEl.innerHTML = t.type === 'Project'
        ? '<i class="fa-solid fa-code"></i> Project'
        : '<i class="fa-regular fa-file-lines"></i> Task';
      document.getElementById('prevDesc').textContent = t.description || '';
      document.getElementById('prevCategory').textContent = t.category;
      document.getElementById('prevTime').textContent = t.estimatedTime;
      document.getElementById('prevDiff').textContent = t.difficulty || 'Intermediate';

      document.getElementById('prevTags').innerHTML = (t.tags || ['General']).map(tag =>
        `<span class="tag-chip">${tag}</span>`
      ).join('');

      const list = t.checklist && t.checklist.length ? t.checklist : [{ text: 'Review task brief', done: true }, { text: 'Submit deliverable', done: false }];
      document.getElementById('prevChecklist').innerHTML = list.map(item => `
        <div class="chk-row">
          ${item.done
            ? '<i class="fa-solid fa-circle-check" style="color:#16A34A;font-size:15px;"></i>'
            : '<i class="fa-regular fa-circle" style="color:#94A3B8;font-size:15px;"></i>'}
          <span>${item.text}</span>
        </div>
      `).join('');

      renderTable();
    }

    function renderTable() {
      const tbody = document.getElementById('templatesBody');
      const total = filteredTemplates.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;

      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filteredTemplates.slice(startIdx, startIdx + PAGE_SIZE);

      tbody.innerHTML = pageRows.length === 0
        ? '<tr><td colspan="8" style="text-align:center;padding:24px;color:var(--text-muted);">No matching task templates found.</td></tr>'
        : pageRows.map(t => `
          <tr class="${t._id === selectedId ? 'selected-row' : ''}" onclick="selectTemplate('${t._id}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="t-chk"></td>
            <td><strong>${t.name}</strong></td>
            <td><span class="cat-pill" style="${CAT_STYLES[t.category] || 'background:#EFF6FF;color:#2563EB;'}">${t.category}</span></td>
            <td>
              <span class="type-pill ${t.type === 'Project' ? 'proj' : ''}">
                ${t.type === 'Project' ? '<i class="fa-solid fa-code"></i>' : '<i class="fa-regular fa-file-lines"></i>'} ${t.type}
              </span>
            </td>
            <td>${t.estimatedTime}</td>
            <td style="text-align:center;"><strong>${t.usage}</strong></td>
            <td><span class="st-pill ${t.status === 'Draft' ? 'st-draft' : 'st-active'}">${t.status}</span></td>
            <td onclick="event.stopPropagation()">
              <button class="act-btn" title="Edit" onclick="openEditModal('${t._id}')"><i class="fa-solid fa-pen"></i></button>
              <button class="act-btn" title="Duplicate" onclick="duplicateTemplate('${t._id}')"><i class="fa-regular fa-copy"></i></button>
              <button class="act-btn" title="Delete" onclick="deleteTemplate('${t._id}')"><i class="fa-regular fa-trash-can"></i></button>
            </td>
          </tr>
        `).join('');

      document.getElementById('pgSummary').textContent =
        `Showing ${total ? startIdx + 1 : 0} – ${startIdx + pageRows.length} of ${total} templates`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('pgControls').innerHTML = pgHtml;
    }

    function goPage(p) { currentPage = p; renderTable(); }

    function openCreateModal() {
      document.getElementById('modalTitle').textContent = 'Create Task Template';
      document.getElementById('editTplId').value = '';
      document.getElementById('mName').value = '';
      document.getElementById('mCategory').value = 'Data Analytics';
      document.getElementById('mType').value = 'Task';
      document.getElementById('mScope').value = 'Course';
      document.getElementById('mTime').value = '4 Hours';
      document.getElementById('mDiff').value = 'Intermediate';
      document.getElementById('mStatus').value = 'Active';
      document.getElementById('mDesc').value = '';
      document.getElementById('tplModal').classList.add('open');
    }

    function openEditModal(id) {
      const t = allTemplates.find(x => x._id === id);
      if (!t) return;
      document.getElementById('modalTitle').textContent = `Edit Template – ${t.name}`;
      document.getElementById('editTplId').value = t._id;
      document.getElementById('mName').value = t.name;
      document.getElementById('mCategory').value = t.category;
      document.getElementById('mType').value = t.type;
      document.getElementById('mScope').value = t.scope;
      document.getElementById('mTime').value = t.estimatedTime;
      document.getElementById('mDiff').value = t.difficulty || 'Intermediate';
      document.getElementById('mStatus').value = t.status;
      document.getElementById('mDesc').value = t.description || '';
      document.getElementById('tplModal').classList.add('open');
    }

    function openFullModal() {
      const t = allTemplates.find(x => x._id === selectedId);
      if (!t) return;
      document.getElementById('fullBody').innerHTML = `
        <div style="font-size:16px;font-weight:800;margin-bottom:6px;">${t.name}</div>
        <p style="color:var(--text-muted);margin-bottom:10px;">${t.description}</p>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;background:#FAFBFD;padding:12px;border-radius:10px;border:1px solid var(--border-light);">
          <div><strong>Category:</strong> ${t.category}</div>
          <div><strong>Type:</strong> ${t.type}</div>
          <div><strong>Time:</strong> ${t.estimatedTime}</div>
          <div><strong>Difficulty:</strong> ${t.difficulty}</div>
        </div>
      `;
      document.getElementById('fullModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function saveTemplateForm() {
      const id = document.getElementById('editTplId').value;
      const payload = {
        name: document.getElementById('mName').value.trim(),
        category: document.getElementById('mCategory').value,
        type: document.getElementById('mType').value,
        scope: document.getElementById('mScope').value,
        estimatedTime: document.getElementById('mTime').value.trim(),
        difficulty: document.getElementById('mDiff').value,
        status: document.getElementById('mStatus').value,
        description: document.getElementById('mDesc').value.trim()
      };
      if (!payload.name) {
        showToast('Please enter template name');
        return;
      }

      const url = id ? `/api/admin/tasks/templates/${id}` : '/api/admin/tasks/templates/create';
      const method = id ? 'PUT' : 'POST';

      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('tplModal');
          showToast(res.message);
          loadTemplates(res.template ? res.template._id : null);
        }
      });
    }

    function duplicateTemplate(id) {
      fetch(`/api/admin/tasks/templates/${id}/duplicate`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            loadTemplates(res.template ? res.template._id : null);
          }
        });
    }

    function deleteTemplate(id) {
      fetch(`/api/admin/tasks/templates/${id}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            if (selectedId === id) selectedId = null;
            loadTemplates();
          }
        });
    }

    function loadTemplates(keepId) {
      fetch('/api/admin/tasks/templates')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allTemplates = res.templates || [];
            if (res.kpis) {
              document.getElementById('kpiTotal').textContent = res.kpis.totalTemplates;
              document.getElementById('kpiActive').textContent = res.kpis.activeTemplates;
              document.getElementById('kpiCourse').textContent = res.kpis.courseTemplates;
              document.getElementById('kpiInternship').textContent = res.kpis.internshipTemplates;
            }
            if (res.tabCounts) {
              document.getElementById('cntAll').textContent = res.tabCounts.all;
              document.getElementById('cntCourse').textContent = res.tabCounts.Course;
              document.getElementById('cntProject').textContent = res.tabCounts.Project;
              document.getElementById('cntInternship').textContent = res.tabCounts.Internship;
            }
            applyFilters();
            const defTarget = keepId
              ? allTemplates.find(t => t._id === keepId)
              : (allTemplates.find(t => t.name === 'Power BI Dashboard Build') || allTemplates[0]);
            if (defTarget) selectTemplate(defTarget._id);
          }
        });
    }

    window.addEventListener('DOMContentLoaded', () => loadTemplates());
  </script>
</body>
</html>
"""

for fname in [
    'admin-task-templates.html',
    'admin-tasks-templates.html',
    'task-templates.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-task-templates.html and aliases successfully!")
