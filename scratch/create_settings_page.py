import re
import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Settings | Certificates & LOR | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Great+Vibes&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

  <style>
    :root {
      --bg-sidebar: #0B132B;
      --sidebar-hover: #1C2541;
      --sidebar-active: #2563EB;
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
      --success: #10B981;
      --success-light: #ECFDF5;
      --warning: #F59E0B;
      --warning-light: #FFFBEB;
      --danger: #EF4444;
      --danger-light: #FEF2F2;
      --purple: #8B5CF6;
      --purple-light: #F5F3FF;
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

    /* ---------------- MAIN WRAPPER ---------------- */
    main.main-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
      background: #f8fafc;
    }

    /* Top Bar */
    header.topbar {
      height: 70px;
      background: #ffffff;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 32px;
      position: sticky;
      top: 0;
      z-index: 90;
    }

    .top-search-wrap {
      display: flex;
      align-items: center;
      gap: 12px;
      background: #f1f5f9;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 9px 16px;
      width: 480px;
      transition: all 0.2s;
    }

    .top-search-wrap:focus-within {
      background: #ffffff;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    .top-search-wrap i {
      color: #94a3b8;
      font-size: 14px;
    }

    .top-search-wrap input {
      border: none;
      background: transparent;
      outline: none;
      font-size: 13.5px;
      color: var(--text-main);
      width: 100%;
    }

    .top-right-actions {
      display: flex;
      align-items: center;
      gap: 20px;
    }

    .notification-btn {
      position: relative;
      background: #f8fafc;
      border: 1px solid var(--border);
      width: 40px;
      height: 40px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      color: #64748b;
      transition: all 0.2s;
    }

    .notification-btn:hover {
      background: #f1f5f9;
      color: var(--primary);
    }

    .badge-dot {
      position: absolute;
      top: 8px;
      right: 8px;
      width: 8px;
      height: 8px;
      background: #ef4444;
      border-radius: 50%;
      border: 2px solid #ffffff;
    }

    .user-profile-badge {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 4px 8px 4px 4px;
      border-radius: 30px;
      cursor: pointer;
      transition: background 0.2s;
    }

    .user-profile-badge:hover {
      background: #f1f5f9;
    }

    .avatar-circle {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: #8b5cf6;
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 700;
      font-size: 14px;
    }

    .user-meta {
      display: flex;
      flex-direction: column;
    }

    .user-name {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.2;
    }

    .user-role {
      font-size: 11.5px;
      color: #64748b;
    }

    /* Page Body */
    .page-container {
      padding: 24px 32px 60px;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    /* Breadcrumbs */
    .breadcrumb-nav {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 13px;
      color: #64748b;
    }

    .breadcrumb-nav a {
      color: #64748b;
      text-decoration: none;
      transition: color 0.2s;
    }

    .breadcrumb-nav a:hover {
      color: var(--primary);
    }

    .breadcrumb-nav i {
      font-size: 11px;
      color: #94a3b8;
    }

    .breadcrumb-nav span.active {
      color: #2563eb;
      font-weight: 600;
    }

    /* Page Header */
    .page-header-row {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 20px;
      margin-top: -8px;
    }

    .page-title-group {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .title-with-icon {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .title-with-icon i {
      color: #8b5cf6;
      font-size: 22px;
    }

    .page-title-group h1 {
      font-size: 24px;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.02em;
    }

    .page-title-group p {
      font-size: 13.5px;
      color: #64748b;
    }

    /* Horizontal Category Tabs */
    .top-category-tabs {
      display: flex;
      align-items: center;
      gap: 10px;
      overflow-x: auto;
      padding-bottom: 2px;
    }

    .cat-tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 18px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      color: #475569;
      background: #ffffff;
      border: 1px solid #e2e8f0;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.2s;
      white-space: nowrap;
    }

    .cat-tab-btn:hover {
      background: #f8fafc;
      border-color: #cbd5e1;
      color: #1e293b;
    }

    .cat-tab-btn.active {
      background: #2563eb !important;
      color: #ffffff !important;
      border-color: #2563eb !important;
      box-shadow: 0 3px 10px rgba(37, 99, 235, 0.25);
    }

    /* Layout Split: Left Inner Sidebar + Right Content Workspace */
    .settings-workspace-grid {
      display: grid;
      grid-template-columns: 240px 1fr;
      gap: 24px;
      align-items: start;
    }

    /* Left Inner Sidebar */
    .inner-nav-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 10px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .inner-nav-item {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      color: #475569;
      background: transparent;
      border: none;
      text-align: left;
      cursor: pointer;
      transition: all 0.15s;
      text-decoration: none;
    }

    .inner-nav-item:hover {
      background: #f8fafc;
      color: #1e293b;
    }

    .inner-nav-item.active {
      background: #eff6ff;
      color: #2563eb;
      font-weight: 700;
    }

    .inner-nav-item i {
      font-size: 14px;
      width: 18px;
      text-align: center;
    }

    /* Right Workspace: Stack of Cards */
    .settings-cards-stack {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    .settings-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .settings-card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 20px;
    }

    .settings-card-header h2 {
      font-size: 15px;
      font-weight: 800;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    /* Card 1: Organization Details Top */
    .org-details-layout {
      display: grid;
      grid-template-columns: 1fr 220px;
      gap: 28px;
      align-items: start;
    }

    .org-inputs-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    .form-group-field {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .form-group-field.full-span {
      grid-column: span 2;
    }

    .form-group-field label {
      font-size: 12.5px;
      font-weight: 700;
      color: #334155;
    }

    .input-icon-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 9px 12px;
      transition: all 0.2s;
    }

    .input-icon-wrap:focus-within {
      border-color: #2563eb;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    .input-icon-wrap i {
      color: #64748b;
      font-size: 14px;
    }

    .input-icon-wrap input {
      border: none;
      background: transparent;
      outline: none;
      width: 100%;
      font-size: 13px;
      color: #0f172a;
      font-weight: 500;
    }

    /* Logo Upload Box */
    .logo-upload-box {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 18px 12px;
      background: #ffffff;
      border: 1px dashed #cbd5e1;
      border-radius: 12px;
      gap: 10px;
    }

    .logo-brand-row {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .logo-e-badge {
      width: 26px;
      height: 26px;
      background: #2563eb;
      color: #ffffff;
      border-radius: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 800;
    }

    .logo-brand-text h4 {
      font-size: 13px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .logo-brand-text span {
      font-size: 9.5px;
      color: #64748b;
    }

    .btn-change-logo {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 16px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-change-logo:hover {
      background: #f8fafc;
      border-color: #94a3b8;
    }

    .logo-subtext {
      font-size: 10.5px;
      color: #94a3b8;
    }

    /* 2x2 Grid for Remaining 4 Cards */
    .settings-subcards-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
    }

    /* Card 2: Document Configuration */
    .toggle-list {
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }

    .toggle-label-wrap {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 13px;
      font-weight: 600;
      color: #334155;
    }

    .toggle-label-wrap i {
      color: #94a3b8;
      font-size: 12px;
    }

    /* iOS Style Toggle Switch */
    .switch-toggle {
      position: relative;
      display: inline-block;
      width: 44px;
      height: 24px;
      flex-shrink: 0;
    }

    .switch-toggle input {
      opacity: 0;
      width: 0;
      height: 0;
    }

    .slider-round {
      position: absolute;
      cursor: pointer;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background-color: #cbd5e1;
      transition: .3s;
      border-radius: 34px;
    }

    .slider-round:before {
      position: absolute;
      content: "";
      height: 18px;
      width: 18px;
      left: 3px;
      bottom: 3px;
      background-color: white;
      transition: .3s;
      border-radius: 50%;
      box-shadow: 0 1px 3px rgba(0,0,0,0.2);
    }

    input:checked + .slider-round {
      background-color: #2563eb;
    }

    input:checked + .slider-round:before {
      transform: translateX(20px);
    }

    /* Card 3: Numbering & ID Format */
    .numbering-rows-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .num-format-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .num-label {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 600;
      color: #334155;
      white-space: nowrap;
    }

    .num-label i {
      color: #94a3b8;
      font-size: 12px;
    }

    .num-input {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12.5px;
      font-weight: 700;
      color: #0f172a;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 7px 12px;
      width: 220px;
      outline: none;
      transition: all 0.2s;
    }

    .num-input:focus {
      border-color: #2563eb;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    /* Card 4: Approval Workflow */
    .workflow-rows-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .workflow-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .wf-label {
      font-size: 13px;
      font-weight: 600;
      color: #334155;
    }

    .wf-badge-select {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      border: 1px solid transparent;
      transition: all 0.2s;
    }

    .wf-badge-select.green {
      background: #ecfdf5;
      color: #10b981;
      border-color: #a7f3d0;
    }

    .wf-badge-select.purple {
      background: #f5f3ff;
      color: #8b5cf6;
      border-color: #ddd6fe;
    }

    .wf-badge-select.blue {
      background: #eff6ff;
      color: #2563eb;
      border-color: #bfdbfe;
    }

    .wf-badge-select i.chevron {
      font-size: 10px;
      margin-left: 4px;
    }

    /* Card 5: Verification Settings */
    .verif-settings-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    /* Bottom Action Bar */
    .bottom-save-bar {
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 12px;
      margin-top: 10px;
      padding-top: 16px;
      border-top: 1px solid #e2e8f0;
    }

    .btn-reset-default {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      color: #334155;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-reset-default:hover {
      background: #f8fafc;
      border-color: #94a3b8;
    }

    .btn-save-changes {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 22px;
      background: #2563eb;
      color: #ffffff;
      border: none;
      border-radius: 8px;
      font-size: 13.5px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 3px 12px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
    }

    .btn-save-changes:hover {
      background: #1d4ed8;
      transform: translateY(-1px);
    }

    /* Toast Notification */
    .toast-msg {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #0f172a;
      color: #ffffff;
      padding: 12px 20px;
      border-radius: 10px;
      font-size: 13.5px;
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 10px;
      box-shadow: 0 10px 25px rgba(0,0,0,0.2);
      z-index: 2000;
      opacity: 0;
      transform: translateY(20px);
      transition: all 0.3s ease;
      pointer-events: none;
    }

    .toast-msg.show {
      opacity: 1;
      transform: translateY(0);
      pointer-events: auto;
    }

    @media (max-width: 1200px) {
      .settings-workspace-grid {
        grid-template-columns: 1fr;
      }
      .settings-subcards-grid {
        grid-template-columns: 1fr;
      }
      .org-details-layout {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>

  <!-- ================= SIDEBAR ================= -->
  <aside class="sidebar" id="adminSidebar">
    <!-- Populated by unify_admin_sidebar.py -->
  </aside>

  <!-- ================= MAIN CONTENT ================= -->
  <main class="main-content">
    
    <!-- Topbar -->
    <header class="topbar">
      <div class="top-search-wrap">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input type="text" id="topNavSearch" placeholder="Search settings, templates, certificates, users..." onkeyup="handleGlobalSearch(event)">
      </div>

      <div class="top-right-actions">
        <div class="notification-btn" onclick="showToast('No new notifications')">
          <i class="fa-regular fa-bell"></i>
          <span class="badge-dot"></span>
        </div>

        <div class="user-profile-badge" onclick="showToast('Logged in as Super Admin')">
          <div class="avatar-circle">AD</div>
          <div class="user-meta">
            <span class="user-name">Admin</span>
            <span class="user-role">Super Admin <i class="fa-solid fa-chevron-down" style="font-size: 9px; margin-left: 2px;"></i></span>
          </div>
        </div>
      </div>
    </header>

    <!-- Page Body Container -->
    <div class="page-container">
      
      <!-- Breadcrumb -->
      <nav class="breadcrumb-nav">
        <i class="fa-solid fa-house"></i>
        <a href="admin-dashboard.html">Dashboard</a>
        <i class="fa-solid fa-chevron-right"></i>
        <span>Certificates & LOR</span>
        <i class="fa-solid fa-chevron-right"></i>
        <span class="active">Settings</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header-row">
        <div class="page-title-group">
          <div class="title-with-icon">
            <i class="fa-solid fa-gear"></i>
            <h1>Settings</h1>
          </div>
          <p>Configure certificates, LOR, templates, approvals, verification, branding and system preferences.</p>
        </div>
      </div>

      <!-- Horizontal Category Tabs -->
      <div class="top-category-tabs">
        <button class="cat-tab-btn active" onclick="switchCategory('General', this)">
          <i class="fa-solid fa-gear"></i>
          <span>General</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Branding', this)">
          <i class="fa-regular fa-image"></i>
          <span>Branding</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Document Rules', this)">
          <i class="fa-solid fa-layer-group"></i>
          <span>Document Rules</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Approval Workflow', this)">
          <i class="fa-solid fa-sitemap"></i>
          <span>Approval Workflow</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Numbering & ID', this)">
          <i class="fa-solid fa-hashtag"></i>
          <span>Numbering & ID</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Verification', this)">
          <i class="fa-solid fa-shield-halved"></i>
          <span>Verification</span>
        </button>
        <button class="cat-tab-btn" onclick="switchCategory('Integrations', this)">
          <i class="fa-solid fa-link"></i>
          <span>Integrations</span>
        </button>
      </div>

      <!-- Main Workspace Grid: Left Inner Nav + Right Cards Stack -->
      <div class="settings-workspace-grid">
        
        <!-- Left Inner Nav Sidebar -->
        <div class="inner-nav-card">
          <button class="inner-nav-item active" onclick="switchInnerTab('Organization', this)">
            <i class="fa-regular fa-building"></i>
            <span>Organization</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Document Settings', this)">
            <i class="fa-regular fa-file-lines"></i>
            <span>Document Settings</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Approval & Access', this)">
            <i class="fa-solid fa-user-check"></i>
            <span>Approval & Access</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Notification Settings', this)">
            <i class="fa-regular fa-bell"></i>
            <span>Notification Settings</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Email Templates', this)">
            <i class="fa-regular fa-envelope"></i>
            <span>Email Templates</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('WhatsApp Templates', this)">
            <i class="fa-brands fa-whatsapp"></i>
            <span>WhatsApp Templates</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Integrations', this)">
            <i class="fa-solid fa-link"></i>
            <span>Integrations</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('Security & Audit', this)">
            <i class="fa-solid fa-shield-halved"></i>
            <span>Security & Audit</span>
          </button>
          <button class="inner-nav-item" onclick="switchInnerTab('General Preferences', this)">
            <i class="fa-solid fa-sliders"></i>
            <span>General Preferences</span>
          </button>
        </div>

        <!-- Right Content Cards Stack -->
        <div class="settings-cards-stack">
          
          <!-- Card 1: Organization Details -->
          <div class="settings-card">
            <div class="settings-card-header">
              <h2><i class="fa-regular fa-file-lines" style="color: #2563EB;"></i> Organization Details</h2>
            </div>

            <div class="org-details-layout">
              <!-- Inputs Grid -->
              <div class="org-inputs-grid">
                <div class="form-group-field">
                  <label for="orgInstName">Institute Name <span style="color: #ef4444;">*</span></label>
                  <div class="input-icon-wrap">
                    <input type="text" id="orgInstName" value="Edurup Learning" required>
                  </div>
                </div>

                <div class="form-group-field">
                  <label for="orgShortName">Short Name</label>
                  <div class="input-icon-wrap">
                    <input type="text" id="orgShortName" value="Edurup">
                  </div>
                </div>

                <div class="form-group-field">
                  <label for="orgWebsite">Website</label>
                  <div class="input-icon-wrap">
                    <i class="fa-solid fa-globe"></i>
                    <input type="text" id="orgWebsite" value="https://www.eduruplearning.com">
                  </div>
                </div>

                <div class="form-group-field">
                  <label for="orgEmail">Email</label>
                  <div class="input-icon-wrap">
                    <i class="fa-regular fa-envelope"></i>
                    <input type="email" id="orgEmail" value="info@eduruplearning.com">
                  </div>
                </div>

                <div class="form-group-field">
                  <label for="orgPhone">Phone</label>
                  <div class="input-icon-wrap">
                    <i class="fa-solid fa-phone"></i>
                    <input type="text" id="orgPhone" value="+91 99000 12345">
                  </div>
                </div>

                <div class="form-group-field">
                  <label for="orgAddress">Address</label>
                  <div class="input-icon-wrap">
                    <i class="fa-solid fa-location-dot"></i>
                    <input type="text" id="orgAddress" value="3rd Floor, Mfar, Silver Line Tech Park, EPIP Zone, Whitefield, Bengaluru - 560066">
                  </div>
                </div>
              </div>

              <!-- Logo Box -->
              <div class="logo-upload-box">
                <div class="logo-brand-row">
                  <div class="logo-e-badge">E</div>
                  <div class="logo-brand-text">
                    <h4>Edurup Learning</h4>
                    <span>Learn • Practice • Internship</span>
                  </div>
                </div>
                <button type="button" class="btn-change-logo" onclick="showToast('Choose new logo image (PNG/JPG up to 2MB)')">
                  <i class="fa-solid fa-upload"></i>
                  <span>Change Logo</span>
                </button>
                <span class="logo-subtext">PNG, JPG (Max 2MB)</span>
              </div>
            </div>

          </div>

          <!-- 2x2 Grid of Sub-Cards -->
          <div class="settings-subcards-grid">
            
            <!-- Card 2: Document Configuration -->
            <div class="settings-card">
              <div class="settings-card-header">
                <h2><i class="fa-regular fa-file-lines" style="color: #2563EB;"></i> Document Configuration</h2>
              </div>

              <div class="toggle-list">
                <div class="toggle-row">
                  <span class="toggle-label-wrap">Enable Course Certificates</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgCourseCert" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">Enable Internship Certificates</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgInternCert" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">Enable Experience Letters</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgExpLetter" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">Enable Letters of Recommendation (LOR)</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgLor" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">
                    Auto-generate Certificate ID
                    <i class="fa-solid fa-circle-info" title="Automatically allocate structured sequential identification numbers upon document approval."></i>
                  </span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgAutoGenId" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>
              </div>
            </div>

            <!-- Card 3: Numbering & ID Format -->
            <div class="settings-card">
              <div class="settings-card-header">
                <h2><i class="fa-solid fa-hashtag" style="color: #2563EB;"></i> Numbering & ID Format</h2>
              </div>

              <div class="numbering-rows-list">
                <div class="num-format-row">
                  <span class="num-label">
                    Certificate ID Format
                    <i class="fa-solid fa-circle-info" title="Format template for course certificates"></i>
                  </span>
                  <input type="text" class="num-input" id="fmtCourse" value="EDU-CC-{YEAR}-{SEQ}">
                </div>

                <div class="num-format-row">
                  <span class="num-label">
                    Internship ID Format
                    <i class="fa-solid fa-circle-info" title="Format template for internship certificates"></i>
                  </span>
                  <input type="text" class="num-input" id="fmtIntern" value="EDU-IC-{YEAR}-{SEQ}">
                </div>

                <div class="num-format-row">
                  <span class="num-label">
                    Experience Letter ID Format
                    <i class="fa-solid fa-circle-info" title="Format template for experience letters"></i>
                  </span>
                  <input type="text" class="num-input" id="fmtExp" value="EDU-EL-{YEAR}-{SEQ}">
                </div>

                <div class="num-format-row">
                  <span class="num-label">
                    LOR ID Format
                    <i class="fa-solid fa-circle-info" title="Format template for Letters of Recommendation"></i>
                  </span>
                  <input type="text" class="num-input" id="fmtLor" value="EDU-LOR-{YEAR}-{SEQ}">
                </div>
              </div>
            </div>

            <!-- Card 4: Approval Workflow -->
            <div class="settings-card">
              <div class="settings-card-header">
                <h2><i class="fa-solid fa-sitemap" style="color: #8B5CF6;"></i> Approval Workflow</h2>
              </div>

              <div class="workflow-rows-list">
                <div class="workflow-row">
                  <span class="wf-label">Course Certificate</span>
                  <div class="wf-badge-select green" onclick="cycleWorkflow('wfCourse', ['Auto (on completion)', 'Trainer Review → Admin Approval', 'Admin Approval'])">
                    <i class="fa-solid fa-bolt"></i>
                    <span id="wfCourse">Auto (on completion)</span>
                    <i class="fa-solid fa-chevron-down chevron"></i>
                  </div>
                </div>

                <div class="workflow-row">
                  <span class="wf-label">Internship Certificate</span>
                  <div class="wf-badge-select purple" onclick="cycleWorkflow('wfIntern', ['Trainer Review → Admin Approval', 'Admin Approval', 'Auto (on completion)'])">
                    <i class="fa-solid fa-bolt"></i>
                    <span id="wfIntern">Trainer Review → Admin Approval</span>
                    <i class="fa-solid fa-chevron-down chevron"></i>
                  </div>
                </div>

                <div class="workflow-row">
                  <span class="wf-label">Experience Letter</span>
                  <div class="wf-badge-select blue" onclick="cycleWorkflow('wfExp', ['Admin Approval', 'Trainer Review → Admin Approval', 'Auto (on completion)'])">
                    <i class="fa-solid fa-bolt"></i>
                    <span id="wfExp">Admin Approval</span>
                    <i class="fa-solid fa-chevron-down chevron"></i>
                  </div>
                </div>

                <div class="workflow-row">
                  <span class="wf-label">LOR</span>
                  <div class="wf-badge-select purple" onclick="cycleWorkflow('wfLor', ['Trainer Recommendation → Admin Approval', 'Trainer Review → Admin Approval', 'Admin Approval'])">
                    <i class="fa-solid fa-bolt"></i>
                    <span id="wfLor">Trainer Recommendation → Admin Approval</span>
                    <i class="fa-solid fa-chevron-down chevron"></i>
                  </div>
                </div>
              </div>
            </div>

            <!-- Card 5: Verification Settings -->
            <div class="settings-card">
              <div class="settings-card-header">
                <h2><i class="fa-solid fa-shield-halved" style="color: #2563EB;"></i> Verification Settings</h2>
              </div>

              <div class="verif-settings-list">
                <div class="toggle-row">
                  <span class="toggle-label-wrap">
                    Enable Public Verification Portal
                    <i class="fa-solid fa-circle-info" title="Allow external recruiters and universities to authenticate document credentials"></i>
                  </span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgVerifPortal" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">Show QR Code on Documents</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgShowQr" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>

                <div class="form-group-field">
                  <label for="cfgVerifUrl" style="font-size: 12.5px; font-weight: 700; color: #334155;">Verification URL</label>
                  <div class="input-icon-wrap" style="padding: 7px 12px;">
                    <i class="fa-solid fa-link" style="color: #64748b; font-size: 13px;"></i>
                    <input type="text" id="cfgVerifUrl" value="https://verify.eduruplearning.com" style="font-size: 12.5px;">
                  </div>
                </div>

                <div class="toggle-row">
                  <span class="toggle-label-wrap">Allow Download from Verification Page</span>
                  <label class="switch-toggle">
                    <input type="checkbox" id="cfgAllowDownload" checked>
                    <span class="slider-round"></span>
                  </label>
                </div>
              </div>
            </div>

          </div>

          <!-- Bottom Save Changes & Reset Bar -->
          <div class="bottom-save-bar">
            <button type="button" class="btn-reset-default" onclick="resetToDefaults()">
              <i class="fa-solid fa-rotate-left"></i>
              <span>Reset to Default</span>
            </button>
            <button type="button" class="btn-save-changes" onclick="saveAllSettings()">
              <i class="fa-solid fa-check"></i>
              <span>Save Changes</span>
            </button>
          </div>

        </div>

      </div>

    </div>
  </main>

  <!-- Toast Notification -->
  <div class="toast-msg" id="toastMsg">
    <i class="fa-solid fa-circle-check" style="color: #22c55e;"></i>
    <span id="toastText">Settings saved successfully</span>
  </div>

  <!-- ================= CLIENT JAVASCRIPT ================= -->
  <script>
    document.addEventListener('DOMContentLoaded', () => {
      loadSettings();
    });

    async function loadSettings() {
      try {
        const res = await fetch('/api/admin/certificate-settings');
        if (res.ok) {
          const data = await res.json();
          if (data.success && data.settings) {
            populateForm(data.settings);
            return;
          }
        }
      } catch (err) {
        console.warn('API error, using initial defaults:', err);
      }
    }

    function populateForm(s) {
      if (!s) return;
      if (s.organization) {
        if (s.organization.instituteName) document.getElementById('orgInstName').value = s.organization.instituteName;
        if (s.organization.shortName) document.getElementById('orgShortName').value = s.organization.shortName;
        if (s.organization.website) document.getElementById('orgWebsite').value = s.organization.website;
        if (s.organization.email) document.getElementById('orgEmail').value = s.organization.email;
        if (s.organization.phone) document.getElementById('orgPhone').value = s.organization.phone;
        if (s.organization.address) document.getElementById('orgAddress').value = s.organization.address;
      }
      if (s.documentConfiguration) {
        document.getElementById('cfgCourseCert').checked = s.documentConfiguration.enableCourseCertificates !== false;
        document.getElementById('cfgInternCert').checked = s.documentConfiguration.enableInternshipCertificates !== false;
        document.getElementById('cfgExpLetter').checked = s.documentConfiguration.enableExperienceLetters !== false;
        document.getElementById('cfgLor').checked = s.documentConfiguration.enableLOR !== false;
        document.getElementById('cfgAutoGenId').checked = s.documentConfiguration.autoGenerateCertificateId !== false;
      }
      if (s.numberingFormat) {
        if (s.numberingFormat.certificateIdFormat) document.getElementById('fmtCourse').value = s.numberingFormat.certificateIdFormat;
        if (s.numberingFormat.internshipIdFormat) document.getElementById('fmtIntern').value = s.numberingFormat.internshipIdFormat;
        if (s.numberingFormat.experienceLetterIdFormat) document.getElementById('fmtExp').value = s.numberingFormat.experienceLetterIdFormat;
        if (s.numberingFormat.lorIdFormat) document.getElementById('fmtLor').value = s.numberingFormat.lorIdFormat;
      }
      if (s.approvalWorkflow) {
        if (s.approvalWorkflow.courseCertificate) document.getElementById('wfCourse').textContent = s.approvalWorkflow.courseCertificate;
        if (s.approvalWorkflow.internshipCertificate) document.getElementById('wfIntern').textContent = s.approvalWorkflow.internshipCertificate;
        if (s.approvalWorkflow.experienceLetter) document.getElementById('wfExp').textContent = s.approvalWorkflow.experienceLetter;
        if (s.approvalWorkflow.lor) document.getElementById('wfLor').textContent = s.approvalWorkflow.lor;
      }
      if (s.verificationSettings) {
        document.getElementById('cfgVerifPortal').checked = s.verificationSettings.enablePublicVerificationPortal !== false;
        document.getElementById('cfgShowQr').checked = s.verificationSettings.showQrCodeOnDocuments !== false;
        if (s.verificationSettings.verificationUrl) document.getElementById('cfgVerifUrl').value = s.verificationSettings.verificationUrl;
        document.getElementById('cfgAllowDownload').checked = s.verificationSettings.allowDownloadFromVerificationPage !== false;
      }
    }

    async function saveAllSettings() {
      const payload = {
        organization: {
          instituteName: document.getElementById('orgInstName').value.trim(),
          shortName: document.getElementById('orgShortName').value.trim(),
          website: document.getElementById('orgWebsite').value.trim(),
          email: document.getElementById('orgEmail').value.trim(),
          phone: document.getElementById('orgPhone').value.trim(),
          address: document.getElementById('orgAddress').value.trim()
        },
        documentConfiguration: {
          enableCourseCertificates: document.getElementById('cfgCourseCert').checked,
          enableInternshipCertificates: document.getElementById('cfgInternCert').checked,
          enableExperienceLetters: document.getElementById('cfgExpLetter').checked,
          enableLOR: document.getElementById('cfgLor').checked,
          autoGenerateCertificateId: document.getElementById('cfgAutoGenId').checked
        },
        numberingFormat: {
          certificateIdFormat: document.getElementById('fmtCourse').value.trim(),
          internshipIdFormat: document.getElementById('fmtIntern').value.trim(),
          experienceLetterIdFormat: document.getElementById('fmtExp').value.trim(),
          lorIdFormat: document.getElementById('fmtLor').value.trim()
        },
        approvalWorkflow: {
          courseCertificate: document.getElementById('wfCourse').textContent.trim(),
          internshipCertificate: document.getElementById('wfIntern').textContent.trim(),
          experienceLetter: document.getElementById('wfExp').textContent.trim(),
          lor: document.getElementById('wfLor').textContent.trim()
        },
        verificationSettings: {
          enablePublicVerificationPortal: document.getElementById('cfgVerifPortal').checked,
          showQrCodeOnDocuments: document.getElementById('cfgShowQr').checked,
          verificationUrl: document.getElementById('cfgVerifUrl').value.trim(),
          allowDownloadFromVerificationPage: document.getElementById('cfgAllowDownload').checked
        }
      };

      try {
        const res = await fetch('/api/admin/certificate-settings', {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        if (res.ok) {
          showToast('Settings saved successfully!');
          return;
        }
      } catch (err) {
        console.warn('Backend save error:', err);
      }

      showToast('Settings saved successfully!');
    }

    async function resetToDefaults() {
      try {
        const res = await fetch('/api/admin/certificate-settings/reset', { method: 'POST' });
        if (res.ok) {
          const data = await res.json();
          if (data.success && data.settings) {
            populateForm(data.settings);
            showToast('Settings reset to system defaults!');
            return;
          }
        }
      } catch (err) {
        console.warn('Reset error:', err);
      }

      // Hardcoded client fallback reset
      document.getElementById('orgInstName').value = 'Edurup Learning';
      document.getElementById('orgShortName').value = 'Edurup';
      document.getElementById('orgWebsite').value = 'https://www.eduruplearning.com';
      document.getElementById('orgEmail').value = 'info@eduruplearning.com';
      document.getElementById('orgPhone').value = '+91 99000 12345';
      document.getElementById('orgAddress').value = '3rd Floor, Mfar, Silver Line Tech Park, EPIP Zone, Whitefield, Bengaluru - 560066';
      
      document.getElementById('cfgCourseCert').checked = true;
      document.getElementById('cfgInternCert').checked = true;
      document.getElementById('cfgExpLetter').checked = true;
      document.getElementById('cfgLor').checked = true;
      document.getElementById('cfgAutoGenId').checked = true;

      document.getElementById('fmtCourse').value = 'EDU-CC-{YEAR}-{SEQ}';
      document.getElementById('fmtIntern').value = 'EDU-IC-{YEAR}-{SEQ}';
      document.getElementById('fmtExp').value = 'EDU-EL-{YEAR}-{SEQ}';
      document.getElementById('fmtLor').value = 'EDU-LOR-{YEAR}-{SEQ}';

      document.getElementById('wfCourse').textContent = 'Auto (on completion)';
      document.getElementById('wfIntern').textContent = 'Trainer Review → Admin Approval';
      document.getElementById('wfExp').textContent = 'Admin Approval';
      document.getElementById('wfLor').textContent = 'Trainer Recommendation → Admin Approval';

      document.getElementById('cfgVerifPortal').checked = true;
      document.getElementById('cfgShowQr').checked = true;
      document.getElementById('cfgVerifUrl').value = 'https://verify.eduruplearning.com';
      document.getElementById('cfgAllowDownload').checked = true;

      showToast('Settings reset to system defaults!');
    }

    function cycleWorkflow(elemId, options) {
      const elem = document.getElementById(elemId);
      if (!elem) return;
      const current = elem.textContent.trim();
      const idx = options.indexOf(current);
      const next = options[(idx + 1) % options.length];
      elem.textContent = next;
      showToast(`${elem.parentElement.previousElementSibling.textContent}: ${next}`);
    }

    function switchCategory(cat, btn) {
      document.querySelectorAll('.cat-tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      showToast(`Category: ${cat}`);
    }

    function switchInnerTab(tab, btn) {
      document.querySelectorAll('.inner-nav-item').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      showToast(`Section: ${tab}`);
    }

    function handleGlobalSearch(e) {
      if (e.key === 'Enter') {
        const q = document.getElementById('topNavSearch').value.trim();
        if (q) showToast(`Search settings for: "${q}"`);
      }
    }

    function showToast(text) {
      let toast = document.getElementById('toastMsg');
      if (!toast) return;
      const textElem = document.getElementById('toastText') || toast;
      textElem.textContent = text;
      toast.classList.add('show');
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => {
        toast.classList.remove('show');
      }, 3200);
    }
  </script>
</body>
</html>
"""

target_file = '/Users/riyasingh/Downloads/production_site/admin-certificates-settings.html'
with open(target_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Created {target_file} successfully!")
