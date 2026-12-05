import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Campaigns | Communications | Edurup Learning</title>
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
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .page-title-text h1 { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.2; }
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 3px; }

    .title-actions {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .date-range-select {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      font-size: 13px;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
    }

    .date-range-select select {
      border: none;
      background: transparent;
      font-size: 13px;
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
      transition: background 0.15s;
    }

    .btn-primary:hover { background: var(--primary-hover); }

    /* ---------------- 7 KPI CARDS ROW ---------------- */
    .kpi-grid-7 {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 10px;
    }

    @media (max-width: 1380px) { .kpi-grid-7 { grid-template-columns: repeat(4, 1fr); } }
    @media (max-width: 820px) { .kpi-grid-7 { grid-template-columns: repeat(2, 1fr); } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 13px;
      display: flex;
      align-items: center;
      gap: 10px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      min-width: 0;
    }

    .kpi-icon-box {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
      flex-shrink: 0;
    }

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-pink { background: #FCE7F3; color: #DB2777; }

    .kpi-body { min-width: 0; }
    .kpi-val { font-size: 16.5px; font-weight: 800; color: var(--text-main); line-height: 1.15; white-space: nowrap; }
    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); margin-top: 2px; white-space: nowrap; }
    .kpi-pill {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 6px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }
    .kp-green { background: #DCFCE7; color: #15803D; }
    .kp-amber { background: #FEF3C7; color: #B45309; }
    .kp-purple { background: #F3E8FF; color: #7C3AED; }
    .kp-pink { background: #FCE7F3; color: #BE185D; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    .left-column {
      display: flex;
      flex-direction: column;
      gap: 12px;
      min-width: 0;
    }

    /* Channel Tabs */
    .channel-tabs-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .channel-tab {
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
      transition: all 0.15s;
    }

    .channel-tab:hover { border-color: #CBD5E1; background: #F8FAFC; }
    .channel-tab.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* Main Panel Card */
    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    /* Filter Bar */
    .filters-bar {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 14px;
    }

    .filters-left {
      display: flex;
      align-items: flex-end;
      gap: 10px;
      flex-wrap: wrap;
    }

    .filter-group {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .filter-group label {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
    }

    .filter-select, .date-pill-btn {
      padding: 7px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
      cursor: pointer;
    }

    .table-search-wrap {
      position: relative;
      min-width: 185px;
      flex: 1;
      max-width: 240px;
    }

    .table-search-wrap i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .table-search-wrap input {
      width: 100%;
      padding: 7px 12px 7px 31px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FAFBFD;
      outline: none;
    }

    /* Campaigns Table */
    .table-wrap { overflow-x: auto; }
    .camp-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .camp-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 7px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .camp-table td {
      padding: 10px 7px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .camp-table tbody tr {
      cursor: pointer;
      transition: background 0.12s;
    }

    .camp-table tbody tr:hover { background: #F8FAFC; }
    .camp-table tbody tr.selected-row { background: #EFF6FF; }

    .aud-badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .aud-leads { background: #DBEAFE; color: #1D4ED8; }
    .aud-students { background: #F3E8FF; color: #7C3AED; }
    .aud-college { background: #FEE2E2; color: #DC2626; }

    .st-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }
    .st-completed { background: #DCFCE7; color: #15803D; }
    .st-scheduled { background: #FEF3C7; color: #B45309; }

    .act-btn {
      background: none;
      border: none;
      color: #2563EB;
      cursor: pointer;
      font-size: 13px;
      padding: 3px 4px;
    }

    .act-dots {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 13px;
      padding: 3px 4px;
    }

    /* Pagination */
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

    .page-btns {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .pg-btn {
      width: 30px;
      height: 30px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }

    .pg-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }

    /* ---------------- RIGHT COLUMN: CAMPAIGN DETAILS ---------------- */
    .details-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 10px;
    }

    .details-head-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .details-head-title i { color: var(--primary); }

    .detail-camp-title {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 4px;
    }

    .detail-camp-desc {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.45;
      margin-bottom: 12px;
    }

    .meta-table {
      display: flex;
      flex-direction: column;
      gap: 7px;
      padding: 10px 0 12px;
      border-top: 1px solid var(--border-light);
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 13px;
    }

    .meta-row {
      display: grid;
      grid-template-columns: 112px 12px 1fr;
      align-items: center;
      font-size: 12px;
    }

    .meta-k { color: var(--text-muted); font-weight: 600; display: inline-flex; align-items: center; gap: 6px; }
    .meta-v { color: var(--text-main); font-weight: 700; display: inline-flex; align-items: center; gap: 6px; }

    .sub-sec-title {
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 10px;
    }

    .sub-sec-title i { color: var(--primary); }

    .perf-mini-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 7px;
      margin-bottom: 14px;
    }

    @media (max-width: 560px) { .perf-mini-grid { grid-template-columns: repeat(2, 1fr); } }

    .perf-tile {
      border-radius: 10px;
      padding: 9px 7px;
      border: 1px solid var(--border-light);
      background: #FAFBFD;
      text-align: center;
    }

    .perf-tile-val { font-size: 13.5px; font-weight: 800; color: var(--text-main); }
    .perf-tile-lbl { font-size: 10px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }
    .perf-tile-pct {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 5px;
      border-radius: 4px;
      font-size: 9.5px;
      font-weight: 700;
    }

    /* Message Preview WhatsApp-style Bubble */
    .preview-canvas {
      background: #ECE5DD;
      background-image: radial-gradient(rgba(0,0,0,0.03) 1px, transparent 0);
      background-size: 16px 16px;
      border-radius: 12px;
      padding: 12px;
      border: 1px solid var(--border-light);
      margin-bottom: 14px;
    }

    .preview-bubble {
      background: #FFFFFF;
      border-radius: 10px;
      padding: 12px 14px 8px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
      font-size: 12px;
      line-height: 1.55;
      color: var(--text-main);
      white-space: pre-line;
      word-break: break-word;
    }

    .preview-time {
      text-align: right;
      font-size: 10px;
      color: var(--text-sub);
      margin-top: 6px;
      font-weight: 600;
    }

    /* Footer Buttons */
    .detail-actions {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 7px;
    }

    @media (max-width: 560px) { .detail-actions { grid-template-columns: repeat(2, 1fr); } }

    .btn-outline-sm {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
    }

    .btn-outline-sm:hover { background: #F8FAFC; }

    .btn-danger-sm {
      padding: 8px 6px;
      border-radius: 8px;
      border: 1px solid #FECACA;
      background: #FEF2F2;
      color: #DC2626;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
    }

    .btn-danger-sm:hover { background: #FEE2E2; }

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
      max-width: 540px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 10px;
    }

    .modal-head h3 { font-size: 16px; font-weight: 800; color: var(--text-main); }

    .modal-close {
      background: none;
      border: none;
      font-size: 18px;
      color: var(--text-muted);
      cursor: pointer;
    }

    .form-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }

    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; color: var(--text-main); }
    .m-field input, .m-field select, .m-field textarea {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
    }

    .modal-foot {
      display: flex;
      justify-content: flex-end;
      gap: 10px;
      padding-top: 6px;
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
          <input type="text" id="topSearchInput" placeholder="Search campaigns by name, channel, course..." onkeyup="onSearchChange(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('90.6% campaign delivery rate over the last 30 days')" title="Notifications">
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
        <a href="admin-dashboard.html"><i class="fa-solid fa-house"></i> Dashboard</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <a href="admin-campaigns.html">Communications</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Campaigns</span>
      </div>

      <!-- TITLE & HEADER ACTIONS -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-bullhorn"></i>
          </div>
          <div class="page-title-text">
            <h1>Campaigns</h1>
            <p>Create, schedule and manage multi-channel communication campaigns for students, leads and batches.</p>
          </div>
        </div>

        <div class="title-actions">
          <div class="date-range-select">
            <i class="fa-regular fa-calendar"></i>
            <select onchange="showToast('Filtered period: ' + this.value)">
              <option>Last 30 Days</option>
              <option>Last 7 Days</option>
              <option>Last 90 Days</option>
              <option>This Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="openCreateCampaignModal()">
            <i class="fa-solid fa-plus"></i> Create Campaign
          </button>
        </div>
      </div>

      <!-- 7 KPI CARDS -->
      <div class="kpi-grid-7">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-paper-plane"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiTotal">24</div>
            <div class="kpi-lbl">Total Campaigns</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiCompleted">21</div>
            <div class="kpi-lbl">Completed</div>
            <span class="kpi-pill kp-green" id="kpiCompletedPct">(87.5%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-calendar-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiScheduled">3</div>
            <div class="kpi-lbl">Scheduled</div>
            <span class="kpi-pill kp-amber" id="kpiScheduledPct">(12.5%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-circle-play"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,24,500</div>
            <div class="kpi-lbl">Messages Sent</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-envelope-open"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,12,780</div>
            <div class="kpi-lbl">Delivered</div>
            <span class="kpi-pill kp-green">(90.6%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-chart-column"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">42,180</div>
            <div class="kpi-lbl">Opened</div>
            <span class="kpi-pill kp-purple">(37.4%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-pink"><i class="fa-solid fa-arrow-pointer"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">8,950</div>
            <div class="kpi-lbl">Clicked</div>
            <span class="kpi-pill kp-pink">(8.0%)</span>
          </div>
        </div>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COLUMN -->
        <div class="left-column">

          <!-- CHANNEL TABS -->
          <div class="channel-tabs-row">
            <button class="channel-tab active" data-ch="All" onclick="selectChannelTab(this, 'All')">
              <i class="fa-solid fa-layer-group"></i> All Campaigns (<span id="cntAll">24</span>)
            </button>
            <button class="channel-tab" data-ch="WhatsApp" onclick="selectChannelTab(this, 'WhatsApp')">
              <i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i> WhatsApp (<span id="cntWhatsApp">9</span>)
            </button>
            <button class="channel-tab" data-ch="Email" onclick="selectChannelTab(this, 'Email')">
              <i class="fa-regular fa-envelope" style="color:#2563EB;"></i> Email (<span id="cntEmail">7</span>)
            </button>
            <button class="channel-tab" data-ch="SMS" onclick="selectChannelTab(this, 'SMS')">
              <i class="fa-regular fa-comment-dots" style="color:#2563EB;"></i> SMS (<span id="cntSMS">5</span>)
            </button>
            <button class="channel-tab" data-ch="In-App" onclick="selectChannelTab(this, 'In-App')">
              <i class="fa-regular fa-bell" style="color:#475569;"></i> In-App (<span id="cntInApp">3</span>)
            </button>
          </div>

          <!-- TABLE CARD -->
          <div class="panel-card">
            <div class="filters-bar">
              <div class="filters-left">
                <div class="filter-group">
                  <label>Course</label>
                  <select class="filter-select" id="filterCourse" onchange="applyFilters()">
                    <option value="All Courses">All Courses</option>
                    <option value="Data Science">Data Science</option>
                    <option value="Data Analytics">Data Analytics</option>
                    <option value="Full Stack Developer">Full Stack Developer</option>
                    <option value="Python Full Stack">Python Full Stack</option>
                    <option value="Digital Marketing">Digital Marketing</option>
                    <option value="Cloud (AWS & Azure)">Cloud (AWS & Azure)</option>
                  </select>
                </div>

                <div class="filter-group">
                  <label>Audience</label>
                  <select class="filter-select" id="filterAudience" onchange="applyFilters()">
                    <option value="All Audiences">All Audiences</option>
                    <option value="Leads">Leads</option>
                    <option value="Students">Students</option>
                    <option value="College">College</option>
                  </select>
                </div>

                <div class="filter-group">
                  <label>Status</label>
                  <select class="filter-select" id="filterStatus" onchange="applyFilters()">
                    <option value="All Status">All Status</option>
                    <option value="Completed">Completed</option>
                    <option value="Scheduled">Scheduled</option>
                  </select>
                </div>

                <div class="filter-group">
                  <label>Date Range</label>
                  <button type="button" class="date-pill-btn" onclick="showToast('Showing campaigns for Nov–Dec 2026')">
                    <i class="fa-regular fa-calendar" style="margin-right:5px;color:#64748B;"></i> Select Period
                  </button>
                </div>
              </div>

              <div class="table-search-wrap">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="tableSearchInput" placeholder="Search campaign..." onkeyup="onSearchChange(this.value)">
              </div>
            </div>

            <div class="table-wrap">
              <table class="camp-table">
                <thead>
                  <tr>
                    <th><input type="checkbox" onclick="toggleSelectAll(this)"></th>
                    <th>#</th>
                    <th>Campaign Name</th>
                    <th>Channel</th>
                    <th>Audience</th>
                    <th>Sent</th>
                    <th>Delivered</th>
                    <th>Open / Click</th>
                    <th>Status</th>
                    <th>Date & Time</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="campaignsTableBody">
                  <!-- Populated by JS -->
                </tbody>
              </table>
            </div>

            <div class="pagination-row">
              <div id="paginationSummary">Showing 1 to 10 of 24 campaigns</div>
              <div class="page-btns" id="paginationControls"></div>
            </div>
          </div>

        </div>

        <!-- RIGHT COLUMN: CAMPAIGN DETAILS -->
        <div class="panel-card" id="campaignDetailsCard">
          <div class="details-head">
            <div class="details-head-title">
              <i class="fa-solid fa-bullhorn"></i> Campaign Details
            </div>
            <span class="st-pill st-completed" id="detStatus">Completed</span>
          </div>

          <div class="detail-camp-title" id="detName">Data Science Demo Invitation</div>
          <div class="detail-camp-desc" id="detDesc">Invite leads to attend the free online demo class for Data Science course.</div>

          <div class="meta-table">
            <div class="meta-row">
              <span class="meta-k"><i class="fa-regular fa-comment-dots"></i> Channel</span>
              <span>:</span>
              <span class="meta-v" id="detChannel"><i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i> WhatsApp</span>
            </div>
            <div class="meta-row">
              <span class="meta-k"><i class="fa-solid fa-users"></i> Audience</span>
              <span>:</span>
              <span class="meta-v" id="detAudience">Leads (12,840)</span>
            </div>
            <div class="meta-row">
              <span class="meta-k"><i class="fa-solid fa-book-open"></i> Course</span>
              <span>:</span>
              <span class="meta-v" id="detCourse">Data Science</span>
            </div>
            <div class="meta-row">
              <span class="meta-k"><i class="fa-regular fa-calendar"></i> Sent On</span>
              <span>:</span>
              <span class="meta-v" id="detSentOn">Nov 26, 2026, 10:00 AM</span>
            </div>
            <div class="meta-row">
              <span class="meta-k"><i class="fa-regular fa-circle-check"></i> Completed On</span>
              <span>:</span>
              <span class="meta-v" id="detCompletedOn">Nov 26, 2026, 10:15 AM</span>
            </div>
          </div>

          <div class="sub-sec-title"><i class="fa-solid fa-chart-line"></i> Campaign Performance</div>
          <div class="perf-mini-grid">
            <div class="perf-tile">
              <div class="perf-tile-val" id="detSentVal">12,840</div>
              <div class="perf-tile-lbl">Sent</div>
            </div>
            <div class="perf-tile">
              <div class="perf-tile-val" id="detDelivVal">11,920</div>
              <div class="perf-tile-lbl">Delivered</div>
              <span class="perf-tile-pct kp-green" id="detDelivPct">(92.8%)</span>
            </div>
            <div class="perf-tile">
              <div class="perf-tile-val" id="detOpenVal">5,520</div>
              <div class="perf-tile-lbl">Opened</div>
              <span class="perf-tile-pct" style="background:#DBEAFE;color:#1D4ED8;" id="detOpenPct">(46.3%)</span>
            </div>
            <div class="perf-tile">
              <div class="perf-tile-val" id="detClickVal">1,088</div>
              <div class="perf-tile-lbl">Clicked</div>
              <span class="perf-tile-pct kp-pink" id="detClickPct">(9.1%)</span>
            </div>
          </div>

          <div class="sub-sec-title"><i class="fa-regular fa-clock"></i> Message Preview</div>
          <div class="preview-canvas">
            <div class="preview-bubble">
              <div id="detMessagePreview"></div>
              <div class="preview-time" id="detPreviewTime">10:00 AM</div>
            </div>
          </div>

          <div class="detail-actions">
            <button class="btn-outline-sm" onclick="duplicateSelectedCampaign()"><i class="fa-regular fa-copy"></i> Duplicate</button>
            <button class="btn-outline-sm" onclick="openEditCampaignModal()"><i class="fa-regular fa-pen-to-square"></i> Edit</button>
            <button class="btn-outline-sm" onclick="openReportModal()"><i class="fa-solid fa-chart-simple"></i> View Report</button>
            <button class="btn-danger-sm" onclick="deleteSelectedCampaign()"><i class="fa-regular fa-trash-can"></i> Delete</button>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- CREATE / EDIT CAMPAIGN MODAL -->
  <div class="modal-backdrop" id="campaignModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="modalTitle">Create Campaign</h3>
        <button class="modal-close" onclick="closeModal('campaignModal')">&times;</button>
      </div>
      <input type="hidden" id="editCampId">
      <div class="m-field">
        <label>Campaign Name *</label>
        <input type="text" id="mName" placeholder="e.g., Data Science Demo Invitation">
      </div>
      <div class="m-field">
        <label>Description</label>
        <input type="text" id="mDesc" placeholder="Short goal or summary">
      </div>
      <div class="form-grid-2">
        <div class="m-field">
          <label>Channel</label>
          <select id="mChannel">
            <option value="WhatsApp">WhatsApp</option>
            <option value="Email">Email</option>
            <option value="SMS">SMS</option>
            <option value="In-App">In-App</option>
          </select>
        </div>
        <div class="m-field">
          <label>Audience</label>
          <select id="mAudience">
            <option value="Leads">Leads</option>
            <option value="Students">Students</option>
            <option value="College">College</option>
          </select>
        </div>
        <div class="m-field">
          <label>Course</label>
          <select id="mCourse">
            <option value="Data Science">Data Science</option>
            <option value="Data Analytics">Data Analytics</option>
            <option value="Full Stack Developer">Full Stack Developer</option>
            <option value="Python Full Stack">Python Full Stack</option>
            <option value="Digital Marketing">Digital Marketing</option>
            <option value="All Courses">All Courses</option>
          </select>
        </div>
        <div class="m-field">
          <label>Status</label>
          <select id="mStatus">
            <option value="Completed">Completed</option>
            <option value="Scheduled">Scheduled</option>
          </select>
        </div>
      </div>
      <div class="m-field">
        <label>Target Recipients</label>
        <input type="number" id="mSent" value="3500">
      </div>
      <div class="m-field">
        <label>Message Preview</label>
        <textarea rows="4" id="mPreview">Hi {{First Name}},

Join our upcoming live session at Edurup Learning!</textarea>
      </div>
      <div class="modal-foot">
        <button class="btn-outline-sm" style="padding:8px 14px;" onclick="closeModal('campaignModal')">Cancel</button>
        <button class="btn-primary" onclick="saveCampaignForm()">Save Campaign</button>
      </div>
    </div>
  </div>

  <!-- VIEW REPORT MODAL -->
  <div class="modal-backdrop" id="reportModal">
    <div class="modal-card" style="max-width:460px;">
      <div class="modal-head">
        <h3>Campaign Funnel Report</h3>
        <button class="modal-close" onclick="closeModal('reportModal')">&times;</button>
      </div>
      <div id="reportBody" style="font-size:13px;line-height:1.6;color:var(--text-main);"></div>
      <div class="modal-foot">
        <button class="btn-primary" onclick="closeModal('reportModal')">Close</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allCampaigns = [];
    let filteredCampaigns = [];
    let selectedChannel = 'All';
    let searchTerm = '';
    let currentPage = 1;
    const PAGE_SIZE = 10;
    let selectedCampaignId = null;

    function getChannelBadge(ch) {
      if (ch === 'WhatsApp') return '<i class="fa-brands fa-whatsapp" style="color:#16A34A;font-size:16px;"></i>';
      if (ch === 'Email') return '<i class="fa-regular fa-envelope" style="color:#2563EB;font-size:15px;"></i>';
      if (ch === 'SMS') return '<i class="fa-regular fa-comment-dots" style="color:#2563EB;font-size:15px;"></i>';
      return '<i class="fa-regular fa-bell" style="color:#334155;font-size:15px;"></i>';
    }

    function getAudienceBadge(aud) {
      if (aud === 'Leads') return '<span class="aud-badge aud-leads">Leads</span>';
      if (aud === 'College') return '<span class="aud-badge aud-college">College</span>';
      return '<span class="aud-badge aud-students">Students</span>';
    }

    function selectChannelTab(btn, ch) {
      document.querySelectorAll('.channel-tab').forEach(t => t.classList.remove('active'));
      btn.classList.add('active');
      selectedChannel = ch;
      currentPage = 1;
      applyFilters();
    }

    function onSearchChange(val) {
      searchTerm = (val || '').trim().toLowerCase();
      document.getElementById('topSearchInput').value = val;
      document.getElementById('tableSearchInput').value = val;
      currentPage = 1;
      applyFilters();
    }

    function applyFilters() {
      const course = document.getElementById('filterCourse').value;
      const audience = document.getElementById('filterAudience').value;
      const status = document.getElementById('filterStatus').value;

      filteredCampaigns = allCampaigns.filter(c => {
        if (selectedChannel !== 'All' && c.channel !== selectedChannel) return false;
        if (course !== 'All Courses' && c.course !== course) return false;
        if (audience !== 'All Audiences' && c.audience !== audience) return false;
        if (status !== 'All Status' && c.status !== status) return false;
        if (searchTerm) {
          const hay = `${c.name} ${c.channel} ${c.course} ${c.audience} ${c.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      renderTable();
      if (filteredCampaigns.length > 0 && !filteredCampaigns.some(c => c._id === selectedCampaignId)) {
        selectCampaign(filteredCampaigns[0]._id);
      }
    }

    function renderTable() {
      const tbody = document.getElementById('campaignsTableBody');
      const total = filteredCampaigns.length;
      const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
      if (currentPage > totalPages) currentPage = totalPages;

      const startIdx = (currentPage - 1) * PAGE_SIZE;
      const pageRows = filteredCampaigns.slice(startIdx, startIdx + PAGE_SIZE);

      if (pageRows.length === 0) {
        tbody.innerHTML = '<tr><td colspan="11" style="text-align:center;padding:24px;color:var(--text-muted);">No matching campaigns found.</td></tr>';
      } else {
        tbody.innerHTML = pageRows.map((c, idx) => `
          <tr class="${c._id === selectedCampaignId ? 'selected-row' : ''}" onclick="selectCampaign('${c._id}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td>${startIdx + idx + 1}</td>
            <td><strong>${c.name}</strong></td>
            <td style="text-align:center;">${getChannelBadge(c.channel)}</td>
            <td>${getAudienceBadge(c.audience)}</td>
            <td>${Number(c.sent || 0).toLocaleString()}</td>
            <td>${Number(c.delivered || 0).toLocaleString()}</td>
            <td>${c.openRate} / ${c.clickRate}</td>
            <td><span class="st-pill ${c.status === 'Scheduled' ? 'st-scheduled' : 'st-completed'}">${c.status}</span></td>
            <td>
              <div style="font-weight:600;font-size:11px;">${c.dateStr}</div>
              <div style="font-size:10px;color:var(--text-muted);">${c.timeStr}</div>
            </td>
            <td onclick="event.stopPropagation()">
              <button class="act-btn" title="Inspect" onclick="selectCampaign('${c._id}')"><i class="fa-regular fa-eye"></i></button>
              <button class="act-dots" title="Duplicate" onclick="duplicateById('${c._id}')"><i class="fa-solid fa-ellipsis"></i></button>
            </td>
          </tr>
        `).join('');
      }

      const endIdx = Math.min(total, startIdx + pageRows.length);
      document.getElementById('paginationSummary').textContent =
        total === 0 ? 'Showing 0 campaigns' : `Showing ${startIdx + 1} to ${endIdx} of ${total} campaigns`;

      let pgHtml = `<button class="pg-btn" onclick="goPage(${Math.max(1, currentPage - 1)})"><i class="fa-solid fa-chevron-left"></i></button>`;
      for (let p = 1; p <= totalPages; p++) {
        pgHtml += `<button class="pg-btn ${p === currentPage ? 'active' : ''}" onclick="goPage(${p})">${p}</button>`;
      }
      pgHtml += `<button class="pg-btn" onclick="goPage(${Math.min(totalPages, currentPage + 1)})"><i class="fa-solid fa-chevron-right"></i></button>`;
      document.getElementById('paginationControls').innerHTML = pgHtml;
    }

    function goPage(p) {
      currentPage = p;
      renderTable();
    }

    function toggleSelectAll(master) {
      document.querySelectorAll('.row-chk').forEach(chk => { chk.checked = master.checked; });
    }

    function selectCampaign(id) {
      selectedCampaignId = id;
      const c = allCampaigns.find(x => x._id === id);
      if (!c) return;

      renderTable();

      const stEl = document.getElementById('detStatus');
      stEl.textContent = c.status;
      stEl.className = `st-pill ${c.status === 'Scheduled' ? 'st-scheduled' : 'st-completed'}`;

      document.getElementById('detName').textContent = c.name;
      document.getElementById('detDesc').textContent = c.description || 'Multi-channel student and lead communication campaign.';
      document.getElementById('detChannel').innerHTML = `${getChannelBadge(c.channel)} ${c.channel}`;
      document.getElementById('detAudience').textContent = `${c.audience} (${Number(c.sent || 0).toLocaleString()})`;
      document.getElementById('detCourse').textContent = c.course || 'All Courses';
      document.getElementById('detSentOn').textContent = `${c.dateStr}, ${c.timeStr}`;
      document.getElementById('detCompletedOn').textContent = c.completedOn || `${c.dateStr}, ${c.timeStr}`;

      const sent = Number(c.sent || 0);
      const delivered = Number(c.delivered || 0);
      const delivPct = sent > 0 ? ((delivered / sent) * 100).toFixed(1) + '%' : '0.0%';

      document.getElementById('detSentVal').textContent = sent.toLocaleString();
      document.getElementById('detDelivVal').textContent = delivered.toLocaleString();
      document.getElementById('detDelivPct').textContent = `(${delivPct})`;
      document.getElementById('detOpenVal').textContent = Number(c.opened || 0).toLocaleString();
      document.getElementById('detOpenPct').textContent = `(${c.openRate || '0.0%'})`;
      document.getElementById('detClickVal').textContent = Number(c.clicked || 0).toLocaleString();
      document.getElementById('detClickPct').textContent = `(${c.clickRate || '0.0%'})`;

      document.getElementById('detMessagePreview').textContent = c.messagePreview || '';
      document.getElementById('detPreviewTime').textContent = c.timeStr || '10:00 AM';
    }

    function updateKPIsAndCounts(data) {
      if (data.kpis) {
        document.getElementById('kpiTotal').textContent = data.kpis.totalCampaigns;
        document.getElementById('kpiCompleted').textContent = data.kpis.completedCampaigns;
        document.getElementById('kpiCompletedPct').textContent = `(${data.kpis.completedPct})`;
        document.getElementById('kpiScheduled').textContent = data.kpis.scheduledCampaigns;
        document.getElementById('kpiScheduledPct').textContent = `(${data.kpis.scheduledPct})`;
      }
      if (data.channelCounts) {
        document.getElementById('cntAll').textContent = data.channelCounts.all;
        document.getElementById('cntWhatsApp').textContent = data.channelCounts.WhatsApp;
        document.getElementById('cntEmail').textContent = data.channelCounts.Email;
        document.getElementById('cntSMS').textContent = data.channelCounts.SMS;
        document.getElementById('cntInApp').textContent = data.channelCounts['In-App'];
      }
    }

    function loadCampaigns(keepId) {
      fetch('/api/admin/communications/campaigns')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allCampaigns = res.campaigns || [];
            updateKPIsAndCounts(res);
            if (!selectedCampaignId && allCampaigns.length > 0) selectedCampaignId = allCampaigns[0]._id;
            if (keepId) selectedCampaignId = keepId;
            applyFilters();
            if (selectedCampaignId) selectCampaign(selectedCampaignId);
          }
        });
    }

    function openCreateCampaignModal() {
      document.getElementById('modalTitle').textContent = 'Create Campaign';
      document.getElementById('editCampId').value = '';
      document.getElementById('mName').value = '';
      document.getElementById('mDesc').value = '';
      document.getElementById('mChannel').value = 'WhatsApp';
      document.getElementById('mAudience').value = 'Leads';
      document.getElementById('mCourse').value = 'Data Science';
      document.getElementById('mStatus').value = 'Completed';
      document.getElementById('mSent').value = 3500;
      document.getElementById('mPreview').value = 'Hi {{First Name}},\\n\\nJoin our Free Demo Session this weekend at 6:00 PM!';
      document.getElementById('campaignModal').classList.add('open');
    }

    function openEditCampaignModal() {
      const c = allCampaigns.find(x => x._id === selectedCampaignId);
      if (!c) return;
      document.getElementById('modalTitle').textContent = 'Edit Campaign';
      document.getElementById('editCampId').value = c._id;
      document.getElementById('mName').value = c.name;
      document.getElementById('mDesc').value = c.description || '';
      document.getElementById('mChannel').value = c.channel;
      document.getElementById('mAudience').value = c.audience;
      document.getElementById('mCourse').value = c.course || 'All Courses';
      document.getElementById('mStatus').value = c.status;
      document.getElementById('mSent').value = c.sent;
      document.getElementById('mPreview').value = c.messagePreview || '';
      document.getElementById('campaignModal').classList.add('open');
    }

    function closeModal(id) {
      document.getElementById(id).classList.remove('open');
    }

    function saveCampaignForm() {
      const editId = document.getElementById('editCampId').value;
      const payload = {
        name: document.getElementById('mName').value.trim(),
        description: document.getElementById('mDesc').value.trim(),
        channel: document.getElementById('mChannel').value,
        audience: document.getElementById('mAudience').value,
        course: document.getElementById('mCourse').value,
        status: document.getElementById('mStatus').value,
        sent: Number(document.getElementById('mSent').value) || 2500,
        messagePreview: document.getElementById('mPreview').value
      };
      if (!payload.name) {
        showToast('Please enter a campaign name');
        return;
      }

      const url = editId ? `/api/admin/communications/campaigns/${editId}` : '/api/admin/communications/campaigns/create';
      const method = editId ? 'PUT' : 'POST';

      fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('campaignModal');
          showToast(res.message);
          loadCampaigns(res.campaign ? res.campaign._id : null);
        }
      });
    }

    function duplicateById(id) {
      fetch(`/api/admin/communications/campaigns/${id}/duplicate`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            showToast(res.message);
            loadCampaigns(res.campaign ? res.campaign._id : null);
          }
        });
    }

    function duplicateSelectedCampaign() {
      if (selectedCampaignId) duplicateById(selectedCampaignId);
    }

    function deleteSelectedCampaign() {
      if (!selectedCampaignId) return;
      const c = allCampaigns.find(x => x._id === selectedCampaignId);
      fetch(`/api/admin/communications/campaigns/${selectedCampaignId}`, { method: 'DELETE' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            selectedCampaignId = null;
            showToast(res.message || `Deleted "${c ? c.name : 'Campaign'}"`);
            loadCampaigns();
          }
        });
    }

    function openReportModal() {
      const c = allCampaigns.find(x => x._id === selectedCampaignId);
      if (!c) return;
      const delivPct = c.sent ? ((c.delivered / c.sent) * 100).toFixed(1) : '0.0';
      document.getElementById('reportBody').innerHTML = `
        <p style="font-weight:700;font-size:14px;margin-bottom:8px;">${c.name}</p>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;background:#F8FAFC;padding:12px;border-radius:10px;border:1px solid var(--border-light);">
          <div><strong>Channel:</strong> ${c.channel}</div>
          <div><strong>Audience:</strong> ${c.audience}</div>
          <div><strong>Sent:</strong> ${Number(c.sent).toLocaleString()}</div>
          <div><strong>Delivered:</strong> ${Number(c.delivered).toLocaleString()} (${delivPct}%)</div>
          <div><strong>Opened:</strong> ${Number(c.opened).toLocaleString()} (${c.openRate})</div>
          <div><strong>Clicked:</strong> ${Number(c.clicked).toLocaleString()} (${c.clickRate})</div>
        </div>
      `;
      document.getElementById('reportModal').classList.add('open');
    }

    window.addEventListener('DOMContentLoaded', () => {
      loadCampaigns();
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-campaigns.html',
    'admin-communication-campaigns.html',
    'admin-communications-campaigns.html',
    'campaigns.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-campaigns.html and aliases successfully!")
