import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Broadcast | Communications | Edurup Learning</title>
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
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 4px; }

    /* ---------------- 5 KPI CARDS ROW ---------------- */
    .kpi-grid-5 {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
    }

    @media (max-width: 1280px) { .kpi-grid-5 { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 720px) { .kpi-grid-5 { grid-template-columns: repeat(2, 1fr); } }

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

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }

    .kpi-body { min-width: 0; }
    .kpi-val { font-size: 18px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 11.5px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }
    .kpi-pill {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 7px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }
    .kp-green { background: #DCFCE7; color: #15803D; }
    .kp-blue { background: #DBEAFE; color: #1D4ED8; }
    .kp-purple { background: #F3E8FF; color: #7C3AED; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.05fr 1.3fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) {
      .workspace-grid { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .card-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 14px;
    }

    .card-head-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .card-head-title i { color: var(--primary); }

    /* ---------------- LEFT: CREATE BROADCAST COMPOSER ---------------- */
    .composer-form {
      display: flex;
      flex-direction: column;
      gap: 13px;
    }

    .form-lbl-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 6px;
    }

    .form-lbl {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-main);
    }

    .form-lbl span.req { color: #EF4444; }

    .channel-pills-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }

    .ch-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 8px 6px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
    }

    .ch-btn.active {
      border-color: #2563EB;
      background: #EFF6FF;
      color: #1D4ED8;
      box-shadow: 0 0 0 1px #2563EB;
    }

    .audience-badge-pill {
      background: #EFF6FF;
      color: #1D4ED8;
      border: 1px solid #BFDBFE;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 11px;
      font-weight: 700;
    }

    .audience-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .aud-select {
      padding: 7px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      background: #FFFFFF;
      min-width: 128px;
      outline: none;
    }

    .aud-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 5px 9px;
      border-radius: 7px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 11px;
      font-weight: 600;
      border: 1px solid #DBEAFE;
    }

    .aud-chip i { cursor: pointer; font-size: 10px; opacity: 0.75; }

    .template-select-row {
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 8px;
    }

    .tpl-select {
      width: 100%;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      background: #FFFFFF;
      outline: none;
    }

    .btn-use-tpl {
      padding: 8px 13px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    /* Rich Editor Box */
    .editor-box {
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow: hidden;
      background: #FFFFFF;
    }

    .editor-toolbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 7px 10px;
      background: #FAFBFD;
      border-bottom: 1px solid var(--border-light);
    }

    .toolbar-icons {
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--text-muted);
      font-size: 12px;
    }

    .toolbar-icons button {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-weight: 700;
      padding: 2px 4px;
    }

    .btn-insert-var {
      background: none;
      border: none;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .editor-textarea {
      width: 100%;
      border: none;
      padding: 10px 12px;
      font-size: 12px;
      line-height: 1.5;
      color: var(--text-main);
      resize: vertical;
      min-height: 138px;
      outline: none;
    }

    .editor-footer {
      text-align: right;
      padding: 4px 10px 6px;
      font-size: 10.5px;
      color: var(--text-muted);
    }

    /* Attachment row */
    .attach-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }

    .attach-left {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn-upload-file {
      padding: 7px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .attach-hint { font-size: 10.5px; color: var(--text-muted); }

    .file-chip {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FAFBFD;
      font-size: 11px;
    }

    .composer-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding-top: 8px;
      border-top: 1px solid var(--border-light);
      flex-wrap: wrap;
    }

    .schedule-check {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
    }

    .footer-btns { display: flex; align-items: center; gap: 9px; }

    .btn-draft {
      padding: 8px 14px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-send {
      padding: 9px 16px;
      border-radius: 9px;
      border: none;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- RIGHT COLUMN ---------------- */
    .right-column {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .link-view-all {
      font-size: 12px;
      font-weight: 700;
      color: var(--primary);
      background: none;
      border: none;
      cursor: pointer;
    }

    .table-wrap { overflow-x: auto; }
    .bc-table { width: 100%; border-collapse: collapse; font-size: 11.5px; text-align: left; }
    .bc-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 10.5px;
      padding: 8px 6px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }
    .bc-table td {
      padding: 9px 6px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
    }

    .st-completed {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 10.5px;
      font-weight: 700;
    }

    .st-draft {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      background: #F1F5F9;
      color: #475569;
      font-size: 10.5px;
      font-weight: 700;
    }

    /* Middle Split Row */
    .mid-split-2 {
      display: grid;
      grid-template-columns: 1.15fr 1fr;
      gap: 14px;
    }

    @media (max-width: 768px) { .mid-split-2 { grid-template-columns: 1fr; } }

    .donut-layout { display: flex; align-items: center; gap: 14px; }
    .donut-container { position: relative; width: 112px; height: 112px; flex-shrink: 0; }
    .donut-center-label {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      pointer-events: none;
      text-align: center;
    }
    .donut-center-val { font-size: 15px; font-weight: 800; color: var(--text-main); line-height: 1.1; }
    .donut-center-sub { font-size: 9.5px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    .donut-legend { flex: 1; display: flex; flex-direction: column; gap: 7px; }
    .legend-row { display: flex; align-items: center; justify-content: space-between; font-size: 11px; }
    .legend-lbl { display: flex; align-items: center; gap: 6px; font-weight: 600; }
    .legend-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
    .legend-val { font-weight: 700; color: var(--text-main); }
    .legend-val span { color: var(--text-muted); font-weight: 500; font-size: 10px; }

    /* Quick Templates List */
    .qt-list { display: flex; flex-direction: column; gap: 8px; }
    .qt-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 10px;
      border: 1px solid var(--border-light);
      border-radius: 9px;
      background: #FAFBFD;
      cursor: pointer;
      font-size: 12px;
      font-weight: 600;
      transition: all 0.15s;
    }
    .qt-item:hover { background: #EFF6FF; border-color: #BFDBFE; }
    .qt-left { display: flex; align-items: center; gap: 8px; }

    /* Broadcast Tips */
    .tips-list { display: flex; flex-direction: column; gap: 7px; }
    .tip-row {
      display: flex;
      align-items: flex-start;
      gap: 8px;
      font-size: 11.5px;
      color: var(--text-main);
      font-weight: 500;
    }
    .tip-row i { color: #16A34A; margin-top: 2px; }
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
          <input type="text" id="topSearchInput" placeholder="Search students, broadcasts, templates..." onkeyup="filterHistory(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('95.1% average broadcast delivery rate')" title="Notifications">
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
        <a href="admin-broadcast.html">Communications</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Broadcast</span>
      </div>

      <!-- TITLE -->
      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-bullhorn"></i>
        </div>
        <div class="page-title-text">
          <h1>Broadcast</h1>
          <p>Send one-time messages to a large audience instantly via WhatsApp, Email, SMS or In-App.</p>
        </div>
      </div>

      <!-- 5 KPI CARDS -->
      <div class="kpi-grid-5">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-paper-plane"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,24,500</div>
            <div class="kpi-lbl">Total Broadcasts</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,18,420</div>
            <div class="kpi-lbl">Delivered</div>
            <span class="kpi-pill kp-green">95.1%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-envelope-open"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">56,780</div>
            <div class="kpi-lbl">Opened</div>
            <span class="kpi-pill kp-blue">47.9%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-arrow-pointer"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">12,340</div>
            <div class="kpi-lbl">Clicked</div>
            <span class="kpi-pill kp-purple">10.4%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-users"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">1,58,200</div>
            <div class="kpi-lbl">Total Recipients</div>
          </div>
        </div>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT CARD: CREATE BROADCAST COMPOSER -->
        <div class="panel-card">
          <div class="card-head">
            <div class="card-head-title">
              <i class="fa-regular fa-paper-plane"></i> Create Broadcast
            </div>
          </div>

          <div class="composer-form">
            <!-- Channel -->
            <div>
              <div class="form-lbl-row"><span class="form-lbl">Select Channel <span class="req">*</span></span></div>
              <div class="channel-pills-4">
                <button type="button" class="ch-btn active" onclick="selectChannel(this, 'WhatsApp')">
                  <i class="fa-brands fa-whatsapp" style="color:#16A34A;"></i> WhatsApp
                </button>
                <button type="button" class="ch-btn" onclick="selectChannel(this, 'Email')">
                  <i class="fa-regular fa-envelope" style="color:#2563EB;"></i> Email
                </button>
                <button type="button" class="ch-btn" onclick="selectChannel(this, 'SMS')">
                  <i class="fa-regular fa-comment-dots" style="color:#475569;"></i> SMS
                </button>
                <button type="button" class="ch-btn" onclick="selectChannel(this, 'In-App')">
                  <i class="fa-regular fa-bell" style="color:#475569;"></i> In-App
                </button>
              </div>
            </div>

            <!-- Audience -->
            <div>
              <div class="form-lbl-row">
                <span class="form-lbl">Select Audience <span class="req">*</span></span>
                <span class="audience-badge-pill">Total Recipients: 1,240</span>
              </div>
              <div class="audience-row">
                <select class="aud-select" id="audienceRole">
                  <option value="Students" selected>👥 Students</option>
                  <option value="Leads">Leads</option>
                  <option value="Placed Alumni">Alumni</option>
                </select>
                <span class="aud-chip">Data Analytics (420) <i class="fa-solid fa-xmark" onclick="this.parentElement.remove()"></i></span>
                <span class="aud-chip">Data Science (380) <i class="fa-solid fa-xmark" onclick="this.parentElement.remove()"></i></span>
                <span style="font-size:11.5px;font-weight:700;color:var(--primary);cursor:pointer;" onclick="showToast('Full Stack & Digital Marketing (+440) included')">+2 more <i class="fa-solid fa-chevron-down" style="font-size:10px;"></i></span>
              </div>
            </div>

            <!-- Message Template -->
            <div>
              <div class="form-lbl-row"><span class="form-lbl">Message Template (Optional)</span></div>
              <div class="template-select-row">
                <select class="tpl-select" id="templateSelector">
                  <option value="demo">📄 Demo Class Invitation</option>
                  <option value="payment">💳 Payment Reminder</option>
                  <option value="batch">📢 New Batch Announcement</option>
                  <option value="completion">🏆 Course Completion</option>
                </select>
                <button type="button" class="btn-use-tpl" onclick="applySelectedTemplate()">
                  <i class="fa-regular fa-floppy-disk"></i> Use Template
                </button>
              </div>
            </div>

            <!-- Message Body -->
            <div>
              <div class="form-lbl-row"><span class="form-lbl">Message <span class="req">*</span></span></div>
              <div class="editor-box">
                <div class="editor-toolbar">
                  <div class="toolbar-icons">
                    <button type="button" onclick="insertTag('**bold**')">B</button>
                    <button type="button" style="font-style:italic;" onclick="insertTag('_italic_')">I</button>
                    <button type="button" style="text-decoration:underline;">U</button>
                    <button type="button" onclick="insertTag('https://edurup.com')"><i class="fa-solid fa-link"></i></button>
                    <button type="button"><i class="fa-solid fa-list-ul"></i></button>
                    <button type="button"><i class="fa-regular fa-face-smile"></i></button>
                    <button type="button" onclick="insertTag('{{First Name}}')">{}</button>
                  </div>
                  <button type="button" class="btn-insert-var" onclick="insertTag('{{First Name}}')">Insert Variable <i class="fa-solid fa-chevron-down"></i></button>
                </div>
                <textarea class="editor-textarea" id="messageBody" onkeyup="updateCharCount()">Hi {{First Name}},

Join our Free Data Science Demo Class 🎯
📅 Date: Dec 1, 2026 | 🕒 Time: 6:00 PM
💻 Mode: Online (Google Meet)

Learn the roadmap, tools, projects and career opportunities.
👉 Register now: https://edurup.com/demo</textarea>
                <div class="editor-footer" id="charCountLabel">238 / 1000</div>
              </div>
            </div>

            <!-- Attachments -->
            <div>
              <div class="form-lbl-row"><span class="form-lbl">Attachments (Optional)</span></div>
              <div class="attach-row">
                <div class="attach-left">
                  <button type="button" class="btn-upload-file" onclick="showToast('Attachment ready: Data Science Demo.pdf')">
                    <i class="fa-solid fa-paperclip"></i> Upload File
                  </button>
                  <span class="attach-hint">PDF, Image, Video (Max 10 MB)</span>
                </div>

                <div class="file-chip" id="attachedFileChip">
                  <i class="fa-solid fa-file-pdf" style="color:#EF4444;font-size:15px;"></i>
                  <div>
                    <div style="font-weight:700;">Data Science Demo.pdf</div>
                    <div style="font-size:9.5px;color:var(--text-muted);">1.2 MB</div>
                  </div>
                  <i class="fa-solid fa-xmark" style="cursor:pointer;color:var(--text-muted);" onclick="document.getElementById('attachedFileChip').style.display='none'"></i>
                </div>
              </div>
            </div>

            <!-- Footer Actions -->
            <div class="composer-footer">
              <label class="schedule-check">
                <input type="checkbox" id="chkScheduleLater"> Schedule for Later
              </label>

              <div class="footer-btns">
                <button type="button" class="btn-draft" onclick="submitBroadcast('Draft')">
                  <i class="fa-regular fa-floppy-disk"></i> Save as Draft
                </button>
                <button type="button" class="btn-send" onclick="submitBroadcast('Completed')">
                  <i class="fa-regular fa-paper-plane"></i> Send Broadcast
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- RIGHT COLUMN -->
        <div class="right-column">

          <!-- Card 1: Broadcast History -->
          <div class="panel-card">
            <div class="card-head">
              <div class="card-head-title">
                <i class="fa-regular fa-clock"></i> Broadcast History
              </div>
              <button class="link-view-all" onclick="showToast('Showing recent broadcast campaigns')">View All <i class="fa-solid fa-arrow-right"></i></button>
            </div>

            <div class="table-wrap">
              <table class="bc-table">
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Broadcast Name</th>
                    <th>Channel</th>
                    <th>Recipients</th>
                    <th>Delivered</th>
                    <th>Open / Click</th>
                    <th>Status</th>
                    <th>Date & Time</th>
                  </tr>
                </thead>
                <tbody id="broadcastHistoryBody">
                  <!-- Populated via JS / API -->
                </tbody>
              </table>
            </div>
          </div>

          <!-- Row 2: Broadcast Performance + Quick Templates -->
          <div class="mid-split-2">

            <!-- Broadcast Performance -->
            <div class="panel-card">
              <div class="card-head" style="margin-bottom:10px;">
                <div class="card-head-title">
                  <i class="fa-solid fa-chart-column"></i> Broadcast Performance
                </div>
              </div>

              <div class="donut-layout">
                <div class="donut-container">
                  <canvas id="broadcastPerfDonut"></canvas>
                  <div class="donut-center-label">
                    <div class="donut-center-val">1,240</div>
                    <div class="donut-center-sub">Recipients</div>
                  </div>
                </div>
                <div class="donut-legend" id="perfLegendList"></div>
              </div>
            </div>

            <!-- Quick Templates -->
            <div class="panel-card">
              <div class="card-head" style="margin-bottom:10px;">
                <div class="card-head-title">
                  <i class="fa-solid fa-layer-group"></i> Quick Templates
                </div>
              </div>

              <div class="qt-list">
                <div class="qt-item" onclick="loadQuickTemplate('demo')">
                  <span class="qt-left"><i class="fa-regular fa-circle-play" style="color:#2563EB;"></i> Demo Class Invitation</span>
                  <i class="fa-solid fa-ellipsis" style="color:var(--text-muted);"></i>
                </div>
                <div class="qt-item" onclick="loadQuickTemplate('payment')">
                  <span class="qt-left"><i class="fa-regular fa-credit-card" style="color:#2563EB;"></i> Payment Reminder</span>
                  <i class="fa-solid fa-ellipsis" style="color:var(--text-muted);"></i>
                </div>
                <div class="qt-item" onclick="loadQuickTemplate('batch')">
                  <span class="qt-left"><i class="fa-solid fa-bullhorn" style="color:#2563EB;"></i> New Batch Announcement</span>
                  <i class="fa-solid fa-ellipsis" style="color:var(--text-muted);"></i>
                </div>
                <div class="qt-item" onclick="loadQuickTemplate('completion')">
                  <span class="qt-left"><i class="fa-solid fa-trophy" style="color:#F59E0B;"></i> Course Completion</span>
                  <i class="fa-solid fa-ellipsis" style="color:var(--text-muted);"></i>
                </div>
              </div>
            </div>

          </div>

          <!-- Card 3: Broadcast Tips -->
          <div class="panel-card">
            <div class="card-head" style="margin-bottom:8px;">
              <div class="card-head-title">
                <i class="fa-regular fa-lightbulb"></i> Broadcast Tips
              </div>
            </div>
            <div class="tips-list">
              <div class="tip-row"><i class="fa-solid fa-circle-check"></i><span>Use a clear and short message with a strong call-to-action.</span></div>
              <div class="tip-row"><i class="fa-solid fa-circle-check"></i><span>Personalize with student name using variables (e.g., {{First Name}}).</span></div>
              <div class="tip-row"><i class="fa-solid fa-circle-check"></i><span>Schedule broadcasts at the right time for higher response.</span></div>
              <div class="tip-row"><i class="fa-solid fa-circle-check"></i><span>Segment your audience by course, batch or payment status for better results.</span></div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allBroadcasts = [];
    let selectedChannel = 'WhatsApp';
    let perfDonut = null;

    const QUICK_TEXTS = {
      demo: `Hi {{First Name}},\\n\\nJoin our Free Data Science Demo Class 🎯\\n📅 Date: Dec 1, 2026 | 🕒 Time: 6:00 PM\\n💻 Mode: Online (Google Meet)\\n\\nLearn the roadmap, tools, projects and career opportunities.\\n👉 Register now: https://edurup.com/demo`,
      payment: `Hi {{First Name}},\\n\\nYour next course installment of ₹20,000 is due soon. Pay seamlessly via UPI or Card on your Student Portal.\\n\\n– Finance Team, Edurup Learning`,
      batch: `Hi {{First Name}},\\n\\nNew Cohort Starts Dec 1! Live mentor-led sessions begin at 6:00 PM IST. Reserve your seat today.\\n\\n– Team Edurup Learning`,
      completion: `Congratulations {{First Name}}! 🎓\\n\\nYou have completed your course! Download your verified certificate inside your Student Dashboard.\\n\\n– Team Edurup Learning`
    };

    function selectChannel(btn, ch) {
      document.querySelectorAll('.ch-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      selectedChannel = ch;
    }

    function updateCharCount() {
      const len = document.getElementById('messageBody').value.length;
      document.getElementById('charCountLabel').textContent = `${len} / 1000`;
    }

    function insertTag(txt) {
      const ta = document.getElementById('messageBody');
      ta.value += (ta.value.endsWith(' ') || ta.value.endsWith('\\n') ? '' : ' ') + txt;
      updateCharCount();
    }

    function loadQuickTemplate(key) {
      document.getElementById('templateSelector').value = key;
      document.getElementById('messageBody').value = QUICK_TEXTS[key] || QUICK_TEXTS.demo;
      updateCharCount();
      showToast('Template loaded into Broadcast composer');
    }

    function applySelectedTemplate() {
      const key = document.getElementById('templateSelector').value;
      loadQuickTemplate(key);
    }

    function getChannelIcon(ch) {
      if (ch === 'WhatsApp') return '<i class="fa-brands fa-whatsapp" style="color:#16A34A;font-size:15px;"></i>';
      if (ch === 'Email') return '<i class="fa-regular fa-envelope" style="color:#2563EB;font-size:14px;"></i>';
      if (ch === 'SMS') return '<i class="fa-regular fa-comment-dots" style="color:#2563EB;font-size:14px;"></i>';
      return '<i class="fa-regular fa-bell" style="color:#475569;font-size:14px;"></i>';
    }

    function renderHistory(rows) {
      const tbody = document.getElementById('broadcastHistoryBody');
      if (!tbody) return;
      tbody.innerHTML = rows.slice(0, 5).map(b => `
        <tr>
          <td>${b.order}</td>
          <td><strong>${b.name}</strong></td>
          <td>${getChannelIcon(b.channel)}</td>
          <td>${Number(b.recipients || 0).toLocaleString()}</td>
          <td>${Number(b.delivered || 0).toLocaleString()}</td>
          <td>${b.openRate} / ${b.clickRate}</td>
          <td><span class="${b.status === 'Draft' ? 'st-draft' : 'st-completed'}">${b.status}</span></td>
          <td>
            <div style="font-weight:600;font-size:11px;">${b.dateStr}</div>
            <div style="font-size:10px;color:var(--text-muted);">${b.timeStr}</div>
          </td>
        </tr>
      `).join('');
    }

    function filterHistory(q) {
      const term = (q || '').trim().toLowerCase();
      if (!term) return renderHistory(allBroadcasts);
      renderHistory(allBroadcasts.filter(b => `${b.name} ${b.channel} ${b.status}`.toLowerCase().includes(term)));
    }

    function renderPerformanceDonut(perf) {
      const ctx = document.getElementById('broadcastPerfDonut').getContext('2d');
      if (perfDonut) perfDonut.destroy();
      perfDonut = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: perf.items.map(i => i.label),
          datasets: [{
            data: [95.1, 47.9, 10.4, 4.9],
            backgroundColor: perf.items.map(i => i.color),
            borderWidth: 0
          }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '68%', plugins: { legend: { display: false } } }
      });

      document.getElementById('perfLegendList').innerHTML = perf.items.map(i => `
        <div class="legend-row">
          <div class="legend-lbl"><span class="legend-dot" style="background:${i.color};"></span>${i.label}</div>
          <div class="legend-val">${i.count} <span>${i.pct}</span></div>
        </div>
      `).join('');
    }

    function submitBroadcast(status) {
      const tplKey = document.getElementById('templateSelector').options[document.getElementById('templateSelector').selectedIndex].text.replace(/^[^a-zA-Z]+/, '');
      const messageBody = document.getElementById('messageBody').value.trim();
      if (!messageBody) {
        showToast('Please enter a broadcast message');
        return;
      }

      const scheduleChecked = document.getElementById('chkScheduleLater').checked;
      const finalStatus = status === 'Draft' ? 'Draft' : (scheduleChecked ? 'Scheduled' : 'Completed');

      fetch('/api/admin/communications/broadcasts/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: `${tplKey} – ${selectedChannel}`,
          channel: selectedChannel,
          audience: document.getElementById('audienceRole').value,
          recipients: 1240,
          messageBody,
          attachmentName: 'Data Science Demo.pdf',
          status: finalStatus
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.broadcasts) {
          allBroadcasts = res.broadcasts;
          renderHistory(allBroadcasts);
          showToast(res.message);
        }
      });
    }

    window.addEventListener('DOMContentLoaded', () => {
      updateCharCount();
      fetch('/api/admin/communications/broadcasts')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allBroadcasts = res.broadcasts || [];
            renderHistory(allBroadcasts);
            if (res.latestPerformance) renderPerformanceDonut(res.latestPerformance);
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-broadcast.html',
    'admin-communication-broadcast.html',
    'admin-communications-broadcast.html',
    'broadcast.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-broadcast.html and aliases successfully!")
