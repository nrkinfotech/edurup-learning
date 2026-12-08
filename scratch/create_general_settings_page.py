import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>General Settings | Settings & Access | Edurup Learning</title>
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

    /* ---------------- WORKSPACE LAYOUT ---------------- */
    .gen-layout {
      display: grid;
      grid-template-columns: 220px 1fr;
      gap: 18px;
      align-items: start;
    }

    @media (max-width: 1080px) { .gen-layout { grid-template-columns: 1fr; } }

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

    @media (max-width: 1080px) {
      .sec-nav-card { position: static; flex-direction: row; flex-wrap: wrap; }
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

    /* Cards Grid (2 Columns) */
    .cards-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1.12fr;
      gap: 15px;
      align-items: start;
    }

    @media (max-width: 1180px) { .cards-grid-2 { grid-template-columns: 1fr; } }

    .setting-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 17px 19px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: box-shadow 0.2s, border-color 0.2s;
      height: 100%;
    }

    .setting-card.highlighted {
      border-color: #2563EB;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
    }

    .card-head {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      margin-bottom: 14px;
    }

    .card-head-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
      flex-shrink: 0;
    }

    .card-head h3 { font-size: 14.5px; font-weight: 800; color: var(--text-main); line-height: 1.25; }
    .card-head p { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }

    /* Form Controls */
    .f-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 11px;
    }

    @media (max-width: 560px) { .f-grid-2 { grid-template-columns: 1fr; } }

    .f-group {
      display: flex;
      flex-direction: column;
      gap: 5px;
      margin-bottom: 11px;
    }

    .f-group label {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .f-group label span.req { color: #EF4444; }

    .f-input, .f-select {
      width: 100%;
      padding: 8px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
    }

    .input-icon-wrap {
      position: relative;
    }

    .input-icon-wrap i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      font-size: 12.5px;
    }

    .input-icon-wrap input {
      padding-left: 32px;
    }

    /* Radio Lists */
    .radio-stack {
      display: flex;
      flex-direction: column;
      gap: 9px;
      margin-top: 6px;
    }

    .radio-opt {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
    }

    /* Toggles */
    .toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 5px 0;
      font-size: 12.5px;
      font-weight: 500;
      color: var(--text-main);
    }

    .toggle-lbl {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .toggle-lbl i {
      width: 15px;
      color: var(--text-muted);
      font-size: 13px;
      text-align: center;
    }

    .toggle-switch {
      position: relative;
      width: 40px;
      height: 22px;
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
      height: 16px;
      width: 16px;
      left: 3px;
      bottom: 3px;
      background: #FFFFFF;
      border-radius: 50%;
      transition: 0.2s;
      box-shadow: 0 1px 2px rgba(0,0,0,0.2);
    }

    .toggle-switch input:checked + .toggle-slider { background: #1D4ED8; }
    .toggle-switch input:checked + .toggle-slider::before { transform: translateX(18px); }

    .inline-toggle-wrap {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-top: 4px;
      font-size: 12px;
      font-weight: 600;
    }

    /* Platform Preferences inner split */
    .pref-split {
      display: grid;
      grid-template-columns: 1.05fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 760px) { .pref-split { grid-template-columns: 1fr; } }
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
          <input type="text" id="topSearchInput" placeholder="Search settings, preferences, configuration..." onkeyup="filterGeneralCards(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('All platform general defaults are synced')" title="Notifications">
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
        <a href="admin-general-settings.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">General</span>
      </div>

      <!-- HEADER BAR -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-gear"></i>
          </div>
          <div class="page-title-text">
            <h1>General Settings</h1>
            <p>Configure platform preferences, defaults and global settings for Edurup Learning.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="saveGeneralSettings()">
          <i class="fa-regular fa-floppy-disk"></i> Save Changes
        </button>
      </div>

      <!-- WORKSPACE -->
      <div class="gen-layout">

        <!-- LEFT SUB-MENU -->
        <div class="sec-nav-card">
          <button class="sec-nav-btn active" onclick="focusSection(this, 'all')"><i class="fa-solid fa-gear"></i> General Settings</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardPlatform')"><i class="fa-solid fa-globe"></i> Localization</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardDateTime')"><i class="fa-regular fa-calendar"></i> Date & Time</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardAcademic')"><i class="fa-solid fa-graduation-cap"></i> Academic Preferences</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardComm')"><i class="fa-regular fa-comment-dots"></i> Communication Defaults</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardNotif')"><i class="fa-regular fa-bell"></i> Notification Settings</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardPrefs')"><i class="fa-solid fa-database"></i> File & Storage</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardPrefs')"><i class="fa-solid fa-sliders"></i> Platform Preferences</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardPrefs')"><i class="fa-solid fa-toggle-on"></i> Feature Toggles</button>
        </div>

        <!-- RIGHT GRID -->
        <div class="cards-grid-2">

          <!-- 1. Platform Settings -->
          <div class="setting-card" id="cardPlatform" data-keywords="platform name language timezone currency localization">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-solid fa-laptop"></i></div>
              <div>
                <h3>Platform Settings</h3>
                <p>Core platform configurations</p>
              </div>
            </div>

            <div class="f-group">
              <label>Platform Name <span class="req">*</span></label>
              <input type="text" class="f-input" id="gPlatformName" value="Edurup Learning">
            </div>

            <div class="f-grid-2">
              <div class="f-group">
                <label>Default Language</label>
                <select class="f-select" id="gLanguage">
                  <option value="English">English</option>
                  <option value="Hindi">Hindi</option>
                  <option value="Telugu">Telugu</option>
                  <option value="Tamil">Tamil</option>
                </select>
              </div>

              <div class="f-group">
                <label>Default Time Zone</label>
                <select class="f-select" id="gTimezone">
                  <option value="(GMT+05:30) India (IST)">(GMT+05:30) India (IST)</option>
                  <option value="(UTC+00:00) UTC">(UTC+00:00) UTC</option>
                  <option value="(GMT-05:00) Eastern Time (EST)">(GMT-05:00) Eastern Time (EST)</option>
                </select>
              </div>
            </div>

            <div class="f-group" style="max-width:210px;margin-bottom:0;">
              <label>Default Currency</label>
              <select class="f-select" id="gCurrency">
                <option value="INR (₹)">INR (₹)</option>
                <option value="USD ($)">USD ($)</option>
                <option value="EUR (€)">EUR (€)</option>
              </select>
            </div>
          </div>

          <!-- 2. Date & Time Format -->
          <div class="setting-card" id="cardDateTime" data-keywords="date time format 12 hour 24 hour">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-regular fa-calendar"></i></div>
              <div>
                <h3>Date & Time Format</h3>
                <p>Set how dates and time are displayed across the platform</p>
              </div>
            </div>

            <div class="f-grid-2">
              <div>
                <div style="font-size:12px;font-weight:700;margin-bottom:6px;">Date Format</div>
                <div class="radio-stack">
                  <label class="radio-opt"><input type="radio" name="gDateFormat" value="DD MMM, YYYY (26 Nov, 2026)" checked> DD MMM, YYYY (26 Nov, 2026)</label>
                  <label class="radio-opt"><input type="radio" name="gDateFormat" value="DD/MM/YYYY (26/11/2026)"> DD/MM/YYYY (26/11/2026)</label>
                  <label class="radio-opt"><input type="radio" name="gDateFormat" value="MM/DD/YYYY (11/26/2026)"> MM/DD/YYYY (11/26/2026)</label>
                  <label class="radio-opt"><input type="radio" name="gDateFormat" value="YYYY-MM-DD (2026-11-26)"> YYYY-MM-DD (2026-11-26)</label>
                </div>
              </div>

              <div>
                <div style="font-size:12px;font-weight:700;margin-bottom:6px;">Time Format</div>
                <div class="radio-stack">
                  <label class="radio-opt"><input type="radio" name="gTimeFormat" value="12-hour (06:00 PM)" checked> 12-hour (06:00 PM)</label>
                  <label class="radio-opt"><input type="radio" name="gTimeFormat" value="24-hour (18:00)"> 24-hour (18:00)</label>
                </div>
              </div>
            </div>
          </div>

          <!-- 3. Academic Preferences -->
          <div class="setting-card" id="cardAcademic" data-keywords="academic batch duration class recording auto enroll">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-solid fa-graduation-cap"></i></div>
              <div>
                <h3>Academic Preferences</h3>
                <p>Default values for courses, batches and learning</p>
              </div>
            </div>

            <div class="f-grid-2">
              <div class="f-group">
                <label>Default Batch Duration</label>
                <select class="f-select" id="gBatchDuration">
                  <option value="4 Months">4 Months</option>
                  <option value="3 Months">3 Months</option>
                  <option value="6 Months">6 Months</option>
                  <option value="12 Months">12 Months</option>
                </select>
              </div>

              <div class="f-group">
                <label>Default Class Type</label>
                <select class="f-select" id="gClassType">
                  <option value="Live (Online)">Live (Online)</option>
                  <option value="Hybrid">Hybrid</option>
                  <option value="Recorded">Recorded</option>
                </select>
              </div>
            </div>

            <div class="f-grid-2" style="margin-top:4px;">
              <div>
                <div style="font-size:11.5px;font-weight:700;margin-bottom:4px;">Class Recording</div>
                <div class="inline-toggle-wrap">
                  <label class="toggle-switch">
                    <input type="checkbox" id="gRecording" checked>
                    <span class="toggle-slider"></span>
                  </label>
                  <span>Enable class recording</span>
                </div>
              </div>

              <div>
                <div style="font-size:11.5px;font-weight:700;margin-bottom:4px;">Auto Enrollment</div>
                <div class="inline-toggle-wrap">
                  <label class="toggle-switch">
                    <input type="checkbox" id="gAutoEnroll" checked>
                    <span class="toggle-slider"></span>
                  </label>
                  <span>Auto enroll after payment</span>
                </div>
              </div>
            </div>
          </div>

          <!-- 4. Communication Defaults -->
          <div class="setting-card" id="cardComm" data-keywords="communication defaults email whatsapp sms sender">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-regular fa-envelope"></i></div>
              <div>
                <h3>Communication Defaults</h3>
                <p>Default settings for emails, WhatsApp and SMS</p>
              </div>
            </div>

            <div class="f-grid-2">
              <div class="f-group">
                <label>From Email <span class="req">*</span></label>
                <div class="input-icon-wrap">
                  <i class="fa-regular fa-envelope"></i>
                  <input type="email" class="f-input" id="gFromEmail" value="noreply@eduruplearning.com">
                </div>
              </div>

              <div class="f-group">
                <label>Reply To Email</label>
                <div class="input-icon-wrap">
                  <i class="fa-regular fa-envelope"></i>
                  <input type="email" class="f-input" id="gReplyEmail" value="support@eduruplearning.com">
                </div>
              </div>

              <div class="f-group" style="margin-bottom:0;">
                <label>From Name</label>
                <input type="text" class="f-input" id="gFromName" value="Edurup Learning">
              </div>

              <div class="f-group" style="margin-bottom:0;">
                <label>Default Sender (WhatsApp/SMS)</label>
                <select class="f-select" id="gSender">
                  <option value="Edurup Learning">Edurup Learning</option>
                  <option value="EDURUP">EDURUP</option>
                  <option value="Edurup Alerts">Edurup Alerts</option>
                </select>
              </div>
            </div>
          </div>

          <!-- 5. Notification Settings -->
          <div class="setting-card" id="cardNotif" data-keywords="notifications enrollment payment class assignment internship">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-regular fa-bell"></i></div>
              <div>
                <h3>Notification Settings</h3>
                <p>Control system and user notifications</p>
              </div>
            </div>

            <div style="display:flex;flex-direction:column;gap:8px;">
              <div class="toggle-row">
                <span class="toggle-lbl"><i class="fa-regular fa-user"></i> Enrollment notifications</span>
                <label class="toggle-switch"><input type="checkbox" id="nEnroll" checked><span class="toggle-slider"></span></label>
              </div>
              <div class="toggle-row">
                <span class="toggle-lbl"><i class="fa-regular fa-credit-card"></i> Payment notifications</span>
                <label class="toggle-switch"><input type="checkbox" id="nPayment" checked><span class="toggle-slider"></span></label>
              </div>
              <div class="toggle-row">
                <span class="toggle-lbl"><i class="fa-regular fa-calendar-check"></i> Class & learning reminders</span>
                <label class="toggle-switch"><input type="checkbox" id="nClass" checked><span class="toggle-slider"></span></label>
              </div>
              <div class="toggle-row">
                <span class="toggle-lbl"><i class="fa-regular fa-clipboard"></i> Assignment & project reminders</span>
                <label class="toggle-switch"><input type="checkbox" id="nAssign" checked><span class="toggle-slider"></span></label>
              </div>
              <div class="toggle-row">
                <span class="toggle-lbl"><i class="fa-solid fa-award"></i> Internship & certificate updates</span>
                <label class="toggle-switch"><input type="checkbox" id="nIntern" checked><span class="toggle-slider"></span></label>
              </div>
            </div>
          </div>

          <!-- 6. Platform Preferences -->
          <div class="setting-card" id="cardPrefs" data-keywords="platform preferences landing timeout upload dark mode whatsapp chat">
            <div class="card-head">
              <div class="card-head-icon"><i class="fa-solid fa-sliders"></i></div>
              <div>
                <h3>Platform Preferences</h3>
                <p>General platform behavior and user experience</p>
              </div>
            </div>

            <div class="pref-split">
              <div style="display:flex;flex-direction:column;gap:9px;">
                <div class="f-group" style="margin-bottom:0;">
                  <label>Default Landing Page</label>
                  <select class="f-select" id="pLanding">
                    <option value="Dashboard">Dashboard</option>
                    <option value="Students Management">Students Management</option>
                    <option value="Reports & Analytics">Reports & Analytics</option>
                  </select>
                </div>

                <div class="f-group" style="margin-bottom:0;">
                  <label>Session Timeout</label>
                  <select class="f-select" id="pTimeout">
                    <option value="15 Minutes">15 Minutes</option>
                    <option value="30 Minutes">30 Minutes</option>
                    <option value="60 Minutes">60 Minutes</option>
                    <option value="2 Hours">2 Hours</option>
                  </select>
                </div>

                <div class="f-group" style="margin-bottom:0;">
                  <label>Max File Upload Size</label>
                  <select class="f-select" id="pUploadSize">
                    <option value="10 MB">10 MB</option>
                    <option value="25 MB">25 MB</option>
                    <option value="50 MB">50 MB</option>
                    <option value="100 MB">100 MB</option>
                  </select>
                </div>

                <div class="f-group" style="margin-bottom:0;">
                  <label>Allowed File Types</label>
                  <select class="f-select" id="pFileTypes">
                    <option value="PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, JPG, PNG">PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, JPG, PNG</option>
                    <option value="PDF, DOCX, XLSX Only">PDF, DOCX, XLSX Only</option>
                  </select>
                </div>
              </div>

              <div style="display:flex;flex-direction:column;gap:8px;padding-top:4px;">
                <div class="toggle-row">
                  <span class="toggle-lbl"><i class="fa-solid fa-user-plus"></i> Allow student sign up</span>
                  <label class="toggle-switch"><input type="checkbox" id="pSignup" checked><span class="toggle-slider"></span></label>
                </div>
                <div class="toggle-row">
                  <span class="toggle-lbl"><i class="fa-solid fa-bullseye"></i> Allow lead capture from website</span>
                  <label class="toggle-switch"><input type="checkbox" id="pLeadCap" checked><span class="toggle-slider"></span></label>
                </div>
                <div class="toggle-row">
                  <span class="toggle-lbl"><i class="fa-brands fa-whatsapp"></i> Show WhatsApp chat on portal</span>
                  <label class="toggle-switch"><input type="checkbox" id="pWaChat" checked><span class="toggle-slider"></span></label>
                </div>
                <div class="toggle-row">
                  <span class="toggle-lbl"><i class="fa-regular fa-moon"></i> Enable dark mode</span>
                  <label class="toggle-switch"><input type="checkbox" id="pDarkMode"><span class="toggle-slider"></span></label>
                </div>
                <div class="toggle-row">
                  <span class="toggle-lbl"><i class="fa-regular fa-circle-question"></i> Show help & tutorials</span>
                  <label class="toggle-switch"><input type="checkbox" id="pTutorials" checked><span class="toggle-slider"></span></label>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </main>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    function focusSection(btn, targetId) {
      document.querySelectorAll('.sec-nav-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.setting-card').forEach(c => c.classList.remove('highlighted'));
      if (targetId !== 'all') {
        const el = document.getElementById(targetId);
        if (el) {
          el.classList.add('highlighted');
          el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }
    }

    function filterGeneralCards(q) {
      const term = (q || '').trim().toLowerCase();
      document.querySelectorAll('.setting-card').forEach(c => {
        const hay = (c.getAttribute('data-keywords') || '') + ' ' + c.textContent.toLowerCase();
        c.style.display = !term || hay.includes(term) ? '' : 'none';
      });
    }

    function applySettings(s) {
      if (s.platform) {
        document.getElementById('gPlatformName').value = s.platform.platformName || 'Edurup Learning';
        document.getElementById('gLanguage').value = s.platform.defaultLanguage || 'English';
        document.getElementById('gTimezone').value = s.platform.defaultTimezone || '(GMT+05:30) India (IST)';
        document.getElementById('gCurrency').value = s.platform.defaultCurrency || 'INR (₹)';
      }
      if (s.dateTime) {
        document.querySelectorAll('input[name="gDateFormat"]').forEach(r => { r.checked = (r.value === s.dateTime.dateFormat); });
        document.querySelectorAll('input[name="gTimeFormat"]').forEach(r => { r.checked = (r.value === s.dateTime.timeFormat); });
      }
      if (s.academic) {
        document.getElementById('gBatchDuration').value = s.academic.defaultBatchDuration || '4 Months';
        document.getElementById('gClassType').value = s.academic.defaultClassType || 'Live (Online)';
        document.getElementById('gRecording').checked = !!s.academic.enableClassRecording;
        document.getElementById('gAutoEnroll').checked = !!s.academic.autoEnrollAfterPayment;
      }
      if (s.communication) {
        document.getElementById('gFromEmail').value = s.communication.fromEmail || 'noreply@eduruplearning.com';
        document.getElementById('gReplyEmail').value = s.communication.replyToEmail || 'support@eduruplearning.com';
        document.getElementById('gFromName').value = s.communication.fromName || 'Edurup Learning';
        document.getElementById('gSender').value = s.communication.defaultSender || 'Edurup Learning';
      }
      if (s.notifications) {
        document.getElementById('nEnroll').checked = !!s.notifications.enrollment;
        document.getElementById('nPayment').checked = !!s.notifications.payment;
        document.getElementById('nClass').checked = !!s.notifications.classReminders;
        document.getElementById('nAssign').checked = !!s.notifications.assignmentReminders;
        document.getElementById('nIntern').checked = !!s.notifications.internshipUpdates;
      }
      if (s.preferences) {
        document.getElementById('pLanding').value = s.preferences.defaultLandingPage || 'Dashboard';
        document.getElementById('pTimeout').value = s.preferences.sessionTimeout || '60 Minutes';
        document.getElementById('pUploadSize').value = s.preferences.maxUploadSize || '50 MB';
        document.getElementById('pFileTypes').value = s.preferences.allowedFileTypes || 'PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, JPG, PNG';
        document.getElementById('pSignup').checked = !!s.preferences.allowStudentSignup;
        document.getElementById('pLeadCap').checked = !!s.preferences.allowLeadCapture;
        document.getElementById('pWaChat').checked = !!s.preferences.showWhatsAppChat;
        document.getElementById('pDarkMode').checked = !!s.preferences.enableDarkMode;
        document.getElementById('pTutorials').checked = !!s.preferences.showHelpTutorials;
      }
    }

    function saveGeneralSettings() {
      const df = document.querySelector('input[name="gDateFormat"]:checked');
      const tf = document.querySelector('input[name="gTimeFormat"]:checked');
      const payload = {
        platform: {
          platformName: document.getElementById('gPlatformName').value.trim() || 'Edurup Learning',
          defaultLanguage: document.getElementById('gLanguage').value,
          defaultTimezone: document.getElementById('gTimezone').value,
          defaultCurrency: document.getElementById('gCurrency').value
        },
        dateTime: {
          dateFormat: df ? df.value : 'DD MMM, YYYY (26 Nov, 2026)',
          timeFormat: tf ? tf.value : '12-hour (06:00 PM)'
        },
        academic: {
          defaultBatchDuration: document.getElementById('gBatchDuration').value,
          defaultClassType: document.getElementById('gClassType').value,
          enableClassRecording: document.getElementById('gRecording').checked,
          autoEnrollAfterPayment: document.getElementById('gAutoEnroll').checked
        },
        communication: {
          fromEmail: document.getElementById('gFromEmail').value.trim(),
          replyToEmail: document.getElementById('gReplyEmail').value.trim(),
          fromName: document.getElementById('gFromName').value.trim(),
          defaultSender: document.getElementById('gSender').value
        },
        notifications: {
          enrollment: document.getElementById('nEnroll').checked,
          payment: document.getElementById('nPayment').checked,
          classReminders: document.getElementById('nClass').checked,
          assignmentReminders: document.getElementById('nAssign').checked,
          internshipUpdates: document.getElementById('nIntern').checked
        },
        preferences: {
          defaultLandingPage: document.getElementById('pLanding').value,
          sessionTimeout: document.getElementById('pTimeout').value,
          maxUploadSize: document.getElementById('pUploadSize').value,
          allowedFileTypes: document.getElementById('pFileTypes').value,
          allowStudentSignup: document.getElementById('pSignup').checked,
          allowLeadCapture: document.getElementById('pLeadCap').checked,
          showWhatsAppChat: document.getElementById('pWaChat').checked,
          enableDarkMode: document.getElementById('pDarkMode').checked,
          showHelpTutorials: document.getElementById('pTutorials').checked
        }
      };

      fetch('/api/admin/settings/general', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.settings) {
          applySettings(res.settings);
          showToast(res.message);
        }
      });
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/settings/general')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.settings) applySettings(res.settings);
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-general-settings.html',
    'admin-settings-general.html',
    'settings-general.html',
    'general-settings.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-general-settings.html and aliases successfully!")
