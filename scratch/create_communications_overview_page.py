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
  <title>Communications Overview | Communications | Edurup Learning</title>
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

    /* Tabs */
    .tabs-row {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 10px;
    }
    @media (max-width: 1100px) { .tabs-row { grid-template-columns: repeat(3, 1fr); } }
    @media (max-width: 600px) { .tabs-row { grid-template-columns: repeat(2, 1fr); } }

    .tab-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      padding: 10px 12px;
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
    .ki-purple { background: #F3E8FF; color: #7C3AED; }
    .ki-amber { background: #FEF3C7; color: #D97706; }

    .kpi-lbl { font-size: 11px; font-weight: 600; color: var(--text-muted); }
    .kpi-val-row { display: flex; align-items: baseline; gap: 6px; margin-top: 2px; }
    .kpi-val { font-size: 20px; font-weight: 800; color: var(--text-main); line-height: 1.15; }
    .kpi-delta { font-size: 10.5px; font-weight: 800; color: #16A34A; background: #DCFCE7; padding: 1px 6px; border-radius: 999px; }

    /* Grids */
    .grid-mid-3 {
      display: grid;
      grid-template-columns: 1.35fr 0.95fr 0.8fr;
      gap: 14px;
      align-items: stretch;
    }
    .grid-bot-3 {
      display: grid;
      grid-template-columns: 1.15fr 1.1fr 0.9fr;
      gap: 14px;
      align-items: stretch;
    }
    @media (max-width: 1200px) {
      .grid-mid-3, .grid-bot-3 { grid-template-columns: 1fr; }
    }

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
      gap: 8px;
      margin-bottom: 12px;
      flex-wrap: wrap;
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

    .head-link {
      font-size: 12px;
      font-weight: 700;
      color: var(--primary);
      text-decoration: none;
    }

    .chart-box-180 { height: 182px; position: relative; }

    /* Donut */
    .type-layout { display: flex; align-items: center; gap: 14px; }
    .donut-wrap { position: relative; width: 120px; height: 120px; flex-shrink: 0; }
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
    .donut-center span { font-size: 10px; color: var(--text-muted); font-weight: 600; }

    .type-legend { flex: 1; display: flex; flex-direction: column; gap: 8px; }
    .leg-row { display: flex; align-items: center; justify-content: space-between; font-size: 11.5px; }
    .leg-lbl { display: flex; align-items: center; gap: 7px; font-weight: 600; }
    .leg-dot { width: 8px; height: 8px; border-radius: 50%; }
    .leg-val { font-weight: 800; }

    /* Quick Actions */
    .qa-stack { display: flex; flex-direction: column; gap: 8px; }
    .qa-btn {
      width: 100%;
      padding: 9.5px 12px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FAFBFD;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 9px;
      transition: all 0.14s;
    }
    .qa-btn:hover { background: #EFF6FF; border-color: #93C5FD; color: var(--primary); }
    .qa-btn.primary {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }
    .qa-btn.primary:hover { background: var(--primary-hover); color: #FFFFFF; }

    /* Lists */
    .comm-list { display: flex; flex-direction: column; gap: 9px; }
    .comm-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border-light);
    }
    .comm-row:last-child { border-bottom: none; padding-bottom: 0; }
    .cr-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
    .cr-ico {
      width: 32px;
      height: 32px;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      flex-shrink: 0;
    }
    .cr-title { font-size: 12px; font-weight: 700; color: var(--text-main); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .cr-sub { font-size: 10.5px; color: var(--text-muted); }

    .st-pill {
      padding: 2.5px 9px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
      white-space: nowrap;
      flex-shrink: 0;
    }
    .st-sent { background: #DCFCE7; color: #15803D; }
    .st-read { background: #DBEAFE; color: #1D4ED8; }
    .st-sched { background: #EFF6FF; color: #1D4ED8; border: 1px solid #BFDBFE; }

    .date-chip {
      width: 38px;
      height: 38px;
      border-radius: 9px;
      background: #F1F5F9;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      line-height: 1.05;
      flex-shrink: 0;
    }
    .date-chip span { font-size: 9px; font-weight: 700; color: var(--text-muted); }
    .date-chip strong { font-size: 13px; font-weight: 800; color: var(--text-main); }

    /* Insights */
    .ins-list { display: flex; flex-direction: column; gap: 14px; }
    .ins-top { display: flex; align-items: center; justify-content: space-between; font-size: 12px; margin-bottom: 5px; }
    .ins-lbl { display: flex; align-items: center; gap: 8px; font-weight: 700; }
    .bar-track { width: 100%; height: 8px; border-radius: 999px; background: #E2E8F0; overflow: hidden; }
    .bar-fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #16A34A, #22C55E); }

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
      gap: 12px;
    }
    .modal-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border-light); padding-bottom: 10px; }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .f-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field select, .m-field textarea {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
      font-family: inherit;
    }
    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 16px;
      border: none;
      border-radius: 10px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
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
          <input type="text" id="topSearchInput" placeholder="Search students, batches, courses, messages..." onkeyup="onSearch(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('3 upcoming scheduled communications')" title="Notifications">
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
        <a href="admin-communications.html">Communications</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Overview</span>
      </div>

      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-bullhorn"></i>
        </div>
        <div class="page-title-text">
          <h1>Communications Overview</h1>
          <p>Manage and track all your communication with students, batches and courses.</p>
        </div>
      </div>

      <!-- 6 TABS -->
      <div class="tabs-row">
        <button class="tab-btn active" onclick="filterByType('All', this)"><i class="fa-solid fa-table-cells-large"></i> Overview</button>
        <button class="tab-btn" onclick="filterByType('Message', this)"><i class="fa-regular fa-comment-dots"></i> Messages</button>
        <button class="tab-btn" onclick="window.location.href='admin-broadcast.html'"><i class="fa-solid fa-bullhorn"></i> Announcements</button>
        <button class="tab-btn" onclick="window.location.href='admin-campaigns.html'"><i class="fa-regular fa-envelope"></i> Email Campaigns</button>
        <button class="tab-btn" onclick="filterByType('Notification', this)"><i class="fa-regular fa-bell"></i> Notifications</button>
        <button class="tab-btn" onclick="window.location.href='admin-communication-templates.html'"><i class="fa-solid fa-layer-group"></i> Templates</button>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid-6">
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-paper-plane"></i></div>
          <div>
            <div class="kpi-lbl">Total Communications</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kTotal">1,248</div><span class="kpi-delta" id="kTotalD">^ +12%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-regular fa-envelope"></i></div>
          <div>
            <div class="kpi-lbl">Messages</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kMsg">642</div><span class="kpi-delta" id="kMsgD">^ +8%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-bullhorn"></i></div>
          <div>
            <div class="kpi-lbl">Announcements</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kAnn">86</div><span class="kpi-delta" id="kAnnD">^ +15%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-purple"><i class="fa-solid fa-envelope-open-text"></i></div>
          <div>
            <div class="kpi-lbl">Emails Sent</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kEmail">420</div><span class="kpi-delta" id="kEmailD">^ +18%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-amber"><i class="fa-regular fa-bell"></i></div>
          <div>
            <div class="kpi-lbl">Notifications</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kNotif">100</div><span class="kpi-delta" id="kNotifD">^ +6%</span></div>
          </div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon-box ki-blue"><i class="fa-solid fa-users"></i></div>
          <div>
            <div class="kpi-lbl">Total Reach</div>
            <div class="kpi-val-row"><div class="kpi-val" id="kReach">286</div><span style="font-size:11px;color:var(--text-muted);font-weight:600;">Students</span></div>
          </div>
        </div>
      </div>

      <!-- MIDDLE 3-COL -->
      <div class="grid-mid-3">
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-users-viewfinder"></i> Communication Activity</div>
          </div>
          <div class="chart-box-180">
            <canvas id="commActivityChart"></canvas>
          </div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-shield-halved"></i> Communication by Type</div>
          </div>
          <div class="type-layout">
            <div class="donut-wrap">
              <canvas id="commTypeDonut"></canvas>
              <div class="donut-center">
                <strong id="donutTotal">1,248</strong>
                <span>Total</span>
              </div>
            </div>
            <div class="type-legend" id="typeLegendBox"></div>
          </div>
        </div>

        <div class="panel-card">
          <div class="card-head" style="margin-bottom:10px;">
            <div class="card-title"><i class="fa-solid fa-bolt"></i> Quick Actions</div>
          </div>
          <div class="qa-stack">
            <button class="qa-btn primary" onclick="openComposeModal('Message')"><i class="fa-regular fa-comment-dots"></i> Send Message</button>
            <button class="qa-btn" onclick="openComposeModal('Announcement')"><i class="fa-solid fa-bullhorn" style="color:var(--primary);"></i> Create Announcement</button>
            <button class="qa-btn" onclick="openComposeModal('Email Campaign')"><i class="fa-regular fa-envelope" style="color:var(--primary);"></i> Send Email Campaign</button>
            <button class="qa-btn" onclick="openComposeModal('Notification')"><i class="fa-regular fa-bell" style="color:var(--primary);"></i> Send Notification</button>
            <button class="qa-btn" onclick="window.location.href='admin-communication-templates.html'"><i class="fa-solid fa-layer-group" style="color:var(--primary);"></i> Manage Templates</button>
          </div>
        </div>
      </div>

      <!-- BOTTOM 3-COL -->
      <div class="grid-bot-3">
        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-regular fa-comment-dots"></i> Recent Communications</div>
            <a href="admin-communication-logs.html" class="head-link">View All &rarr;</a>
          </div>
          <div class="comm-list" id="recentListBox"></div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-regular fa-calendar"></i> Upcoming Scheduled Communications</div>
            <a href="admin-automations.html" class="head-link">View All &rarr;</a>
          </div>
          <div class="comm-list" id="scheduledListBox"></div>
        </div>

        <div class="panel-card">
          <div class="card-head">
            <div class="card-title"><i class="fa-solid fa-chart-simple"></i> Communication Insights</div>
          </div>
          <div class="ins-list">
            <div>
              <div class="ins-top">
                <span class="ins-lbl"><i class="fa-solid fa-users" style="color:#2563EB;"></i> Open Rate (Emails)</span>
                <strong id="insEmail">78%</strong>
              </div>
              <div class="bar-track"><div class="bar-fill" id="barEmail" style="width:78%;"></div></div>
            </div>
            <div>
              <div class="ins-top">
                <span class="ins-lbl"><i class="fa-regular fa-comment-dots" style="color:#2563EB;"></i> Message Read Rate</span>
                <strong id="insMsg">92%</strong>
              </div>
              <div class="bar-track"><div class="bar-fill" id="barMsg" style="width:92%;"></div></div>
            </div>
            <div>
              <div class="ins-top">
                <span class="ins-lbl"><i class="fa-solid fa-bullhorn" style="color:#7C3AED;"></i> Announcement Reach</span>
                <strong id="insAnn">96%</strong>
              </div>
              <div class="bar-track"><div class="bar-fill" id="barAnn" style="width:96%;"></div></div>
            </div>
          </div>
        </div>
      </div>

    </div>
  </main>

  <!-- COMPOSE COMMUNICATION MODAL -->
  <div class="modal-backdrop" id="composeModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 id="composeTitle" style="font-size:16px;font-weight:800;">Send Communication</h3>
        <button class="modal-close" onclick="closeModal('composeModal')">&times;</button>
      </div>
      <div class="f-grid-2">
        <div class="m-field">
          <label>Channel Type</label>
          <select id="cType">
            <option value="Message">Message</option>
            <option value="Announcement">Announcement</option>
            <option value="Email">Email</option>
            <option value="Email Campaign">Email Campaign</option>
            <option value="Notification">Notification</option>
          </select>
        </div>
        <div class="m-field">
          <label>Delivery Mode</label>
          <select id="cMode">
            <option value="now">Send Immediately</option>
            <option value="scheduled">Schedule for Later</option>
          </select>
        </div>
      </div>
      <div class="m-field">
        <label>Target Audience / Batch</label>
        <input type="text" id="cAudience" value="All Students (DA-06, DS-04)">
      </div>
      <div class="m-field">
        <label>Subject / Title *</label>
        <input type="text" id="cTitle" placeholder="e.g., Live Class Reminder – Data Analytics">
      </div>
      <div class="m-field">
        <label>Message Body</label>
        <textarea rows="3" id="cBody" placeholder="Enter your message or announcement details..."></textarea>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:4px;">
        <button class="tab-btn" style="padding:8px 14px;" onclick="closeModal('composeModal')">Cancel</button>
        <button class="btn-primary" onclick="submitCompose()">Send Now</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let recentItems = [];
    let scheduledItems = [];
    let activeFilter = 'All';
    let searchTerm = '';
    let actChart = null;
    let typeDonut = null;

    function filterByType(type, btn) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      activeFilter = type;
      renderLists();
    }

    function onSearch(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderLists();
    }

    function iconForType(t) {
      if (t === 'Announcement') return { bg: '#F3E8FF', clr: '#7C3AED', ic: 'fa-bullhorn' };
      if (t === 'Email' || t === 'Email Campaign') return { bg: '#EFF6FF', clr: '#2563EB', ic: 'fa-envelope' };
      if (t === 'Notification') return { bg: '#FEF3C7', clr: '#D97706', ic: 'fa-bell' };
      return { bg: '#E0F2FE', clr: '#0284C7', ic: 'fa-comment-dots' };
    }

    function renderLists() {
      const recFiltered = recentItems.filter(r => {
        if (activeFilter !== 'All' && r.channelType !== activeFilter) return false;
        if (searchTerm && !`${r.title} ${r.channelType} ${r.audience}`.toLowerCase().includes(searchTerm)) return false;
        return true;
      });
      document.getElementById('recentListBox').innerHTML = recFiltered.slice(0, 5).map(r => {
        const meta = iconForType(r.channelType);
        const stCls = r.status === 'Read' ? 'st-read' : 'st-sent';
        return `
          <div class="comm-row">
            <div class="cr-left">
              <span class="cr-ico" style="background:${meta.bg};color:${meta.clr};"><i class="fa-solid ${meta.ic}"></i></span>
              <div style="min-width:0;">
                <div class="cr-title">${r.title}</div>
                <div class="cr-sub">${r.channelType} • ${r.timestampLabel}</div>
              </div>
            </div>
            <span class="st-pill ${stCls}">${r.status}</span>
          </div>
        `;
      }).join('') || '<div style="font-size:12px;color:var(--text-muted);padding:12px 0;">No matching recent communications.</div>';

      const schFiltered = scheduledItems.filter(s => {
        if (activeFilter !== 'All' && s.channelType !== activeFilter) return false;
        if (searchTerm && !`${s.title} ${s.channelType}`.toLowerCase().includes(searchTerm)) return false;
        return true;
      });
      document.getElementById('scheduledListBox').innerHTML = schFiltered.slice(0, 4).map(s => `
        <div class="comm-row">
          <div class="cr-left">
            <div class="date-chip"><span>${s.monthShort || 'Dec'}</span><strong>${s.dayNum || '17'}</strong></div>
            <div style="min-width:0;">
              <div class="cr-title">${s.title}</div>
              <div class="cr-sub">${s.channelType} • ${s.timestampLabel}</div>
            </div>
          </div>
          <span class="st-pill st-sched"><i class="fa-regular fa-clock"></i> ${s.status}</span>
        </div>
      `).join('') || '<div style="font-size:12px;color:var(--text-muted);padding:12px 0;">No scheduled communications matching filter.</div>';
    }

    function renderCharts(tr, tb, total) {
      const ctxA = document.getElementById('commActivityChart').getContext('2d');
      if (actChart) actChart.destroy();
      actChart = new Chart(ctxA, {
        type: 'line',
        data: {
          labels: tr.labels,
          datasets: [
            { label: 'Messages', data: tr.messages, borderColor: '#2563EB', backgroundColor: 'rgba(37, 99, 235, 0.1)', fill: true, tension: 0.3, pointRadius: 3, borderWidth: 2 },
            { label: 'Announcements', data: tr.announcements, borderColor: '#7C3AED', backgroundColor: '#7C3AED', tension: 0.3, pointRadius: 2.5, borderWidth: 2 },
            { label: 'Emails', data: tr.emails, borderColor: '#22C55E', backgroundColor: 'rgba(34, 197, 94, 0.08)', fill: true, tension: 0.3, pointRadius: 3, borderWidth: 2 },
            { label: 'Notifications', data: tr.notifications, borderColor: '#F59E0B', backgroundColor: '#F59E0B', tension: 0.3, pointRadius: 2.5, borderWidth: 2 }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: 'top', align: 'end', labels: { boxWidth: 8, usePointStyle: true, font: { size: 10, weight: '700' } } } },
          scales: {
            y: { beginAtZero: true, max: 120, ticks: { font: { size: 9.5 } }, grid: { color: '#F1F5F9' } },
            x: { ticks: { maxTicksLimit: 8, font: { size: 9.5 } }, grid: { display: false } }
          }
        }
      });

      const ctxD = document.getElementById('commTypeDonut').getContext('2d');
      if (typeDonut) typeDonut.destroy();
      typeDonut = new Chart(ctxD, {
        type: 'doughnut',
        data: {
          labels: tb.map(x => x.label),
          datasets: [{ data: tb.map(x => x.count), backgroundColor: tb.map(x => x.color), borderWidth: 0 }]
        },
        options: { responsive: true, maintainAspectRatio: false, cutout: '70%', plugins: { legend: { display: false } } }
      });
      document.getElementById('donutTotal').textContent = total.toLocaleString();
      document.getElementById('typeLegendBox').innerHTML = tb.map(x => `
        <div class="leg-row">
          <span class="leg-lbl"><span class="leg-dot" style="background:${x.color};"></span> ${x.label}</span>
          <span class="leg-val">${x.pct}%</span>
        </div>
      `).join('');
    }

    function openComposeModal(defaultType) {
      document.getElementById('composeTitle').textContent = defaultType === 'Announcement' ? 'Create Announcement' : `Send ${defaultType}`;
      document.getElementById('cType').value = defaultType || 'Message';
      document.getElementById('cTitle').value = '';
      document.getElementById('cBody').value = '';
      document.getElementById('composeModal').classList.add('open');
    }

    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function submitCompose() {
      const payload = {
        channelType: document.getElementById('cType').value,
        scheduleMode: document.getElementById('cMode').value,
        audience: document.getElementById('cAudience').value.trim(),
        title: document.getElementById('cTitle').value.trim(),
        body: document.getElementById('cBody').value.trim()
      };
      if (!payload.title) {
        showToast('Title / subject is required');
        return;
      }
      fetch('/api/admin/communications/overview/send', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          closeModal('composeModal');
          showToast(res.message);
          loadOverview();
        }
      });
    }

    function loadOverview() {
      fetch('/api/admin/communications/overview')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            recentItems = res.recent || [];
            scheduledItems = res.scheduled || [];
            const k = res.kpis;
            document.getElementById('kTotal').textContent = k.totalCommunications.toLocaleString();
            document.getElementById('kTotalD').textContent = `^ ${k.totalDelta}`;
            document.getElementById('kMsg').textContent = k.messages.toLocaleString();
            document.getElementById('kMsgD').textContent = `^ ${k.messagesDelta}`;
            document.getElementById('kAnn').textContent = k.announcements;
            document.getElementById('kAnnD').textContent = `^ ${k.announcementsDelta}`;
            document.getElementById('kEmail').textContent = k.emailsSent;
            document.getElementById('kEmailD').textContent = `^ ${k.emailsDelta}`;
            document.getElementById('kNotif').textContent = k.notifications;
            document.getElementById('kNotifD').textContent = `^ ${k.notificationsDelta}`;
            document.getElementById('kReach').textContent = k.totalReach;

            if (res.insights) {
              document.getElementById('insEmail').textContent = `${res.insights.emailOpenRate}%`;
              document.getElementById('barEmail').style.width = `${res.insights.emailOpenRate}%`;
              document.getElementById('insMsg').textContent = `${res.insights.messageReadRate}%`;
              document.getElementById('barMsg').style.width = `${res.insights.messageReadRate}%`;
              document.getElementById('insAnn').textContent = `${res.insights.announcementReach}%`;
              document.getElementById('barAnn').style.width = `${res.insights.announcementReach}%`;
            }

            renderCharts(res.activityTrend, res.typeBreakdown, k.totalCommunications);
            renderLists();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', loadOverview);
  </script>
</body>
</html>
"""

for fname in [
    'admin-communications.html',
    'admin-communications-overview.html',
    'communications-overview.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-communications.html and aliases successfully!")
