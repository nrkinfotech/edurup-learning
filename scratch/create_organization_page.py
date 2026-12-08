import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Organization | Settings & Access | Edurup Learning</title>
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
    .org-layout {
      display: grid;
      grid-template-columns: 220px 1fr;
      gap: 18px;
      align-items: start;
    }

    @media (max-width: 1080px) { .org-layout { grid-template-columns: 1fr; } }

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

    /* Right Workspace */
    .org-main {
      display: flex;
      flex-direction: column;
      gap: 15px;
      min-width: 0;
    }

    .top-split-2 {
      display: grid;
      grid-template-columns: 1.08fr 1fr;
      gap: 15px;
      align-items: start;
    }

    @media (max-width: 1180px) { .top-split-2 { grid-template-columns: 1fr; } }

    .right-stack {
      display: flex;
      flex-direction: column;
      gap: 15px;
    }

    .bottom-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 15px;
    }

    @media (max-width: 1180px) { .bottom-grid-3 { grid-template-columns: 1fr; } }

    .org-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: box-shadow 0.2s, border-color 0.2s;
    }

    .org-card.highlighted {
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

    .card-head h3 { font-size: 15px; font-weight: 800; color: var(--text-main); line-height: 1.25; }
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

    .f-input, .f-select, .f-textarea {
      width: 100%;
      padding: 8.5px 11px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
    }

    .f-textarea { resize: vertical; line-height: 1.45; min-height: 82px; font-weight: 500; }

    .input-icon-wrap { position: relative; }
    .input-icon-wrap i {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      font-size: 12.5px;
    }
    .input-icon-wrap input, .input-icon-wrap select { padding-left: 32px; }

    .char-counter {
      text-align: right;
      font-size: 10.5px;
      color: var(--text-muted);
      margin-top: 3px;
    }

    /* Branding & Logo Section */
    .logo-upload-row {
      display: grid;
      grid-template-columns: 1fr 112px;
      gap: 14px;
      margin-bottom: 14px;
    }

    @media (max-width: 560px) { .logo-upload-row { grid-template-columns: 1fr; } }

    .logo-box {
      position: relative;
      border: 1px solid var(--border);
      background: #FAFBFD;
      border-radius: 12px;
      padding: 16px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      min-height: 92px;
    }

    .favicon-box {
      position: relative;
      border: 1px solid var(--border);
      background: #FAFBFD;
      border-radius: 12px;
      padding: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 92px;
    }

    .edit-badge-btn {
      position: absolute;
      top: 7px;
      right: 7px;
      width: 26px;
      height: 26px;
      border-radius: 50%;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--primary);
      font-size: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      box-shadow: 0 2px 5px rgba(0, 0, 0, 0.06);
    }

    .brand-e-mark {
      width: 44px;
      height: 44px;
      border-radius: 10px;
      background: linear-gradient(135deg, #004F4E, #0B7A6E);
      color: #FFFFFF;
      font-size: 24px;
      font-weight: 800;
      font-style: italic;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 10px rgba(0, 79, 78, 0.25);
    }

    .brand-wordmark { line-height: 1.1; }
    .brand-wordmark strong { font-size: 19px; font-weight: 800; color: var(--text-main); display: block; }
    .brand-wordmark span { font-size: 15px; font-weight: 600; color: var(--text-main); }

    .asset-hint {
      font-size: 10.5px;
      color: var(--text-muted);
      margin-top: 5px;
      text-align: center;
    }

    /* Brand Colors */
    .colors-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
    }

    @media (max-width: 560px) { .colors-grid-3 { grid-template-columns: 1fr; } }

    .color-chip-box {
      border: 1px solid var(--border);
      border-radius: 9px;
      padding: 6px 9px;
      display: flex;
      align-items: center;
      gap: 8px;
      background: #FFFFFF;
    }

    .color-chip-box input[type="color"] {
      width: 24px;
      height: 24px;
      border: none;
      background: none;
      padding: 0;
      cursor: pointer;
      border-radius: 6px;
    }

    .color-chip-box span.hex {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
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
          <input type="text" id="topSearchInput" placeholder="Search settings, organization, preferences..." onkeyup="filterOrgCards(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('Organization profile is complete and verified')" title="Notifications">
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
        <a href="admin-organization.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Organization</span>
      </div>

      <!-- HEADER BAR -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-building"></i>
          </div>
          <div class="page-title-text">
            <h1>Organization</h1>
            <p>Manage your institute details, branding, contact information and business settings.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="saveOrganization()">
          <i class="fa-regular fa-floppy-disk"></i> Save Changes
        </button>
      </div>

      <!-- WORKSPACE -->
      <div class="org-layout">

        <!-- LEFT MENU -->
        <div class="sec-nav-card">
          <button class="sec-nav-btn active" onclick="focusSection(this, 'cardProfile')"><i class="fa-regular fa-building"></i> Organization Profile</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardBranding')"><i class="fa-regular fa-image"></i> Branding & Logo</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardContact')"><i class="fa-solid fa-phone"></i> Contact Information</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardAddresses')"><i class="fa-solid fa-location-dot"></i> Addresses & Locations</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardLegal')"><i class="fa-regular fa-file-lines"></i> Business & Legal</button>
          <button class="sec-nav-btn" onclick="focusSection(this, 'cardOperational')"><i class="fa-solid fa-gear"></i> Operational Settings</button>
        </div>

        <!-- RIGHT AREA -->
        <div class="org-main">

          <!-- TOP 2-COL SPLIT -->
          <div class="top-split-2">

            <!-- LEFT: ORGANIZATION PROFILE -->
            <div class="org-card" id="cardProfile" data-keywords="organization profile cin gst website timezone about">
              <div class="card-head">
                <div class="card-head-icon"><i class="fa-regular fa-building"></i></div>
                <div>
                  <h3>Organization Profile</h3>
                  <p>Basic details about your organization.</p>
                </div>
              </div>

              <div class="f-group">
                <label>Organization Name <span class="req">*</span></label>
                <input type="text" class="f-input" id="oOrgName" value="Edurup Online Pvt Ltd">
              </div>

              <div class="f-group">
                <label>Brand Name (Display Name) <span class="req">*</span></label>
                <input type="text" class="f-input" id="oBrandName" value="Edurup Learning">
              </div>

              <div class="f-group">
                <label>Organization Type <span class="req">*</span></label>
                <select class="f-select" id="oOrgType">
                  <option value="EdTech / Training Institute">EdTech / Training Institute</option>
                  <option value="University / College">University / College</option>
                  <option value="Corporate Academy">Corporate Academy</option>
                </select>
              </div>

              <div class="f-grid-2">
                <div class="f-group">
                  <label>Registration Number (CIN)</label>
                  <input type="text" class="f-input" id="oCin" value="U80301KA2025PTC198765">
                </div>
                <div class="f-group">
                  <label>GST Number</label>
                  <input type="text" class="f-input" id="oGst" value="29AAECE1234F1ZP">
                </div>
              </div>

              <div class="f-grid-2">
                <div class="f-group">
                  <label>Established Year</label>
                  <div class="input-icon-wrap">
                    <i class="fa-regular fa-calendar"></i>
                    <select class="f-select" id="oEstYear">
                      <option value="2026">2026</option>
                      <option value="2025" selected>2025</option>
                      <option value="2024">2024</option>
                      <option value="2023">2023</option>
                    </select>
                  </div>
                </div>
                <div class="f-group">
                  <label>Time Zone</label>
                  <select class="f-select" id="oTimezone">
                    <option value="(GMT+05:30) India (IST)">(GMT+05:30) India (IST)</option>
                    <option value="(UTC+00:00) UTC">(UTC+00:00) UTC</option>
                  </select>
                </div>
              </div>

              <div class="f-group">
                <label>Website</label>
                <div class="input-icon-wrap">
                  <i class="fa-solid fa-globe"></i>
                  <input type="url" class="f-input" id="oWebsite" value="https://eduruplearning.com">
                </div>
              </div>

              <div class="f-group" style="margin-bottom:0;">
                <label>About Organization</label>
                <textarea class="f-textarea" id="oAbout" maxlength="500" onkeyup="updateAboutCount()">Edurup Learning (Edurup Online Pvt Ltd) is an EdTech company providing industry-focused training, internships and placement support in Data Analytics, Data Science, Digital Marketing, Full Stack Development and more.</textarea>
                <div class="char-counter" id="aboutCountLabel">214 / 500</div>
              </div>
            </div>

            <!-- RIGHT STACK -->
            <div class="right-stack">

              <!-- Branding & Logo -->
              <div class="org-card" id="cardBranding" data-keywords="branding logo favicon primary secondary accent colors">
                <div class="card-head">
                  <div class="card-head-icon"><i class="fa-regular fa-image"></i></div>
                  <div>
                    <h3>Branding & Logo</h3>
                    <p>Upload your logo, favicon and brand assets.</p>
                  </div>
                </div>

                <div class="logo-upload-row">
                  <div>
                    <div class="logo-box">
                      <button type="button" class="edit-badge-btn" onclick="showToast('Logo asset picker ready (512x512 SVG/PNG)')"><i class="fa-solid fa-pen"></i></button>
                      <div class="brand-e-mark" id="logoMarkPreview">E</div>
                      <div class="brand-wordmark">
                        <strong>Edurup</strong>
                        <span>Learning</span>
                      </div>
                    </div>
                    <div class="asset-hint">Recommended: PNG or SVG, 512 × 512 px</div>
                  </div>

                  <div>
                    <div style="font-size:11px;font-weight:700;margin-bottom:4px;text-align:center;">Favicon</div>
                    <div class="favicon-box" style="min-height:74px;">
                      <button type="button" class="edit-badge-btn" onclick="showToast('Favicon picker ready (64x64 PNG)')"><i class="fa-solid fa-pen"></i></button>
                      <div class="brand-e-mark" id="faviconPreview" style="width:38px;height:38px;font-size:20px;">E</div>
                    </div>
                    <div class="asset-hint">64 × 64 px</div>
                  </div>
                </div>

                <div style="font-size:12px;font-weight:800;margin-bottom:8px;">Brand Colors</div>
                <div class="colors-grid-3">
                  <div>
                    <div style="font-size:11px;font-weight:600;color:var(--text-muted);margin-bottom:4px;">Primary Color</div>
                    <div class="color-chip-box">
                      <input type="color" id="cPrimary" value="#004F4E" oninput="syncColorHex('cPrimary', 'hexPrimary')">
                      <span class="hex" id="hexPrimary">#004F4E</span>
                    </div>
                  </div>
                  <div>
                    <div style="font-size:11px;font-weight:600;color:var(--text-muted);margin-bottom:4px;">Secondary Color</div>
                    <div class="color-chip-box">
                      <input type="color" id="cSecondary" value="#0B4F46" oninput="syncColorHex('cSecondary', 'hexSecondary')">
                      <span class="hex" id="hexSecondary">#0B4F46</span>
                    </div>
                  </div>
                  <div>
                    <div style="font-size:11px;font-weight:600;color:var(--text-muted);margin-bottom:4px;">Accent Color</div>
                    <div class="color-chip-box">
                      <input type="color" id="cAccent" value="#F59E0B" oninput="syncColorHex('cAccent', 'hexAccent')">
                      <span class="hex" id="hexAccent">#F59E0B</span>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Contact Information -->
              <div class="org-card" id="cardContact" data-keywords="contact official email phone whatsapp alternate">
                <div class="card-head">
                  <div class="card-head-icon"><i class="fa-solid fa-phone"></i></div>
                  <div>
                    <h3>Contact Information</h3>
                    <p>How learners and partners can reach you.</p>
                  </div>
                </div>

                <div class="f-group">
                  <label>Official Email <span class="req">*</span></label>
                  <div class="input-icon-wrap">
                    <i class="fa-regular fa-envelope"></i>
                    <input type="email" class="f-input" id="oEmail" value="support@eduruplearning.com">
                  </div>
                </div>

                <div class="f-group">
                  <label>Phone / WhatsApp <span class="req">*</span></label>
                  <div class="input-icon-wrap">
                    <i class="fa-solid fa-phone"></i>
                    <input type="text" class="f-input" id="oPhoneWa" value="+91 87925 88387">
                  </div>
                </div>

                <div class="f-group" style="margin-bottom:0;">
                  <label>Alternate Phone</label>
                  <div class="input-icon-wrap">
                    <i class="fa-solid fa-phone"></i>
                    <input type="text" class="f-input" id="oAltPhone" value="+91 80885 44221">
                  </div>
                </div>
              </div>

            </div>
          </div>

          <!-- BOTTOM EXTRA DETAILS CARDS -->
          <div class="bottom-grid-3">
            <div class="org-card" id="cardAddresses" data-keywords="addresses locations headquarters city state">
              <div class="card-head">
                <div class="card-head-icon"><i class="fa-solid fa-location-dot"></i></div>
                <div>
                  <h3>Addresses & Locations</h3>
                  <p>Primary registered campus & office</p>
                </div>
              </div>
              <div class="f-group">
                <label>Headquarters Address</label>
                <input type="text" class="f-input" id="oAddress" value="HSR Layout Sector 2, Bengaluru, Karnataka 560102">
              </div>
              <div class="f-group" style="margin-bottom:0;">
                <label>City / State / Country</label>
                <input type="text" class="f-input" id="oCity" value="Bengaluru, Karnataka, India">
              </div>
            </div>

            <div class="org-card" id="cardLegal" data-keywords="business legal pan invoice prefix compliance">
              <div class="card-head">
                <div class="card-head-icon"><i class="fa-regular fa-file-lines"></i></div>
                <div>
                  <h3>Business & Legal</h3>
                  <p>Tax & billing identifiers</p>
                </div>
              </div>
              <div class="f-group">
                <label>Company PAN</label>
                <input type="text" class="f-input" id="oPan" value="AAECE1234F">
              </div>
              <div class="f-group" style="margin-bottom:0;">
                <label>Invoice Prefix</label>
                <input type="text" class="f-input" id="oInvPrefix" value="INV-EDU-2026">
              </div>
            </div>

            <div class="org-card" id="cardOperational" data-keywords="operational working days support hours">
              <div class="card-head">
                <div class="card-head-icon"><i class="fa-solid fa-gear"></i></div>
                <div>
                  <h3>Operational Settings</h3>
                  <p>Support hours & schedule</p>
                </div>
              </div>
              <div class="f-group">
                <label>Working Days</label>
                <input type="text" class="f-input" id="oWorkDays" value="Monday – Saturday">
              </div>
              <div class="f-group" style="margin-bottom:0;">
                <label>Support Hours</label>
                <input type="text" class="f-input" id="oHours" value="09:30 AM – 07:30 PM IST">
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
      document.querySelectorAll('.org-card').forEach(c => c.classList.remove('highlighted'));
      const el = document.getElementById(targetId);
      if (el) {
        el.classList.add('highlighted');
        el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    }

    function filterOrgCards(q) {
      const term = (q || '').trim().toLowerCase();
      document.querySelectorAll('.org-card').forEach(c => {
        const hay = (c.getAttribute('data-keywords') || '') + ' ' + c.textContent.toLowerCase();
        c.style.display = !term || hay.includes(term) ? '' : 'none';
      });
    }

    function updateAboutCount() {
      const len = document.getElementById('oAbout').value.length;
      document.getElementById('aboutCountLabel').textContent = `${len} / 500`;
    }

    function syncColorHex(inputId, labelId) {
      const hex = document.getElementById(inputId).value.toUpperCase();
      document.getElementById(labelId).textContent = hex;
      if (inputId === 'cPrimary' || inputId === 'cSecondary') {
        const c1 = document.getElementById('cPrimary').value;
        const c2 = document.getElementById('cSecondary').value;
        document.getElementById('logoMarkPreview').style.background = `linear-gradient(135deg, ${c1}, ${c2})`;
        document.getElementById('faviconPreview').style.background = `linear-gradient(135deg, ${c1}, ${c2})`;
      }
    }

    function applySettings(s) {
      if (s.profile) {
        document.getElementById('oOrgName').value = s.profile.organizationName || 'Edurup Online Pvt Ltd';
        document.getElementById('oBrandName').value = s.profile.brandName || 'Edurup Learning';
        document.getElementById('oOrgType').value = s.profile.organizationType || 'EdTech / Training Institute';
        document.getElementById('oCin').value = s.profile.cinNumber || 'U80301KA2025PTC198765';
        document.getElementById('oGst').value = s.profile.gstNumber || '29AAECE1234F1ZP';
        document.getElementById('oEstYear').value = s.profile.establishedYear || '2025';
        document.getElementById('oTimezone').value = s.profile.timezone || '(GMT+05:30) India (IST)';
        document.getElementById('oWebsite').value = s.profile.website || 'https://eduruplearning.com';
        document.getElementById('oAbout').value = s.profile.about || '';
        updateAboutCount();
      }
      if (s.branding) {
        document.getElementById('cPrimary').value = s.branding.primaryColor || '#004F4E';
        document.getElementById('cSecondary').value = s.branding.secondaryColor || '#0B4F46';
        document.getElementById('cAccent').value = s.branding.accentColor || '#F59E0B';
        syncColorHex('cPrimary', 'hexPrimary');
        syncColorHex('cSecondary', 'hexSecondary');
        syncColorHex('cAccent', 'hexAccent');
      }
      if (s.contact) {
        document.getElementById('oEmail').value = s.contact.officialEmail || 'support@eduruplearning.com';
        document.getElementById('oPhoneWa').value = s.contact.phoneWhatsapp || '+91 87925 88387';
        document.getElementById('oAltPhone').value = s.contact.alternatePhone || '+91 80885 44221';
      }
      if (s.addresses) {
        document.getElementById('oAddress').value = s.addresses.headquarters || '';
        document.getElementById('oCity').value = s.addresses.cityStateCountry || '';
      }
      if (s.legal) {
        document.getElementById('oPan').value = s.legal.panNumber || '';
        document.getElementById('oInvPrefix').value = s.legal.invoicePrefix || '';
      }
      if (s.operational) {
        document.getElementById('oWorkDays').value = s.operational.workingDays || '';
        document.getElementById('oHours').value = s.operational.supportHours || '';
      }
    }

    function saveOrganization() {
      const payload = {
        profile: {
          organizationName: document.getElementById('oOrgName').value.trim(),
          brandName: document.getElementById('oBrandName').value.trim(),
          organizationType: document.getElementById('oOrgType').value,
          cinNumber: document.getElementById('oCin').value.trim(),
          gstNumber: document.getElementById('oGst').value.trim(),
          establishedYear: document.getElementById('oEstYear').value,
          timezone: document.getElementById('oTimezone').value,
          website: document.getElementById('oWebsite').value.trim(),
          about: document.getElementById('oAbout').value.trim()
        },
        branding: {
          primaryColor: document.getElementById('cPrimary').value.toUpperCase(),
          secondaryColor: document.getElementById('cSecondary').value.toUpperCase(),
          accentColor: document.getElementById('cAccent').value.toUpperCase()
        },
        contact: {
          officialEmail: document.getElementById('oEmail').value.trim(),
          phoneWhatsapp: document.getElementById('oPhoneWa').value.trim(),
          alternatePhone: document.getElementById('oAltPhone').value.trim()
        },
        addresses: {
          headquarters: document.getElementById('oAddress').value.trim(),
          cityStateCountry: document.getElementById('oCity').value.trim()
        },
        legal: {
          panNumber: document.getElementById('oPan').value.trim(),
          invoicePrefix: document.getElementById('oInvPrefix').value.trim()
        },
        operational: {
          workingDays: document.getElementById('oWorkDays').value.trim(),
          supportHours: document.getElementById('oHours').value.trim()
        }
      };

      fetch('/api/admin/settings/organization', {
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
      updateAboutCount();
      fetch('/api/admin/settings/organization')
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
    'admin-organization.html',
    'admin-settings-organization.html',
    'settings-organization.html',
    'organization.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-organization.html and aliases successfully!")
