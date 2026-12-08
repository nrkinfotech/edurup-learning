import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Integrations | Settings & Access | Edurup Learning</title>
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

    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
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
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .btn-primary:hover { background: var(--primary-hover); }

    /* ---------------- WORKSPACE LAYOUT ---------------- */
    .int-layout {
      display: grid;
      grid-template-columns: 220px 1fr;
      gap: 18px;
      align-items: start;
    }

    @media (max-width: 1080px) {
      .int-layout { grid-template-columns: 1fr; }
    }

    .cat-nav-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 8px;
      display: flex;
      flex-direction: column;
      gap: 4px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      position: sticky;
      top: 86px;
    }

    @media (max-width: 1080px) {
      .cat-nav-card { position: static; flex-direction: row; flex-wrap: wrap; }
    }

    .cat-nav-btn {
      display: flex;
      align-items: center;
      gap: 10px;
      width: 100%;
      padding: 10px 12px;
      border: none;
      border-radius: 9px;
      background: transparent;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 600;
      text-align: left;
      cursor: pointer;
      transition: all 0.15s;
    }

    .cat-nav-btn i { width: 16px; text-align: center; color: var(--text-muted); font-size: 13px; }
    .cat-nav-btn:hover { background: #F8FAFC; }
    .cat-nav-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .cat-nav-btn.active i { color: #FFFFFF; }

    /* Right Content */
    .int-main {
      display: flex;
      flex-direction: column;
      gap: 16px;
      min-width: 0;
    }

    /* 4 KPI CARDS */
    .kpi-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }

    @media (max-width: 1220px) { .kpi-grid-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 580px) { .kpi-grid-4 { grid-template-columns: 1fr; } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 16px;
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

    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-red { background: #FEE2E2; color: #DC2626; }

    .kpi-val { font-size: 19px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-lbl { font-size: 11.5px; font-weight: 600; color: var(--text-muted); margin-top: 2px; }

    /* Section Header */
    .sec-head-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .sec-head-row h2 {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .btn-sm-white {
      padding: 6px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .btn-sm-white:hover { background: #F8FAFC; }

    /* Connected Grid (3 cols) */
    .cards-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
    }

    @media (max-width: 1280px) { .cards-grid-3 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 720px) { .cards-grid-3 { grid-template-columns: 1fr; } }

    .int-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 13px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: box-shadow 0.15s;
    }

    .int-card:hover { box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06); }

    .int-card-top {
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }

    .app-logo {
      width: 42px;
      height: 42px;
      border-radius: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 19px;
      flex-shrink: 0;
    }

    .int-title-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 4px;
    }

    .int-title-row h3 {
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
    }

    .st-pill {
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 10px;
      font-weight: 700;
      white-space: nowrap;
    }
    .st-connected { background: #DCFCE7; color: #15803D; }
    .st-progress { background: #EDE9FE; color: #6D28D9; }
    .st-none { background: #F1F5F9; color: #475569; }

    .int-desc {
      font-size: 11.5px;
      color: var(--text-muted);
      line-height: 1.45;
    }

    .int-card-foot {
      display: flex;
      align-items: center;
      gap: 8px;
      padding-top: 8px;
      border-top: 1px solid var(--border-light);
    }

    .btn-card {
      flex: 1;
      padding: 7px 10px;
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
      white-space: nowrap;
    }

    .btn-card:hover { background: #EFF6FF; border-color: #BFDBFE; }

    .btn-dots {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      padding: 4px 6px;
      font-size: 14px;
    }

    /* Available Integrations (4 cols) */
    .cards-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }

    @media (max-width: 1280px) { .cards-grid-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 640px) { .cards-grid-4 { grid-template-columns: 1fr; } }

    .avail-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .avail-top {
      display: flex;
      align-items: flex-start;
      gap: 11px;
    }

    .btn-connect-full {
      width: 100%;
      padding: 7px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .btn-connect-full:hover { background: #EFF6FF; border-color: #93C5FD; }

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
      gap: 13px;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 10px;
    }
    .modal-head h3 { font-size: 16px; font-weight: 800; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }

    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
    }

    .modal-foot { display: flex; justify-content: flex-end; gap: 8px; padding-top: 6px; }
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
          <input type="text" id="topSearchInput" placeholder="Search settings, integrations, tools..." onkeyup="filterIntegrations(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('8 tools connected and syncing automatically')" title="Notifications">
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
        <a href="admin-integrations.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Integrations</span>
      </div>

      <!-- HEADER BAR -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-link"></i>
          </div>
          <div class="page-title-text">
            <h1>Integrations</h1>
            <p>Connect Edurup Learning with your favorite tools and automate your operations.</p>
          </div>
        </div>

        <div class="title-actions">
          <button class="btn-outline" onclick="showToast('Opening Integration API & Webhook Documentation')">
            <i class="fa-solid fa-book-open"></i> View Documentation
          </button>
          <button class="btn-primary" onclick="openAddModal()">
            <i class="fa-solid fa-plus"></i> Add Integration
          </button>
        </div>
      </div>

      <!-- WORKSPACE -->
      <div class="int-layout">

        <!-- LEFT CATEGORY NAV -->
        <div class="cat-nav-card">
          <button class="cat-nav-btn active" onclick="selectCategory(this, 'All')"><i class="fa-solid fa-border-all"></i> All Integrations</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Communication')"><i class="fa-regular fa-comment-dots"></i> Communication</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Payments')"><i class="fa-regular fa-credit-card"></i> Payments</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Marketing & Ads')"><i class="fa-solid fa-bullhorn"></i> Marketing & Ads</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'CRM & Leads')"><i class="fa-solid fa-users"></i> CRM & Leads</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Analytics & Reports')"><i class="fa-solid fa-chart-column"></i> Analytics & Reports</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Productivity')"><i class="fa-solid fa-layer-group"></i> Productivity</button>
          <button class="cat-nav-btn" onclick="selectCategory(this, 'Developer')"><i class="fa-solid fa-code"></i> Developer</button>
        </div>

        <!-- RIGHT MAIN CONTENT -->
        <div class="int-main">

          <!-- 4 KPI CARDS -->
          <div class="kpi-grid-4">
            <div class="kpi-card">
              <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-link"></i></div>
              <div>
                <div class="kpi-val" id="kpiTotal">12</div>
                <div class="kpi-lbl">Total Integrations</div>
              </div>
            </div>

            <div class="kpi-card">
              <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
              <div>
                <div class="kpi-val" id="kpiConnected">8</div>
                <div class="kpi-lbl">Connected</div>
              </div>
            </div>

            <div class="kpi-card">
              <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-rotate"></i></div>
              <div>
                <div class="kpi-val" id="kpiInProgress">1</div>
                <div class="kpi-lbl">In Progress</div>
              </div>
            </div>

            <div class="kpi-card">
              <div class="kpi-icon-box kpi-red"><i class="fa-regular fa-circle-xmark"></i></div>
              <div>
                <div class="kpi-val" id="kpiNotConnected">3</div>
                <div class="kpi-lbl">Not Connected</div>
              </div>
            </div>
          </div>

          <!-- CONNECTED INTEGRATIONS -->
          <div>
            <div class="sec-head-row" style="margin-bottom:10px;">
              <h2 id="connectedTitle">Connected Integrations (8)</h2>
              <button class="btn-sm-white" onclick="openLogsModal()">
                <i class="fa-regular fa-file-lines" style="color:var(--primary);"></i> View Logs
              </button>
            </div>

            <div class="cards-grid-3" id="connectedGrid">
              <!-- Populated via JS / MongoDB -->
            </div>
          </div>

          <!-- AVAILABLE INTEGRATIONS -->
          <div>
            <div class="sec-head-row" style="margin-bottom:10px;">
              <h2>Available Integrations</h2>
              <button class="btn-sm-white" onclick="selectCategory(document.querySelector('.cat-nav-btn'), 'All')">View All</button>
            </div>

            <div class="cards-grid-4" id="availableGrid">
              <!-- Populated via JS / MongoDB -->
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- CONFIGURE MODAL -->
  <div class="modal-backdrop" id="configModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="cfgTitle">Configure Integration</h3>
        <button class="modal-close" onclick="closeModal('configModal')">&times;</button>
      </div>
      <input type="hidden" id="cfgId">
      <div class="m-field">
        <label>Connection Status</label>
        <select id="cfgStatus">
          <option value="Connected">Connected</option>
          <option value="In Progress">In Progress</option>
          <option value="Not Connected">Not Connected</option>
        </select>
      </div>
      <div class="m-field">
        <label>API Key / Client Secret</label>
        <input type="text" id="cfgApiKey" placeholder="Enter live API key or token">
      </div>
      <div class="m-field">
        <label>Webhook Callback URL</label>
        <input type="text" id="cfgWebhook" placeholder="https://edurup.com/api/hooks/...">
      </div>
      <div class="modal-foot">
        <button class="btn-outline" style="padding:8px 14px;" onclick="closeModal('configModal')">Cancel</button>
        <button class="btn-primary" onclick="saveConfig()">Save Configuration</button>
      </div>
    </div>
  </div>

  <!-- ADD INTEGRATION MODAL -->
  <div class="modal-backdrop" id="addModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Add Integration</h3>
        <button class="modal-close" onclick="closeModal('addModal')">&times;</button>
      </div>
      <div class="m-field">
        <label>Tool / Service Name *</label>
        <input type="text" id="addName" placeholder="e.g., Zoho CRM or Custom Webhook">
      </div>
      <div class="m-field">
        <label>Category</label>
        <select id="addCat">
          <option value="Communication">Communication</option>
          <option value="Payments">Payments</option>
          <option value="Marketing & Ads">Marketing & Ads</option>
          <option value="CRM & Leads">CRM & Leads</option>
          <option value="Analytics & Reports">Analytics & Reports</option>
          <option value="Productivity">Productivity</option>
          <option value="Developer">Developer</option>
        </select>
      </div>
      <div class="m-field">
        <label>Description</label>
        <input type="text" id="addDesc" placeholder="Short description of workflow automation">
      </div>
      <div class="m-field">
        <label>Webhook / API Endpoint</label>
        <input type="text" id="addWebhook" placeholder="https://hooks.edurup.com/v1/...">
      </div>
      <div class="modal-foot">
        <button class="btn-outline" style="padding:8px 14px;" onclick="closeModal('addModal')">Cancel</button>
        <button class="btn-primary" onclick="createCustomIntegration()">Add Integration</button>
      </div>
    </div>
  </div>

  <!-- SYNC LOGS MODAL -->
  <div class="modal-backdrop" id="logsModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Recent Integration Sync Logs</h3>
        <button class="modal-close" onclick="closeModal('logsModal')">&times;</button>
      </div>
      <div id="logsBody" style="font-size:12px;display:flex;flex-direction:column;gap:8px;"></div>
      <div class="modal-foot">
        <button class="btn-primary" onclick="closeModal('logsModal')">Close</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allIntegrations = [];
    let selectedCategory = 'All';
    let searchTerm = '';

    const BRAND_ICONS = {
      whatsapp: { bg: '#DCFCE7', html: '<i class="fa-brands fa-whatsapp" style="color:#16A34A;font-size:22px;"></i>' },
      'google-workspace': { bg: '#FEE2E2', html: '<i class="fa-brands fa-google" style="color:#EA4335;font-size:20px;"></i>' },
      razorpay: { bg: '#DBEAFE', html: '<i class="fa-solid fa-bolt" style="color:#1D4ED8;font-size:19px;"></i>' },
      zoom: { bg: '#EFF6FF', html: '<i class="fa-solid fa-video" style="color:#2563EB;font-size:18px;"></i>' },
      'google-ads': { bg: '#FEF3C7', html: '<i class="fa-solid fa-bullhorn" style="color:#D97706;font-size:18px;"></i>' },
      'meta-ads': { bg: '#DBEAFE', html: '<i class="fa-brands fa-meta" style="color:#2563EB;font-size:19px;"></i>' },
      'google-sheets': { bg: '#DCFCE7', html: '<i class="fa-solid fa-table-cells" style="color:#16A34A;font-size:19px;"></i>' },
      'google-analytics': { bg: '#FFEDD5', html: '<i class="fa-solid fa-chart-simple" style="color:#EA580C;font-size:19px;"></i>' },
      telegram: { bg: '#E0F2FE', html: '<i class="fa-brands fa-telegram" style="color:#0284C7;font-size:22px;"></i>' },
      tally: { bg: '#FEF2F2', html: '<i class="fa-solid fa-calculator" style="color:#DC2626;font-size:18px;"></i>' },
      slack: { bg: '#F3E8FF', html: '<i class="fa-brands fa-slack" style="color:#7C3AED;font-size:20px;"></i>' },
      notion: { bg: '#F1F5F9', html: '<i class="fa-solid fa-book" style="color:#0F172A;font-size:18px;"></i>' },
      mailchimp: { bg: '#FEF9C3', html: '<i class="fa-brands fa-mailchimp" style="color:#CA8A04;font-size:20px;"></i>' }
    };

    function getBrandBadge(item) {
      const b = BRAND_ICONS[item.key] || { bg: '#EFF6FF', html: '<i class="fa-solid fa-plug" style="color:#2563EB;font-size:18px;"></i>' };
      return `<div class="app-logo" style="background:${b.bg};">${b.html}</div>`;
    }

    function selectCategory(btn, cat) {
      document.querySelectorAll('.cat-nav-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      selectedCategory = cat;
      renderGrids();
    }

    function filterIntegrations(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderGrids();
    }

    function renderGrids() {
      const filtered = allIntegrations.filter(i => {
        if (selectedCategory !== 'All' && i.category !== selectedCategory) return false;
        if (searchTerm) {
          const hay = `${i.name} ${i.category} ${i.description} ${i.status}`.toLowerCase();
          if (!hay.includes(searchTerm)) return false;
        }
        return true;
      });

      const activeCards = filtered.filter(i => i.status === 'Connected' || i.status === 'In Progress');
      const availCards = filtered.filter(i => i.status === 'Not Connected');

      const totalConnected = allIntegrations.filter(i => i.status === 'Connected').length;
      const totalProg = allIntegrations.filter(i => i.status === 'In Progress').length;
      const totalNotConn = allIntegrations.filter(i => i.status === 'Not Connected').length;

      document.getElementById('kpiTotal').textContent = allIntegrations.length;
      document.getElementById('kpiConnected').textContent = totalConnected;
      document.getElementById('kpiInProgress').textContent = totalProg;
      document.getElementById('kpiNotConnected').textContent = totalNotConn;
      document.getElementById('connectedTitle').textContent = `Connected Integrations (${totalConnected})`;

      const connGrid = document.getElementById('connectedGrid');
      connGrid.innerHTML = activeCards.length === 0
        ? '<div style="grid-column:1/-1;background:#fff;padding:20px;border-radius:12px;border:1px solid var(--border);color:var(--text-muted);font-size:13px;">No connected integrations match this filter.</div>'
        : activeCards.map(item => {
            const isProg = item.status === 'In Progress';
            const secIcon = isProg ? 'fa-sliders' : (item.secondaryAction === 'View Report' ? 'fa-chart-column' : 'fa-rotate');
            return `
              <div class="int-card">
                <div class="int-card-top">
                  ${getBrandBadge(item)}
                  <div style="flex:1;min-width:0;">
                    <div class="int-title-row">
                      <h3>${item.name}</h3>
                      <span class="st-pill ${isProg ? 'st-progress' : 'st-connected'}">${item.status}</span>
                    </div>
                    <p class="int-desc">${item.description}</p>
                  </div>
                </div>
                <div class="int-card-foot">
                  ${isProg
                    ? `<button class="btn-card" onclick="openConfigModal('${item._id}')"><i class="fa-solid fa-sliders"></i> Continue Setup</button>`
                    : `<button class="btn-card" onclick="openConfigModal('${item._id}')"><i class="fa-solid fa-gear"></i> Configure</button>
                       <button class="btn-card" onclick="syncIntegration('${item._id}', '${item.secondaryAction}')"><i class="fa-solid ${secIcon}"></i> ${item.secondaryAction}</button>`
                  }
                  <button class="btn-dots" onclick="openConfigModal('${item._id}')" title="More Options"><i class="fa-solid fa-ellipsis"></i></button>
                </div>
              </div>
            `;
          }).join('');

      const availGrid = document.getElementById('availableGrid');
      availGrid.innerHTML = availCards.length === 0
        ? '<div style="grid-column:1/-1;color:var(--text-muted);font-size:12.5px;">All tools in this category are already connected!</div>'
        : availCards.map(item => `
            <div class="avail-card">
              <div class="avail-top">
                ${getBrandBadge(item)}
                <div>
                  <h3 style="font-size:13.5px;font-weight:800;color:var(--text-main);margin-bottom:3px;">${item.name}</h3>
                  <p class="int-desc">${item.description}</p>
                </div>
              </div>
              <button class="btn-connect-full" onclick="openConfigModal('${item._id}', true)">Connect</button>
            </div>
          `).join('');
    }

    function loadIntegrations() {
      fetch('/api/admin/settings/integrations')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allIntegrations = res.integrations || [];
            renderGrids();
          }
        });
    }

    function openConfigModal(id, preConnect) {
      const item = allIntegrations.find(x => x._id === id);
      if (!item) return;
      document.getElementById('cfgId').value = item._id;
      document.getElementById('cfgTitle').textContent = `${preConnect ? 'Connect' : 'Configure'} ${item.name}`;
      document.getElementById('cfgStatus').value = preConnect ? 'Connected' : item.status;
      document.getElementById('cfgApiKey').value = item.apiKey || '';
      document.getElementById('cfgWebhook').value = item.webhookUrl || '';
      document.getElementById('configModal').classList.add('open');
    }

    function saveConfig() {
      const id = document.getElementById('cfgId').value;
      fetch(`/api/admin/settings/integrations/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          status: document.getElementById('cfgStatus').value,
          apiKey: document.getElementById('cfgApiKey').value,
          webhookUrl: document.getElementById('cfgWebhook').value
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          allIntegrations = res.integrations || allIntegrations;
          closeModal('configModal');
          renderGrids();
          showToast(res.message);
        }
      });
    }

    function syncIntegration(id, actionName) {
      fetch(`/api/admin/settings/integrations/${id}/sync`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allIntegrations = res.integrations || allIntegrations;
            showToast(actionName === 'View Report' ? `Opened analytics report (${res.integration.name})` : res.message);
          }
        });
    }

    function openAddModal() { document.getElementById('addModal').classList.add('open'); }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function createCustomIntegration() {
      const name = document.getElementById('addName').value.trim();
      if (!name) {
        showToast('Please enter an integration name');
        return;
      }
      fetch('/api/admin/settings/integrations/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          category: document.getElementById('addCat').value,
          description: document.getElementById('addDesc').value.trim(),
          webhookUrl: document.getElementById('addWebhook').value.trim(),
          status: 'Connected'
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          allIntegrations = res.integrations || allIntegrations;
          closeModal('addModal');
          renderGrids();
          showToast(res.message);
        }
      });
    }

    function openLogsModal() {
      const rows = allIntegrations.filter(i => i.status !== 'Not Connected');
      document.getElementById('logsBody').innerHTML = rows.map(i => `
        <div style="display:flex;justify-content:space-between;padding:8px 10px;border:1px solid var(--border-light);border-radius:8px;background:#FAFBFD;">
          <div><strong>${i.name}</strong> <span style="color:var(--text-muted);">(${i.category})</span></div>
          <div style="color:#15803D;font-weight:700;">${i.lastSyncedAt}</div>
        </div>
      `).join('');
      document.getElementById('logsModal').classList.add('open');
    }

    window.addEventListener('DOMContentLoaded', loadIntegrations);
  </script>
</body>
</html>
"""

for fname in [
    'admin-integrations.html',
    'admin-settings-integrations.html',
    'settings-integrations.html',
    'integrations.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-integrations.html and aliases successfully!")
