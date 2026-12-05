import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Security | Settings & Access | Edurup Learning</title>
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

    /* ---------------- SECURITY WORKSPACE GRID ---------------- */
    .security-layout {
      display: grid;
      grid-template-columns: 225px 1fr;
      gap: 18px;
      align-items: start;
    }

    @media (max-width: 1100px) {
      .security-layout { grid-template-columns: 1fr; }
    }

    /* Left Vertical Section Menu */
    .sec-nav-card {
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

    @media (max-width: 1100px) {
      .sec-nav-card {
        position: static;
        flex-direction: row;
        flex-wrap: wrap;
      }
    }

    .sec-nav-btn {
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

    .sec-nav-btn i { width: 16px; text-align: center; color: var(--text-muted); font-size: 13px; }
    .sec-nav-btn:hover { background: #F8FAFC; }
    .sec-nav-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .sec-nav-btn.active i { color: #FFFFFF; }

    /* Right Security Area */
    .sec-main {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-width: 0;
    }

    /* 4 KPI Cards Row */
    .kpi-grid-4 {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }

    @media (max-width: 1280px) { .kpi-grid-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 600px) { .kpi-grid-4 { grid-template-columns: 1fr; } }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 15px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-left {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .kpi-icon-box {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }

    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-blue { background: #EFF6FF; color: #2563EB; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }

    .kpi-lbl { font-size: 11.5px; font-weight: 600; color: var(--text-muted); }
    .kpi-val { font-size: 18px; font-weight: 800; color: var(--text-main); margin-top: 2px; line-height: 1.15; }
    .kpi-val span.sub { font-size: 12px; font-weight: 600; color: var(--text-muted); margin-left: 3px; }

    /* Policy Cards 2-Column Masonry Grid */
    .policies-grid {
      display: grid;
      grid-template-columns: 1.05fr 1fr;
      gap: 14px;
      align-items: start;
    }

    @media (max-width: 1180px) {
      .policies-grid { grid-template-columns: 1fr; }
    }

    .col-stack {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .policy-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 17px 19px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: box-shadow 0.2s, border-color 0.2s;
    }

    .policy-card.highlighted {
      border-color: #2563EB;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
    }

    .policy-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 13px;
    }

    .policy-head-left {
      display: flex;
      align-items: flex-start;
      gap: 10px;
    }

    .policy-head-icon {
      width: 32px;
      height: 32px;
      border-radius: 9px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }

    .policy-head h3 { font-size: 14.5px; font-weight: 800; color: var(--text-main); line-height: 1.25; }
    .policy-head p { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }

    .badge-enabled {
      padding: 3px 10px;
      border-radius: 7px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .badge-disabled {
      padding: 3px 10px;
      border-radius: 7px;
      background: #F1F5F9;
      color: #475569;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .btn-manage-ip {
      padding: 5px 10px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      white-space: nowrap;
    }
    .btn-manage-ip:hover { background: #EFF6FF; }

    /* Rows inside Policy Cards */
    .setting-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .setting-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      font-size: 12.5px;
      font-weight: 500;
      color: var(--text-main);
    }

    .setting-select {
      padding: 6px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      min-width: 150px;
      outline: none;
      cursor: pointer;
    }

    /* Toggle Switch */
    .toggle-switch {
      position: relative;
      width: 40px;
      height: 22px;
      flex-shrink: 0;
      display: inline-block;
    }

    .toggle-switch input {
      opacity: 0;
      width: 0;
      height: 0;
    }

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
      height: 16px;
      width: 16px;
      left: 3px;
      bottom: 3px;
      background: #FFFFFF;
      border-radius: 50%;
      transition: 0.2s;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    }

    .toggle-switch input:checked + .toggle-slider { background: #1D4ED8; }
    .toggle-switch input:checked + .toggle-slider::before { transform: translateX(18px); }

    /* Two-Factor Card Details */
    .tfa-split {
      display: grid;
      grid-template-columns: 1fr 150px;
      gap: 12px;
      align-items: center;
      margin-top: 12px;
      padding-top: 10px;
      border-top: 1px solid var(--border-light);
    }

    @media (max-width: 520px) { .tfa-split { grid-template-columns: 1fr; } }

    .radio-group {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-top: 6px;
    }

    .radio-item {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
    }

    .tfa-illustration {
      background: linear-gradient(145deg, #EFF6FF, #DBEAFE);
      border-radius: 12px;
      padding: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 98px;
      position: relative;
    }

    .phone-mock {
      width: 56px;
      height: 76px;
      border-radius: 10px;
      background: #FFFFFF;
      border: 2px solid #93C5FD;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 6px;
      box-shadow: 0 6px 14px rgba(37, 99, 235, 0.14);
    }

    .phone-dots {
      display: flex;
      gap: 3px;
    }

    .phone-dots span {
      width: 5px;
      height: 5px;
      border-radius: 50%;
      background: #2563EB;
    }

    /* Data Protection 2-subcol */
    .dp-grid {
      display: grid;
      grid-template-columns: 1.25fr 1fr;
      gap: 14px;
      align-items: start;
    }

    @media (max-width: 680px) { .dp-grid { grid-template-columns: 1fr; } }

    /* IP Modal */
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

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 10px;
    }

    .modal-head h3 { font-size: 16px; font-weight: 800; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }

    .ip-list-box {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .ip-chip {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: 7px;
      background: #EFF6FF;
      color: #1D4ED8;
      font-size: 11.5px;
      font-weight: 700;
    }

    .ip-chip i { cursor: pointer; font-size: 10px; }

    .ip-add-row {
      display: flex;
      gap: 8px;
    }

    .ip-add-row input {
      flex: 1;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
    }

    .btn-primary {
      padding: 8px 14px;
      border: none;
      border-radius: 8px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12.5px;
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
          <input type="text" id="topSearchInput" placeholder="Search settings, security, access, 2FA..." onkeyup="filterSecurityCards(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('7 failed login attempts blocked in last 7 days')" title="Notifications">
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
        <a href="admin-security.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Security</span>
      </div>

      <!-- TITLE -->
      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-shield-halved"></i>
        </div>
        <div class="page-title-text">
          <h1>Security</h1>
          <p>Manage platform security, login policies, access control and data protection.</p>
        </div>
      </div>

      <!-- WORKSPACE LAYOUT -->
      <div class="security-layout">

        <!-- LEFT SECONDARY MENU -->
        <div class="sec-nav-card">
          <button class="sec-nav-btn active" onclick="focusSection(this, 'overview')"><i class="fa-solid fa-lock"></i> Overview</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardAuth')"><i class="fa-regular fa-user"></i> Authentication</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardPassword')"><i class="fa-solid fa-key"></i> Password Policy</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'card2FA')"><i class="fa-solid fa-shield-halved"></i> Two-Factor Authentication</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardSession')"><i class="fa-solid fa-layer-group"></i> Session Management</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardIP')"><i class="fa-solid fa-location-dot"></i> IP Access Control</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardData')"><i class="fa-solid fa-database"></i> Data Protection</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardAuth')"><i class="fa-solid fa-sliders"></i> Login & Access Rules</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardAccount')"><i class="fa-solid fa-user-shield"></i> Account Security</button>
        </div>

        <!-- RIGHT AREA -->
        <div class="sec-main">

          <!-- 4 KPI CARDS -->
          <div class="kpi-grid-4">
            <div class="kpi-card">
              <div class="kpi-left">
                <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-shield-halved"></i></div>
                <div>
                  <div class="kpi-lbl">Security Score</div>
                  <div class="kpi-val" id="kpiScore">92 / 100</div>
                </div>
              </div>
              <i class="fa-regular fa-circle-question" style="color:var(--text-sub);cursor:pointer;" onclick="showToast('Calculated dynamically from active security policies')"></i>
            </div>

            <div class="kpi-card">
              <div class="kpi-left">
                <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-user"></i></div>
                <div>
                  <div class="kpi-lbl">Active Users</div>
                  <div class="kpi-val" id="kpiActiveUsers">18</div>
                </div>
              </div>
            </div>

            <div class="kpi-card">
              <div class="kpi-left">
                <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-lock"></i></div>
                <div>
                  <div class="kpi-lbl">2FA Enabled</div>
                  <div class="kpi-val" id="kpi2faUsers">14 <span class="sub">(78%)</span></div>
                </div>
              </div>
            </div>

            <div class="kpi-card">
              <div class="kpi-left">
                <div class="kpi-icon-box kpi-amber"><i class="fa-solid fa-triangle-exclamation"></i></div>
                <div>
                  <div class="kpi-lbl">Failed Login Attempts</div>
                  <div class="kpi-val" id="kpiFailed7d">7 <span class="sub">(Last 7 days)</span></div>
                </div>
              </div>
            </div>
          </div>

          <!-- POLICIES 2-COLUMN GRID -->
          <div class="policies-grid">

            <!-- LEFT STACK -->
            <div class="col-stack">

              <!-- Authentication Settings -->
              <div class="policy-card" id="cardAuth" data-keywords="authentication login email mobile sso captcha lock">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-shield-halved"></i></div>
                    <div>
                      <h3>Authentication Settings</h3>
                      <p>Configure how users sign in to the platform.</p>
                    </div>
                  </div>
                </div>

                <div class="setting-list">
                  <div class="setting-row">
                    <span>Allow email/username login</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="authEmailUsername" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Allow mobile number login</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="authMobile" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Enable SSO (Google Workspace)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="authSso" onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Login captcha (after multiple failed attempts)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="authCaptcha" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Max failed login attempts</span>
                    <select class="setting-select" id="authMaxAttempts" onchange="saveSettings()">
                      <option value="3">3</option>
                      <option value="5" selected>5</option>
                      <option value="10">10</option>
                      <option value="Unlimited">Unlimited</option>
                    </select>
                  </div>

                  <div class="setting-row">
                    <span>Account lock duration</span>
                    <select class="setting-select" id="authLockDuration" onchange="saveSettings()">
                      <option value="5 Minutes">5 Minutes</option>
                      <option value="15 Minutes" selected>15 Minutes</option>
                      <option value="30 Minutes">30 Minutes</option>
                      <option value="1 Hour">1 Hour</option>
                    </select>
                  </div>
                </div>
              </div>

              <!-- Password Policy -->
              <div class="policy-card" id="cardPassword" data-keywords="password policy strong uppercase lowercase special">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-key"></i></div>
                    <div>
                      <h3>Password Policy</h3>
                      <p>Set rules for strong and secure passwords.</p>
                    </div>
                  </div>
                </div>

                <div class="setting-list">
                  <div class="setting-row">
                    <span>Enforce strong passwords</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="pwStrong" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Minimum password length</span>
                    <select class="setting-select" id="pwMinLength" onchange="saveSettings()">
                      <option value="6 Characters">6 Characters</option>
                      <option value="8 Characters" selected>8 Characters</option>
                      <option value="10 Characters">10 Characters</option>
                      <option value="12 Characters">12 Characters</option>
                    </select>
                  </div>

                  <div class="setting-row">
                    <span>Require uppercase letter (A–Z)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="pwUpper" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Require lowercase letter (a–z)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="pwLower" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Require number (0–9)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="pwNumber" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Require special character (!, @, #, etc.)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="pwSpecial" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Force password change (every)</span>
                    <select class="setting-select" id="pwForceEvery" onchange="saveSettings()">
                      <option value="30 Days">30 Days</option>
                      <option value="60 Days">60 Days</option>
                      <option value="90 Days" selected>90 Days</option>
                      <option value="180 Days">180 Days</option>
                    </select>
                  </div>
                </div>
              </div>

              <!-- Data Protection & Privacy -->
              <div class="policy-card" id="cardData" data-keywords="data protection privacy encryption https backup retention">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-database"></i></div>
                    <div>
                      <h3>Data Protection & Privacy</h3>
                      <p>Manage data security, backups and privacy controls.</p>
                    </div>
                  </div>
                </div>

                <div class="dp-grid">
                  <div class="setting-list">
                    <div class="setting-row">
                      <span>Enable data encryption (at rest)</span>
                      <label class="toggle-switch">
                        <input type="checkbox" id="dpEncrypt" checked onchange="saveSettings()">
                        <span class="toggle-slider"></span>
                      </label>
                    </div>
                    <div class="setting-row">
                      <span>Enable secure data transfer (HTTPS only)</span>
                      <label class="toggle-switch">
                        <input type="checkbox" id="dpHttps" checked onchange="saveSettings()">
                        <span class="toggle-slider"></span>
                      </label>
                    </div>
                    <div class="setting-row">
                      <span>Automatic database backup</span>
                      <label class="toggle-switch">
                        <input type="checkbox" id="dpBackup" checked onchange="saveSettings()">
                        <span class="toggle-slider"></span>
                      </label>
                    </div>
                  </div>

                  <div class="setting-list">
                    <div class="setting-row">
                      <span>Backup frequency</span>
                      <select class="setting-select" style="min-width:110px;" id="dpFreq" onchange="saveSettings()">
                        <option value="Hourly">Hourly</option>
                        <option value="Daily" selected>Daily</option>
                        <option value="Weekly">Weekly</option>
                      </select>
                    </div>
                    <div class="setting-row">
                      <span>Backup retention</span>
                      <select class="setting-select" style="min-width:110px;" id="dpRetention" onchange="saveSettings()">
                        <option value="7 Days">7 Days</option>
                        <option value="30 Days" selected>30 Days</option>
                        <option value="90 Days">90 Days</option>
                      </select>
                    </div>
                  </div>
                </div>
              </div>

            </div>

            <!-- RIGHT STACK -->
            <div class="col-stack">

              <!-- Two-Factor Authentication (2FA) -->
              <div class="policy-card" id="card2FA" data-keywords="two factor authentication 2fa users roles">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-shield-halved"></i></div>
                    <div>
                      <h3>Two-Factor Authentication (2FA)</h3>
                      <p>Add an extra layer of security to user accounts.</p>
                    </div>
                  </div>
                  <span class="badge-enabled" id="tfaBadge">Enabled</span>
                </div>

                <div class="setting-row">
                  <span style="font-weight:600;">Enable Two-Factor Authentication</span>
                  <label class="toggle-switch">
                    <input type="checkbox" id="tfaEnabled" checked onchange="saveSettings()">
                    <span class="toggle-slider"></span>
                  </label>
                </div>

                <div class="tfa-split">
                  <div>
                    <div style="font-size:12px;font-weight:700;color:var(--text-main);">Applicable for</div>
                    <div class="radio-group">
                      <label class="radio-item">
                        <input type="radio" name="tfaScope" value="All users" checked onchange="saveSettings()"> All users
                      </label>
                      <label class="radio-item">
                        <input type="radio" name="tfaScope" value="Admins & Staff only" onchange="saveSettings()"> Admins & Staff only
                      </label>
                      <label class="radio-item">
                        <input type="radio" name="tfaScope" value="Selected roles" onchange="saveSettings()"> Selected roles
                      </label>
                    </div>
                  </div>

                  <div class="tfa-illustration">
                    <div class="phone-mock">
                      <i class="fa-solid fa-lock" style="color:#2563EB;font-size:20px;"></i>
                      <div class="phone-dots"><span></span><span></span><span></span><span></span></div>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Session Management -->
              <div class="policy-card" id="cardSession" data-keywords="session management timeout active sessions">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-layer-group"></i></div>
                    <div>
                      <h3>Session Management</h3>
                      <p>Control user sessions and reduce security risks.</p>
                    </div>
                  </div>
                </div>

                <div class="setting-list">
                  <div class="setting-row">
                    <span>Session timeout (inactivity)</span>
                    <select class="setting-select" id="sessTimeout" onchange="saveSettings()">
                      <option value="15 Minutes">15 Minutes</option>
                      <option value="30 Minutes">30 Minutes</option>
                      <option value="60 Minutes" selected>60 Minutes</option>
                      <option value="2 Hours">2 Hours</option>
                    </select>
                  </div>

                  <div class="setting-row">
                    <span>Allow only one active session per user</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="sessSingle" onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Show active sessions to users</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="sessShow" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>
                </div>
              </div>

              <!-- IP Access Control -->
              <div class="policy-card" id="cardIP" data-keywords="ip access control whitelist blacklist restrict">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-location-dot"></i></div>
                    <div>
                      <h3>IP Access Control</h3>
                      <p>Restrict platform access to specific IP addresses (optional).</p>
                    </div>
                  </div>
                  <button type="button" class="btn-manage-ip" onclick="openIpModal()">
                    Manage IP Addresses <i class="fa-solid fa-arrow-up-right-from-square"></i>
                  </button>
                </div>

                <div class="setting-list">
                  <div class="setting-row">
                    <span>Enable IP whitelist (allow only these IPs)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="ipWhitelist" onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Enable IP blacklist (block specific IPs)</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="ipBlacklist" onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>
                </div>
              </div>

              <!-- Account Security -->
              <div class="policy-card" id="cardAccount" data-keywords="account security email alert new device suspicious">
                <div class="policy-head">
                  <div class="policy-head-left">
                    <div class="policy-head-icon"><i class="fa-solid fa-user-shield"></i></div>
                    <div>
                      <h3>Account Security</h3>
                      <p>Additional security controls for user accounts.</p>
                    </div>
                  </div>
                </div>

                <div class="setting-list">
                  <div class="setting-row">
                    <span>Allow users to change their password</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="accAllowPw" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Send email alert on new device login</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="accEmailDevice" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>

                  <div class="setting-row">
                    <span>Notify on suspicious login activity</span>
                    <label class="toggle-switch">
                      <input type="checkbox" id="accNotifySuspicious" checked onchange="saveSettings()">
                      <span class="toggle-slider"></span>
                    </label>
                  </div>
                </div>
              </div>

            </div>

          </div>
        </div>
      </div>
    </div>
  </main>

  <!-- MANAGE IP ADDRESSES MODAL -->
  <div class="modal-backdrop" id="ipModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Manage IP Addresses</h3>
        <button class="modal-close" onclick="closeIpModal()">&times;</button>
      </div>
      <div style="font-size:12px;font-weight:700;">Whitelisted IPs</div>
      <div class="ip-list-box" id="whitelistContainer"></div>
      <div class="ip-add-row">
        <input type="text" id="newIpInput" placeholder="e.g., 103.42.198.12">
        <button class="btn-primary" onclick="addWhitelistIp()">Add IP</button>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:8px;">
        <button class="btn-primary" onclick="closeIpModal()">Done</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let currentSettings = null;

    function focusSection(btn, targetId) {
      document.querySelectorAll('.sec-nav-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.policy-card').forEach(c => c.classList.remove('highlighted'));
      if (targetId !== 'overview') {
        const el = document.getElementById(targetId);
        if (el) {
          el.classList.add('highlighted');
          el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }
    }

    function filterSecurityCards(q) {
      const term = (q || '').trim().toLowerCase();
      document.querySelectorAll('.policy-card').forEach(card => {
        const kw = (card.getAttribute('data-keywords') || '') + ' ' + card.textContent.toLowerCase();
        card.style.display = !term || kw.includes(term) ? '' : 'none';
      });
    }

    function renderSettings(s) {
      currentSettings = s;
      document.getElementById('kpiScore').textContent = `${s.securityScore || 92} / 100`;
      document.getElementById('kpiActiveUsers').textContent = s.activeUsers || 18;
      document.getElementById('kpi2faUsers').innerHTML = `${s.twoFaUsers || 14} <span class="sub">(${s.twoFaPct || 78}%)</span>`;
      document.getElementById('kpiFailed7d').innerHTML = `${s.failedAttempts7d || 7} <span class="sub">(Last 7 days)</span>`;

      if (s.authentication) {
        document.getElementById('authEmailUsername').checked = !!s.authentication.allowEmailUsername;
        document.getElementById('authMobile').checked = !!s.authentication.allowMobileLogin;
        document.getElementById('authSso').checked = !!s.authentication.enableSsoGoogle;
        document.getElementById('authCaptcha').checked = !!s.authentication.loginCaptcha;
        document.getElementById('authMaxAttempts').value = s.authentication.maxFailedAttempts || '5';
        document.getElementById('authLockDuration').value = s.authentication.accountLockDuration || '15 Minutes';
      }

      if (s.twoFactor) {
        const enabled = !!s.twoFactor.enabled;
        document.getElementById('tfaEnabled').checked = enabled;
        const badge = document.getElementById('tfaBadge');
        badge.textContent = enabled ? 'Enabled' : 'Disabled';
        badge.className = enabled ? 'badge-enabled' : 'badge-disabled';
        document.querySelectorAll('input[name="tfaScope"]').forEach(r => {
          r.checked = (r.value === (s.twoFactor.applicableFor || 'All users'));
        });
      }

      if (s.passwordPolicy) {
        document.getElementById('pwStrong').checked = !!s.passwordPolicy.enforceStrong;
        document.getElementById('pwMinLength').value = s.passwordPolicy.minLength || '8 Characters';
        document.getElementById('pwUpper').checked = !!s.passwordPolicy.requireUppercase;
        document.getElementById('pwLower').checked = !!s.passwordPolicy.requireLowercase;
        document.getElementById('pwNumber').checked = !!s.passwordPolicy.requireNumber;
        document.getElementById('pwSpecial').checked = !!s.passwordPolicy.requireSpecial;
        document.getElementById('pwForceEvery').value = s.passwordPolicy.forceChangeEvery || '90 Days';
      }

      if (s.sessionManagement) {
        document.getElementById('sessTimeout').value = s.sessionManagement.timeout || '60 Minutes';
        document.getElementById('sessSingle').checked = !!s.sessionManagement.singleActiveSession;
        document.getElementById('sessShow').checked = !!s.sessionManagement.showActiveSessions;
      }

      if (s.ipAccessControl) {
        document.getElementById('ipWhitelist').checked = !!s.ipAccessControl.whitelistEnabled;
        document.getElementById('ipBlacklist').checked = !!s.ipAccessControl.blacklistEnabled;
        renderWhitelistChips(s.ipAccessControl.whitelistIps || []);
      }

      if (s.dataProtection) {
        document.getElementById('dpEncrypt').checked = !!s.dataProtection.encryptionAtRest;
        document.getElementById('dpHttps').checked = !!s.dataProtection.httpsOnly;
        document.getElementById('dpBackup').checked = !!s.dataProtection.autoDbBackup;
        document.getElementById('dpFreq').value = s.dataProtection.backupFrequency || 'Daily';
        document.getElementById('dpRetention').value = s.dataProtection.backupRetention || '30 Days';
      }

      if (s.accountSecurity) {
        document.getElementById('accAllowPw').checked = !!s.accountSecurity.allowPasswordChange;
        document.getElementById('accEmailDevice').checked = !!s.accountSecurity.emailAlertNewDevice;
        document.getElementById('accNotifySuspicious').checked = !!s.accountSecurity.notifySuspiciousLogin;
      }
    }

    function collectPayload() {
      const checkedScope = document.querySelector('input[name="tfaScope"]:checked');
      return {
        authentication: {
          allowEmailUsername: document.getElementById('authEmailUsername').checked,
          allowMobileLogin: document.getElementById('authMobile').checked,
          enableSsoGoogle: document.getElementById('authSso').checked,
          loginCaptcha: document.getElementById('authCaptcha').checked,
          maxFailedAttempts: document.getElementById('authMaxAttempts').value,
          accountLockDuration: document.getElementById('authLockDuration').value
        },
        twoFactor: {
          enabled: document.getElementById('tfaEnabled').checked,
          applicableFor: checkedScope ? checkedScope.value : 'All users'
        },
        passwordPolicy: {
          enforceStrong: document.getElementById('pwStrong').checked,
          minLength: document.getElementById('pwMinLength').value,
          requireUppercase: document.getElementById('pwUpper').checked,
          requireLowercase: document.getElementById('pwLower').checked,
          requireNumber: document.getElementById('pwNumber').checked,
          requireSpecial: document.getElementById('pwSpecial').checked,
          forceChangeEvery: document.getElementById('pwForceEvery').value
        },
        sessionManagement: {
          timeout: document.getElementById('sessTimeout').value,
          singleActiveSession: document.getElementById('sessSingle').checked,
          showActiveSessions: document.getElementById('sessShow').checked
        },
        ipAccessControl: {
          whitelistEnabled: document.getElementById('ipWhitelist').checked,
          blacklistEnabled: document.getElementById('ipBlacklist').checked,
          whitelistIps: currentSettings?.ipAccessControl?.whitelistIps || ['103.21.124.10', '49.36.88.14']
        },
        dataProtection: {
          encryptionAtRest: document.getElementById('dpEncrypt').checked,
          httpsOnly: document.getElementById('dpHttps').checked,
          autoDbBackup: document.getElementById('dpBackup').checked,
          backupFrequency: document.getElementById('dpFreq').value,
          backupRetention: document.getElementById('dpRetention').value
        },
        accountSecurity: {
          allowPasswordChange: document.getElementById('accAllowPw').checked,
          emailAlertNewDevice: document.getElementById('accEmailDevice').checked,
          notifySuspiciousLogin: document.getElementById('accNotifySuspicious').checked
        }
      };
    }

    function saveSettings() {
      fetch('/api/admin/settings/security', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(collectPayload())
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.settings) {
          renderSettings(res.settings);
          showToast(res.message);
        }
      });
    }

    function renderWhitelistChips(ips) {
      document.getElementById('whitelistContainer').innerHTML = ips.map((ip, idx) => `
        <span class="ip-chip">${ip} <i class="fa-solid fa-xmark" onclick="removeWhitelistIp(${idx})"></i></span>
      `).join('');
    }

    function addWhitelistIp() {
      const val = document.getElementById('newIpInput').value.trim();
      if (!val) return;
      if (!currentSettings.ipAccessControl) currentSettings.ipAccessControl = { whitelistIps: [] };
      currentSettings.ipAccessControl.whitelistIps.push(val);
      document.getElementById('newIpInput').value = '';
      saveSettings();
    }

    function removeWhitelistIp(idx) {
      currentSettings.ipAccessControl.whitelistIps.splice(idx, 1);
      saveSettings();
    }

    function openIpModal() { document.getElementById('ipModal').classList.add('open'); }
    function closeIpModal() { document.getElementById('ipModal').classList.remove('open'); }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/settings/security')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.settings) renderSettings(res.settings);
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-security.html',
    'admin-settings-security.html',
    'settings-security.html',
    'security.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-security.html and aliases successfully!")
