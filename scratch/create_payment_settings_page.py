import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Payment Settings | Finance | Edurup Learning</title>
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
      gap: 16px;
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

    .page-title-box {
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }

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

    .page-title-text h1 {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }

    .page-title-text p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    /* ---------------- SUB-NAV 6 TABS ---------------- */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 10px;
    }

    @media (max-width: 1100px) {
      .subnav-tabs { grid-template-columns: repeat(3, 1fr); }
    }

    @media (max-width: 600px) {
      .subnav-tabs { grid-template-columns: repeat(2, 1fr); }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      transition: all 0.2s ease;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- ROW 1: GATEWAYS + METHODS ---------------- */
    .top-grid-2 {
      display: grid;
      grid-template-columns: 1.9fr 1fr;
      gap: 16px;
      align-items: stretch;
    }

    @media (max-width: 1180px) {
      .top-grid-2 { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      display: flex;
      flex-direction: column;
    }

    .card-header-flex {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    .card-head-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .card-head-title i { color: var(--primary); }
    .card-head-sub {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 3px;
    }

    /* Mode Switch Pills */
    .mode-switch-group {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .mode-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 5px 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #F8FAFC;
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-muted);
      cursor: pointer;
    }

    .mode-pill.active-live {
      background: #ECFDF5;
      border-color: #BBF7D0;
      color: #15803D;
    }

    /* Toggle Switch Component */
    .switch-btn {
      position: relative;
      width: 40px;
      height: 22px;
      background: #CBD5E1;
      border-radius: 99px;
      border: none;
      cursor: pointer;
      transition: background 0.2s;
      flex-shrink: 0;
    }

    .switch-btn::after {
      content: '';
      position: absolute;
      top: 3px;
      left: 3px;
      width: 16px;
      height: 16px;
      background: #FFFFFF;
      border-radius: 50%;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
      transition: transform 0.2s;
    }

    .switch-btn.on {
      background: #16A34A;
    }

    .switch-btn.on::after {
      transform: translateX(18px);
    }

    /* Gateways List */
    .gateways-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .gateway-row {
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      background: #FFFFFF;
      transition: border-color 0.2s;
    }

    .gateway-row:hover {
      border-color: #CBD5E1;
    }

    .gw-left {
      display: flex;
      align-items: center;
      gap: 14px;
      min-width: 0;
    }

    .gw-logo-box {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      font-weight: 800;
      flex-shrink: 0;
    }

    .gw-razorpay { background: #EFF6FF; color: #1D4ED8; }
    .gw-cashfree { background: #ECFDF5; color: #15803D; }
    .gw-stripe { background: #635BFF; color: #FFFFFF; }
    .gw-manual { background: #F1F5F9; color: #334155; }

    .gw-title-row {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .gw-name {
      font-size: 14px;
      font-weight: 700;
      color: var(--text-main);
    }

    .gw-badge {
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 700;
    }

    .gw-badge.active { background: #DCFCE7; color: #15803D; }
    .gw-badge.inactive { background: #F1F5F9; color: #64748B; }

    .gw-desc {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .gw-actions {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-shrink: 0;
    }

    .btn-configure {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-configure:hover { background: #F8FAFC; }

    .btn-dots {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 14px;
    }

    /* Accepted Payment Methods List */
    .methods-list {
      display: flex;
      flex-direction: column;
      gap: 11px;
      margin-top: 4px;
    }

    .method-row {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12.5px;
      cursor: pointer;
      padding: 5px 4px;
      border-radius: 8px;
      transition: background 0.15s;
    }

    .method-row:hover { background: #F8FAFC; }

    .method-row input[type="checkbox"] {
      width: 17px;
      height: 17px;
      accent-color: var(--primary);
      cursor: pointer;
      flex-shrink: 0;
    }

    .method-icon {
      width: 28px;
      height: 22px;
      border-radius: 5px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      flex-shrink: 0;
    }

    .method-text strong {
      color: var(--text-main);
      font-weight: 700;
    }

    .method-text span {
      color: var(--text-muted);
      font-size: 11.5px;
      margin-left: 3px;
    }

    /* ---------------- ROW 2: 3 EQUAL SETTINGS CARDS ---------------- */
    .bottom-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
    }

    @media (max-width: 1180px) {
      .bottom-grid-3 { grid-template-columns: 1fr; }
    }

    .default-form {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .field-grp {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .field-grp label {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .field-grp label span.req { color: #EF4444; }
    .field-grp label i { color: var(--text-sub); font-size: 11px; }

    .field-input {
      width: 100%;
      padding: 8px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
    }

    .field-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    /* Plan Settings Toggles */
    .plan-toggles-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .plan-toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .plan-toggle-text h4 {
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
    }

    .plan-toggle-text p {
      font-size: 11px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    /* Payment Summary Card */
    .summary-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .summary-row-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 12px;
      border-radius: 10px;
      background: #FAFBFD;
      border: 1px solid var(--border-light);
      font-size: 12.5px;
    }

    .sri-left {
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 600;
      color: var(--text-main);
    }

    .sri-icon {
      width: 26px;
      height: 26px;
      border-radius: 7px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
    }

    .sri-val {
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
    }

    /* ---------------- MODAL ---------------- */
    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.5);
      backdrop-filter: blur(4px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      padding: 20px;
    }

    .modal-overlay.open { display: flex; }

    .modal-dialog {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 480px;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      overflow: hidden;
    }

    .modal-head {
      padding: 16px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-head h3 { font-size: 15.5px; font-weight: 700; }
    .btn-modal-close { background: none; border: none; font-size: 17px; color: var(--text-muted); cursor: pointer; }
    .modal-body { padding: 18px 20px; display: flex; flex-direction: column; gap: 12px; }
    .modal-footer { padding: 14px 20px; border-top: 1px solid var(--border); display: flex; justify-content: flex-end; gap: 10px; }
    .btn-primary {
      padding: 9px 16px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      border-radius: 8px;
      border: none;
      cursor: pointer;
    }
    .btn-outline {
      padding: 9px 15px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      border-radius: 8px;
      border: 1px solid var(--border);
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
          <input type="text" placeholder="Search students, payments, settings..." onkeyup="showToast('Searching payment preferences...')">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Live Payment Mode active with 3 enabled gateways')" title="Notifications">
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
        <a href="admin-finance.html">Finance</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Payment Settings</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-title-box">
        <div class="page-icon-badge">
          <i class="fa-solid fa-gear"></i>
        </div>
        <div class="page-title-text">
          <h1>Payment Settings</h1>
          <p>Configure payment gateways, installment plans, taxes, invoices and payment preferences.</p>
        </div>
      </div>

      <!-- 6 SUB-NAV TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="setTabActive(this, 'Payment Gateways')">
          <i class="fa-regular fa-credit-card"></i> Payment Gateways
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Payment Plans')">
          <i class="fa-solid fa-layer-group"></i> Payment Plans
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Installment Rules')">
          <i class="fa-regular fa-calendar-check"></i> Installment Rules
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Taxes & Charges')">
          <i class="fa-solid fa-percent"></i> Taxes & Charges
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Receipts & Invoices')">
          <i class="fa-regular fa-file-lines"></i> Receipts & Invoices
        </button>
        <button class="subnav-tab" onclick="setTabActive(this, 'Notifications')">
          <i class="fa-regular fa-bell"></i> Notifications
        </button>
      </div>

      <!-- ROW 1: PAYMENT GATEWAYS + ACCEPTED PAYMENT METHODS -->
      <div class="top-grid-2">

        <!-- Left Card: Payment Gateways -->
        <div class="panel-card">
          <div class="card-header-flex">
            <div>
              <div class="card-head-title">
                <i class="fa-solid fa-wallet"></i> Payment Gateways
              </div>
              <div class="card-head-sub">Enable and manage payment gateways to collect course fees, installments and other payments.</div>
            </div>

            <div class="mode-switch-group">
              <div class="mode-pill" id="pillTestMode" onclick="setEnvironmentMode('test')">
                <span>Test Mode</span>
                <button type="button" class="switch-btn" id="swTestMode"></button>
              </div>
              <div class="mode-pill active-live" id="pillLiveMode" onclick="setEnvironmentMode('live')">
                <span>Live Mode</span>
                <button type="button" class="switch-btn on" id="swLiveMode"></button>
              </div>
            </div>
          </div>

          <div class="gateways-list" id="gatewaysContainer">
            <!-- Populated by JS / API -->
          </div>
        </div>

        <!-- Right Card: Accepted Payment Methods -->
        <div class="panel-card">
          <div class="card-header-flex" style="margin-bottom:10px;">
            <div>
              <div class="card-head-title">
                <i class="fa-regular fa-credit-card"></i> Accepted Payment Methods
              </div>
              <div class="card-head-sub">Enable the payment methods you want to offer to students.</div>
            </div>
          </div>

          <div class="methods-list" id="methodsContainer">
            <!-- Populated by JS / API -->
          </div>
        </div>

      </div>

      <!-- ROW 2: DEFAULT SETTINGS + PLAN SETTINGS + PAYMENT SUMMARY -->
      <div class="bottom-grid-3">

        <!-- Default Payment Settings -->
        <div class="panel-card">
          <div class="card-header-flex" style="margin-bottom:12px;">
            <div class="card-head-title">
              <i class="fa-solid fa-gear"></i> Default Payment Settings
            </div>
          </div>

          <div class="default-form">
            <div class="field-grp">
              <label>Default Currency <span class="req">*</span></label>
              <select class="field-input" id="defCurrency" onchange="saveDefaults()">
                <option value="INR – Indian Rupee (₹)">INR – Indian Rupee (₹)</option>
                <option value="USD – US Dollar ($)">USD – US Dollar ($)</option>
                <option value="EUR – Euro (€)">EUR – Euro (€)</option>
              </select>
            </div>

            <div class="field-grp">
              <label>Payment Capture <i class="fa-solid fa-circle-info"></i></label>
              <select class="field-input" id="defCapture" onchange="saveDefaults()">
                <option value="Automatic (Recommended)">Automatic (Recommended)</option>
                <option value="Manual Review">Manual Review</option>
              </select>
            </div>

            <div class="field-grp">
              <label>Payment Success Redirect URL</label>
              <input type="url" class="field-input" id="defSuccessUrl" value="https://eduruplearning.com/payment/success" onchange="saveDefaults()">
            </div>

            <div class="field-grp">
              <label>Payment Failure Redirect URL</label>
              <input type="url" class="field-input" id="defFailUrl" value="https://eduruplearning.com/payment/failed" onchange="saveDefaults()">
            </div>
          </div>
        </div>

        <!-- Payment Plan Settings -->
        <div class="panel-card">
          <div class="card-header-flex" style="margin-bottom:14px;">
            <div class="card-head-title">
              <i class="fa-solid fa-layer-group"></i> Payment Plan Settings
            </div>
          </div>

          <div class="plan-toggles-list">
            <div class="plan-toggle-row">
              <div class="plan-toggle-text">
                <h4>Allow Full Payment</h4>
                <p>Let students pay the complete course fee at once.</p>
              </div>
              <button type="button" class="switch-btn on" id="swFullPayment" onclick="togglePlanSetting('allowFullPayment')"></button>
            </div>

            <div class="plan-toggle-row">
              <div class="plan-toggle-text">
                <h4>Allow Installments</h4>
                <p>Enable part payments (e.g., 2 installments of ₹20,000).</p>
              </div>
              <button type="button" class="switch-btn on" id="swInstallments" onclick="togglePlanSetting('allowInstallments')"></button>
            </div>

            <div class="plan-toggle-row">
              <div class="plan-toggle-text">
                <h4>Show Payment Plan on Course Page</h4>
                <p>Display available payment options to students.</p>
              </div>
              <button type="button" class="switch-btn on" id="swShowPlan" onclick="togglePlanSetting('showPlanOnCoursePage')"></button>
            </div>

            <div class="plan-toggle-row">
              <div class="plan-toggle-text">
                <h4>Allow Custom Amount</h4>
                <p>Let admin collect a custom amount (for adjustments, etc.).</p>
              </div>
              <button type="button" class="switch-btn" id="swCustomAmt" onclick="togglePlanSetting('allowCustomAmount')"></button>
            </div>
          </div>
        </div>

        <!-- Payment Summary -->
        <div class="panel-card">
          <div class="card-header-flex" style="margin-bottom:14px;">
            <div class="card-head-title">
              <i class="fa-solid fa-chart-simple"></i> Payment Summary
            </div>
          </div>

          <div class="summary-list">
            <div class="summary-row-item">
              <div class="sri-left">
                <div class="sri-icon" style="background:#DCFCE7;color:#16A34A;"><i class="fa-solid fa-circle-check"></i></div>
                <span>Active Gateways</span>
              </div>
              <span class="sri-val" id="sumActiveGateways">3</span>
            </div>

            <div class="summary-row-item">
              <div class="sri-left">
                <div class="sri-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-regular fa-credit-card"></i></div>
                <span>Accepted Methods</span>
              </div>
              <span class="sri-val" id="sumAcceptedMethods">5</span>
            </div>

            <div class="summary-row-item">
              <div class="sri-left">
                <div class="sri-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-solid fa-layer-group"></i></div>
                <span>Payment Plans</span>
              </div>
              <span class="sri-val" id="sumPaymentPlans">2</span>
            </div>

            <div class="summary-row-item">
              <div class="sri-left">
                <div class="sri-icon" style="background:#F1F5F9;color:#475569;"><i class="fa-regular fa-calendar"></i></div>
                <span>Installment Rules</span>
              </div>
              <span class="sri-val" id="sumInstallmentRules">1</span>
            </div>

            <div class="summary-row-item">
              <div class="sri-left">
                <div class="sri-icon" style="background:#DBEAFE;color:#2563EB;"><i class="fa-solid fa-percent"></i></div>
                <span>Tax / Additional Charges</span>
              </div>
              <span class="sri-val" id="sumTaxLabel">GST (18%)</span>
            </div>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= CONFIGURE GATEWAY MODAL ================= -->
  <div class="modal-overlay" id="modalConfigGateway" onclick="handleBackdrop(event, 'modalConfigGateway')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3 id="cfgModalTitle">Configure Gateway</h3>
        <button class="btn-modal-close" onclick="closeModal('modalConfigGateway')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <input type="hidden" id="cfgGwId">
        <div class="field-grp">
          <label>Public / Merchant Key ID</label>
          <input type="text" class="field-input" id="cfgKeyId" placeholder="rzp_live_...">
        </div>
        <div class="field-grp">
          <label>Secret Key</label>
          <input type="password" class="field-input" id="cfgSecret" placeholder="••••••••••••">
        </div>
        <div class="field-grp">
          <label>Webhook Callback URL</label>
          <input type="url" class="field-input" id="cfgWebhook">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalConfigGateway')">Cancel</button>
        <button class="btn-primary" onclick="saveGatewayConfig()">Save Credentials</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let currentSettings = null;

    const GATEWAY_STYLES = {
      razorpay: { cls: 'gw-razorpay', icon: '<i class="fa-solid fa-bolt"></i>' },
      cashfree: { cls: 'gw-cashfree', icon: '<i class="fa-solid fa-indian-rupee-sign"></i>' },
      stripe: { cls: 'gw-stripe', icon: 'S' },
      manual: { cls: 'gw-manual', icon: '<i class="fa-solid fa-building-columns"></i>' }
    };

    const METHOD_ICONS = {
      upi: { bg: '#F1F5F9', color: '#0F172A', html: '<span style="font-weight:800;font-size:9px;letter-spacing:-0.5px;">UPI</span>' },
      cards: { bg: '#DBEAFE', color: '#2563EB', html: '<i class="fa-regular fa-credit-card"></i>' },
      netbanking: { bg: '#E0F2FE', color: '#0284C7', html: '<i class="fa-solid fa-building-columns"></i>' },
      wallets: { bg: '#FEF3C7', color: '#D97706', html: '<i class="fa-solid fa-wallet"></i>' },
      emi: { bg: '#EDE9FE', color: '#7C3AED', html: '<i class="fa-regular fa-calendar"></i>' },
      intl: { bg: '#DBEAFE', color: '#2563EB', html: '<i class="fa-solid fa-globe"></i>' }
    };

    function renderSettings(settings) {
      if (!settings) return;
      currentSettings = settings;

      // Mode pills
      const isLive = settings.mode !== 'test';
      document.getElementById('swLiveMode').classList.toggle('on', isLive);
      document.getElementById('pillLiveMode').classList.toggle('active-live', isLive);
      document.getElementById('swTestMode').classList.toggle('on', !isLive);
      document.getElementById('pillTestMode').classList.toggle('active-live', !isLive);

      // Gateways
      const gwCont = document.getElementById('gatewaysContainer');
      gwCont.innerHTML = (settings.gateways || []).map(gw => {
        const st = GATEWAY_STYLES[gw.id] || GATEWAY_STYLES.manual;
        return `
          <div class="gateway-row">
            <div class="gw-left">
              <div class="gw-logo-box ${st.cls}">${st.icon}</div>
              <div>
                <div class="gw-title-row">
                  <span class="gw-name">${gw.name}</span>
                  <span class="gw-badge ${gw.enabled ? 'active' : 'inactive'}">${gw.enabled ? 'Active' : 'Inactive'}</span>
                </div>
                <div class="gw-desc">${gw.description}</div>
              </div>
            </div>

            <div class="gw-actions">
              <button type="button" class="switch-btn ${gw.enabled ? 'on' : ''}" onclick="toggleGateway('${gw.id}')"></button>
              <button type="button" class="btn-configure" onclick="openGatewayModal('${gw.id}')">
                <i class="fa-solid fa-gear"></i> Configure
              </button>
              <button type="button" class="btn-dots" onclick="showToast('${gw.name} webhook status: Healthy')">
                <i class="fa-solid fa-ellipsis"></i>
              </button>
            </div>
          </div>
        `;
      }).join('');

      // Accepted Payment Methods
      const methCont = document.getElementById('methodsContainer');
      methCont.innerHTML = (settings.acceptedMethods || []).map(m => {
        const ic = METHOD_ICONS[m.id] || METHOD_ICONS.cards;
        return `
          <label class="method-row">
            <input type="checkbox" ${m.enabled ? 'checked' : ''} onchange="toggleMethod('${m.id}', this.checked)">
            <div class="method-icon" style="background:${ic.bg};color:${ic.color};">${ic.html}</div>
            <div class="method-text">
              <strong>${m.name}</strong>
              <span>${m.subtext}</span>
            </div>
          </label>
        `;
      }).join('');

      // Defaults
      if (settings.defaults) {
        document.getElementById('defCurrency').value = settings.defaults.currency;
        document.getElementById('defCapture').value = settings.defaults.captureMode;
        document.getElementById('defSuccessUrl').value = settings.defaults.successRedirectUrl;
        document.getElementById('defFailUrl').value = settings.defaults.failureRedirectUrl;
      }

      // Plan Settings
      if (settings.planSettings) {
        document.getElementById('swFullPayment').classList.toggle('on', !!settings.planSettings.allowFullPayment);
        document.getElementById('swInstallments').classList.toggle('on', !!settings.planSettings.allowInstallments);
        document.getElementById('swShowPlan').classList.toggle('on', !!settings.planSettings.showPlanOnCoursePage);
        document.getElementById('swCustomAmt').classList.toggle('on', !!settings.planSettings.allowCustomAmount);
      }

      // Summary counts
      const activeGwCount = (settings.gateways || []).filter(g => g.enabled).length;
      const activeMethodsCount = (settings.acceptedMethods || []).filter(m => m.enabled).length;
      document.getElementById('sumActiveGateways').textContent = activeGwCount;
      document.getElementById('sumAcceptedMethods').textContent = activeMethodsCount;
      if (settings.summaryMeta) {
        document.getElementById('sumPaymentPlans').textContent = settings.summaryMeta.paymentPlansCount;
        document.getElementById('sumInstallmentRules').textContent = settings.summaryMeta.installmentRulesCount;
        document.getElementById('sumTaxLabel').textContent = settings.summaryMeta.taxLabel;
      }
    }

    function persistSettings(patch, toastMsg) {
      fetch('/api/admin/finance/payment-settings', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(patch)
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.settings) {
          renderSettings(res.settings);
          if (toastMsg) showToast(toastMsg);
        }
      });
    }

    function setEnvironmentMode(mode) {
      persistSettings({ mode }, `Switched payment environment to ${mode.toUpperCase()} mode`);
    }

    function toggleGateway(gwId) {
      if (!currentSettings) return;
      const updated = currentSettings.gateways.map(g => g.id === gwId ? { ...g, enabled: !g.enabled } : g);
      const target = updated.find(g => g.id === gwId);
      persistSettings({ gateways: updated }, `${target.name} ${target.enabled ? 'enabled' : 'disabled'}`);
    }

    function toggleMethod(methodId, checked) {
      if (!currentSettings) return;
      const updated = currentSettings.acceptedMethods.map(m => m.id === methodId ? { ...m, enabled: checked } : m);
      const target = updated.find(m => m.id === methodId);
      persistSettings({ acceptedMethods: updated }, `${target.name} ${checked ? 'enabled' : 'disabled'}`);
    }

    function saveDefaults() {
      persistSettings({
        defaults: {
          currency: document.getElementById('defCurrency').value,
          captureMode: document.getElementById('defCapture').value,
          successRedirectUrl: document.getElementById('defSuccessUrl').value,
          failureRedirectUrl: document.getElementById('defFailUrl').value
        }
      }, 'Default payment settings saved');
    }

    function togglePlanSetting(key) {
      if (!currentSettings) return;
      const newVal = !currentSettings.planSettings[key];
      persistSettings({ planSettings: { [key]: newVal } }, 'Payment plan preference updated');
    }

    function openGatewayModal(gwId) {
      if (!currentSettings) return;
      const gw = currentSettings.gateways.find(g => g.id === gwId);
      if (!gw) return;
      document.getElementById('cfgModalTitle').textContent = `Configure ${gw.name}`;
      document.getElementById('cfgGwId').value = gw.id;
      document.getElementById('cfgKeyId').value = gw.apiKey || '';
      document.getElementById('cfgSecret').value = gw.apiSecret || '';
      document.getElementById('cfgWebhook').value = gw.webhookUrl || '';
      document.getElementById('modalConfigGateway').classList.add('open');
    }

    function saveGatewayConfig() {
      const gwId = document.getElementById('cfgGwId').value;
      const updated = currentSettings.gateways.map(g => g.id === gwId ? {
        ...g,
        apiKey: document.getElementById('cfgKeyId').value,
        apiSecret: document.getElementById('cfgSecret').value,
        webhookUrl: document.getElementById('cfgWebhook').value
      } : g);
      closeModal('modalConfigGateway');
      persistSettings({ gateways: updated }, 'Gateway credentials updated');
    }

    function setTabActive(btn, label) {
      document.querySelectorAll('.subnav-tab').forEach(t => t.classList.remove('active'));
      btn.classList.add('active');
      showToast(`Viewing ${label} preferences`);
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.remove('open');
    }

    function handleBackdrop(e, id) {
      if (e.target.id === id) closeModal(id);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/finance/payment-settings')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.settings) {
            renderSettings(res.settings);
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-payment-settings.html',
    'admin-finance-settings.html',
    'admin-finance-payment-settings.html',
    'payment-settings.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-payment-settings.html and aliases successfully!")
