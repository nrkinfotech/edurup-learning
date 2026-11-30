import re
import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Verification Portal | Certificates & LOR | Edurup Learning</title>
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
      gap: 24px;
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

    .title-with-badge {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .title-with-badge i {
      color: #16a34a;
      font-size: 24px;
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

    /* 5 KPI Stat Cards */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 18px;
    }

    .kpi-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 20px;
      display: flex;
      align-items: center;
      gap: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .kpi-icon-wrap {
      width: 46px;
      height: 46px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 19px;
      flex-shrink: 0;
    }

    .kpi-icon-wrap.blue { background: #eff6ff; color: #2563eb; }
    .kpi-icon-wrap.green { background: #ecfdf5; color: #10b981; }
    .kpi-icon-wrap.red { background: #fef2f2; color: #ef4444; }
    .kpi-icon-wrap.purple { background: #f5f3ff; color: #8b5cf6; }

    .kpi-content {
      display: flex;
      flex-direction: column;
      min-width: 0;
    }

    .kpi-val {
      font-size: 24px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .kpi-label {
      font-size: 12.5px;
      color: #64748b;
      margin-top: 3px;
      font-weight: 500;
      white-space: nowrap;
    }

    /* Main 2-Column Split Layout */
    .verification-split-grid {
      display: grid;
      grid-template-columns: 1fr 1.15fr;
      gap: 24px;
      align-items: start;
    }

    /* Left Column Stack */
    .left-stack {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    .card-panel {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .card-panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 18px;
    }

    .card-panel-header h2 {
      font-size: 16px;
      font-weight: 800;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    /* Verify Mode Tabs */
    .verify-mode-tabs {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 18px;
    }

    .mode-tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 8px 16px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: #475569;
      cursor: pointer;
      transition: all 0.2s;
    }

    .mode-tab-btn:hover {
      background: #f8fafc;
      border-color: #cbd5e1;
    }

    .mode-tab-btn.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #2563eb;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
    }

    /* Form input & button */
    .form-group-wrap {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 16px;
    }

    .form-group-wrap label {
      font-size: 13px;
      font-weight: 700;
      color: #334155;
    }

    .verify-input-box {
      display: flex;
      align-items: center;
      gap: 10px;
      background: #ffffff;
      border: 1.5px solid #cbd5e1;
      border-radius: 8px;
      padding: 10px 14px;
      font-size: 14px;
      transition: all 0.2s;
    }

    .verify-input-box:focus-within {
      border-color: #2563eb;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    .verify-input-box i {
      color: #94a3b8;
      font-size: 15px;
    }

    .verify-input-box input {
      border: none;
      background: transparent;
      outline: none;
      width: 100%;
      font-size: 13.5px;
      font-weight: 600;
      color: #0f172a;
      letter-spacing: 0.02em;
    }

    .btn-verify-submit {
      width: 100%;
      padding: 12px;
      border-radius: 8px;
      background: #2563eb;
      color: #ffffff;
      font-size: 14px;
      font-weight: 700;
      border: none;
      cursor: pointer;
      box-shadow: 0 3px 12px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
      margin-bottom: 18px;
    }

    .btn-verify-submit:hover {
      background: #1d4ed8;
      transform: translateY(-1px);
    }

    /* Info Callout Banner */
    .info-callout-banner {
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      border-radius: 10px;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }

    .info-left-content {
      display: flex;
      align-items: flex-start;
      gap: 10px;
    }

    .info-left-content i {
      color: #2563eb;
      font-size: 16px;
      margin-top: 2px;
    }

    .info-text-group h4 {
      font-size: 13px;
      font-weight: 700;
      color: #1e3a8a;
      line-height: 1.2;
    }

    .info-text-group p {
      font-size: 11.5px;
      color: #475569;
      margin-top: 3px;
      line-height: 1.4;
    }

    .sample-badge-chip {
      background: #ffffff;
      border: 1px double #c5a059;
      border-radius: 6px;
      padding: 6px 12px;
      text-align: center;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
      flex-shrink: 0;
    }

    .sample-badge-chip span.label {
      display: block;
      font-size: 9px;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .sample-badge-chip span.code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      font-weight: 800;
      color: #0f172a;
    }

    /* Recent Verifications Table */
    .recent-table-wrap {
      overflow-x: auto;
    }

    table.recent-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0;
      text-align: left;
    }

    table.recent-table th {
      background: #f8fafc;
      color: #475569;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 10px 12px;
      border-top: 1px solid var(--border);
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }

    table.recent-table td {
      padding: 11px 12px;
      font-size: 12.5px;
      color: #1e293b;
      border-bottom: 1px solid #f1f5f9;
      vertical-align: middle;
      cursor: pointer;
      transition: background 0.15s;
    }

    table.recent-table tbody tr:hover {
      background: #f8fafc;
    }

    table.recent-table tbody tr.active-row {
      background: #eff6ff !important;
    }

    .table-verif-code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      font-weight: 600;
      color: #1e293b;
      white-space: nowrap;
    }

    .doc-type-cell {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      font-size: 12px;
      white-space: nowrap;
    }

    .status-valid-badge {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 3px 8px;
      border-radius: 12px;
      background: #dcfce7;
      color: #15803d;
      font-size: 11.5px;
      font-weight: 700;
      white-space: nowrap;
    }

    /* Right Column Stack */
    .right-stack {
      display: flex;
      flex-direction: column;
      gap: 16px;
      position: sticky;
      top: 90px;
    }

    /* Verified Green Header Banner */
    .verified-status-banner {
      background: #f0fdf4;
      border: 1px solid #bbf7d0;
      border-radius: 10px;
      padding: 14px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .verified-status-banner i {
      font-size: 26px;
      color: #16a34a;
    }

    .banner-text-info h3 {
      font-size: 14.5px;
      font-weight: 800;
      color: #15803d;
      line-height: 1.2;
    }

    .banner-text-info p {
      font-size: 12px;
      color: #166534;
      margin-top: 2px;
    }

    /* Certificate Canvas Preview */
    .certificate-canvas-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 24px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      min-height: 360px;
    }

    /* Corner Ribbon Accents */
    .corner-ribbon-tl {
      position: absolute;
      top: 0;
      left: 0;
      width: 90px;
      height: 90px;
      background: linear-gradient(135deg, #0b132b 55%, #c5a059 60%, transparent 62%);
      pointer-events: none;
    }

    .corner-ribbon-br {
      position: absolute;
      bottom: 0;
      right: 0;
      width: 90px;
      height: 90px;
      background: linear-gradient(315deg, #0b132b 55%, #c5a059 60%, transparent 62%);
      pointer-events: none;
    }

    .canvas-qr-box {
      position: absolute;
      top: 18px;
      right: 20px;
      width: 58px;
      height: 58px;
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 3px;
      box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }

    .canvas-qr-box img {
      width: 100%;
      height: 100%;
      object-fit: contain;
    }

    .canvas-brand-header {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 12px;
    }

    .canvas-brand-logo-icon {
      width: 22px;
      height: 22px;
      background: #2563eb;
      color: #ffffff;
      border-radius: 5px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      font-weight: 800;
    }

    .canvas-brand-titles h4 {
      font-size: 12.5px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .canvas-brand-titles span {
      font-size: 9.5px;
      color: #64748b;
    }

    .canvas-cert-title-row {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      margin-bottom: 10px;
    }

    .canvas-cert-title-row h2 {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 18px;
      font-weight: 700;
      color: #0f172a;
    }

    .canvas-cert-title-row i {
      color: #f59e0b;
      font-size: 11px;
    }

    .canvas-subtext {
      font-size: 10.5px;
      color: #64748b;
      font-style: italic;
    }

    .canvas-recipient-name {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 20px;
      font-weight: 800;
      color: #1e3a8a;
      margin: 4px 0 2px;
    }

    .canvas-desc-text {
      font-size: 10.5px;
      color: #64748b;
    }

    .canvas-course-title {
      font-size: 13.5px;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 2px;
    }

    .canvas-meta-info {
      font-size: 10px;
      color: #64748b;
      margin-bottom: 18px;
    }

    .canvas-signatures-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      width: 100%;
      padding-top: 10px;
      border-top: 1px solid #f1f5f9;
      position: relative;
    }

    .canvas-sig-col {
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .canvas-sig-cursive {
      font-family: 'Great Vibes', cursive;
      font-size: 20px;
      color: #1e293b;
      line-height: 1;
    }

    .canvas-sig-name {
      font-size: 10px;
      font-weight: 700;
      color: #0f172a;
    }

    .canvas-sig-title {
      font-size: 9px;
      color: #64748b;
    }

    .canvas-gold-seal {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: radial-gradient(circle, #fde047 0%, #d97706 70%, #92400e 100%);
      box-shadow: 0 2px 8px rgba(217, 119, 6, 0.4);
      display: flex;
      align-items: center;
      justify-content: center;
      border: 1.5px dashed #ffffff;
    }

    .canvas-gold-seal i {
      color: #ffffff;
      font-size: 14px;
    }

    .canvas-verif-pill-badge {
      position: absolute;
      bottom: -6px;
      right: 0;
      background: #fff;
      border: 1px solid #c5a059;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 9px;
      font-weight: 700;
      color: #b45309;
    }

    /* Document Details Card */
    .doc-details-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .doc-details-header {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
    }

    .doc-details-header h3 {
      font-size: 14.5px;
      font-weight: 800;
      color: #0f172a;
    }

    .details-split-layout {
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 20px;
      align-items: center;
    }

    .definition-list-wrap {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .def-row {
      display: flex;
      align-items: center;
      font-size: 12.5px;
      line-height: 1.3;
    }

    .def-label {
      width: 125px;
      color: #64748b;
      font-weight: 600;
      flex-shrink: 0;
    }

    .def-val {
      color: #0f172a;
      font-weight: 700;
      flex: 1;
    }

    .def-val.valid-green {
      color: #16a34a;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }

    /* Right Action Buttons */
    .action-buttons-stack {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .btn-act-primary {
      padding: 10px 16px;
      border-radius: 8px;
      background: #2563eb;
      color: #ffffff;
      border: none;
      font-size: 13px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      cursor: pointer;
      box-shadow: 0 3px 10px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
    }

    .btn-act-primary:hover {
      background: #1d4ed8;
      transform: translateY(-1px);
    }

    .btn-act-outline {
      padding: 9px 16px;
      border-radius: 8px;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      color: #334155;
      font-size: 12.5px;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-act-outline:hover {
      background: #f8fafc;
      border-color: #94a3b8;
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
      .kpi-grid {
        grid-template-columns: repeat(3, 1fr);
      }
      .verification-split-grid {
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
        <input type="text" id="topNavSearch" placeholder="Search students, certificates, LOR, verification ID..." onkeyup="handleGlobalSearch(event)">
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
        <span class="active">Verification</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header-row">
        <div class="page-title-group">
          <div class="title-with-badge">
            <i class="fa-solid fa-circle-check"></i>
            <h1>Verification Portal</h1>
          </div>
          <p>Verify the authenticity of certificates, internship certificates, experience letters and LORs issued by Edurup Learning.</p>
        </div>
      </div>

      <!-- 5 KPI Stat Cards -->
      <div class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap blue">
            <i class="fa-solid fa-shield-halved"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiTotal">4,892</span>
            <span class="kpi-label">Total Verifications</span>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap green">
            <i class="fa-regular fa-circle-check"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiValid">4,721</span>
            <span class="kpi-label">Valid Documents</span>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap red">
            <i class="fa-regular fa-circle-xmark"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiInvalid">121</span>
            <span class="kpi-label">Invalid / Not Found</span>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap blue">
            <i class="fa-solid fa-chart-column"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiSuccessRate">99.4%</span>
            <span class="kpi-label">Verification Success Rate</span>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap purple">
            <i class="fa-regular fa-calendar"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiLast7Days">30</span>
            <span class="kpi-label">Verifications (Last 7 Days)</span>
          </div>
        </div>
      </div>

      <!-- Main 2-Column Split Layout -->
      <div class="verification-split-grid">
        
        <!-- Left Stack: Form & Recent Table -->
        <div class="left-stack">
          
          <!-- Card 1: Verify a Document -->
          <div class="card-panel">
            <div class="card-panel-header">
              <h2><i class="fa-solid fa-shield-halved" style="color: #2563EB;"></i> Verify a Document</h2>
            </div>

            <!-- Mode Tabs -->
            <div class="verify-mode-tabs">
              <button class="mode-tab-btn active" onclick="switchVerifyTab('Certificate / Internship', this)">
                <i class="fa-solid fa-graduation-cap"></i>
                <span>Certificate / Internship</span>
              </button>
              <button class="mode-tab-btn" onclick="switchVerifyTab('Experience Letter', this)">
                <i class="fa-regular fa-file-lines"></i>
                <span>Experience Letter</span>
              </button>
              <button class="mode-tab-btn" onclick="switchVerifyTab('LOR', this)">
                <i class="fa-regular fa-star"></i>
                <span>LOR</span>
              </button>
            </div>

            <!-- Verification ID Input Form -->
            <form onsubmit="handleVerifySubmit(event)">
              <div class="form-group-wrap">
                <label for="verificationInputId">Enter Verification ID <span style="color: #ef4444;">*</span></label>
                <div class="verify-input-box">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="verificationInputId" value="EDU-CC-2026-0891" placeholder="e.g. EDU-CC-2026-0891" required>
                </div>
              </div>

              <button type="submit" class="btn-verify-submit">Verify Document</button>
            </form>

            <!-- Information Callout Banner -->
            <div class="info-callout-banner">
              <div class="info-left-content">
                <i class="fa-solid fa-circle-info"></i>
                <div class="info-text-group">
                  <h4>Where to find the Verification ID?</h4>
                  <p>The Verification ID is printed on the bottom of every Edurup Learning Certificate, Internship Certificate, Experience Letter and LOR.</p>
                </div>
              </div>

              <div class="sample-badge-chip">
                <span class="label">Verification ID</span>
                <span class="code" id="chipSampleCode">EDU-CC-2026-0891</span>
              </div>
            </div>

          </div>

          <!-- Card 2: Recent Verifications Table -->
          <div class="card-panel">
            <div class="card-panel-header">
              <h2><i class="fa-regular fa-clock" style="color: #8B5CF6;"></i> Recent Verifications</h2>
            </div>

            <div class="recent-table-wrap">
              <table class="recent-table">
                <thead>
                  <tr>
                    <th style="width: 32px;">#</th>
                    <th>Verification ID</th>
                    <th>Document Type</th>
                    <th>Student Name</th>
                    <th>Status</th>
                    <th>Verified On</th>
                  </tr>
                </thead>
                <tbody id="recentTableBody">
                  <!-- Dynamically populated rows -->
                </tbody>
              </table>
            </div>
          </div>

        </div>

        <!-- Right Stack: Verification Status, Certificate Canvas & Details -->
        <div class="right-stack">
          
          <!-- Green Verified Status Banner -->
          <div class="verified-status-banner" id="verifiedBanner">
            <i class="fa-solid fa-circle-check" id="bannerIcon"></i>
            <div class="banner-text-info">
              <h3 id="bannerTitle">Document Verified Successfully</h3>
              <p id="bannerSub">This is a valid document issued by Edurup Learning.</p>
            </div>
          </div>

          <!-- Certificate Canvas Card -->
          <div class="certificate-canvas-card" id="canvasCard">
            <!-- Corner Decorative Ribbons -->
            <div class="corner-ribbon-tl"></div>
            <div class="corner-ribbon-br"></div>

            <!-- QR Code Box -->
            <div class="canvas-qr-box">
              <svg viewBox="0 0 100 100" style="width: 100%; height: 100%;">
                <rect x="0" y="0" width="100" height="100" fill="#ffffff"/>
                <!-- Top-Left Target -->
                <rect x="6" y="6" width="28" height="28" fill="#0F172A"/>
                <rect x="12" y="12" width="16" height="16" fill="#ffffff"/>
                <rect x="16" y="16" width="8" height="8" fill="#0F172A"/>
                <!-- Top-Right Target -->
                <rect x="66" y="6" width="28" height="28" fill="#0F172A"/>
                <rect x="72" y="12" width="16" height="16" fill="#ffffff"/>
                <rect x="76" y="16" width="8" height="8" fill="#0F172A"/>
                <!-- Bottom-Left Target -->
                <rect x="6" y="66" width="28" height="28" fill="#0F172A"/>
                <rect x="12" y="72" width="16" height="16" fill="#ffffff"/>
                <rect x="16" y="76" width="8" height="8" fill="#0F172A"/>
                <!-- Data pattern blocks -->
                <rect x="42" y="10" width="8" height="8" fill="#0F172A"/>
                <rect x="48" y="24" width="8" height="8" fill="#0F172A"/>
                <rect x="40" y="40" width="20" height="20" fill="#2563EB"/>
                <rect x="44" y="44" width="12" height="12" fill="#ffffff"/>
                <rect x="48" y="48" width="4" height="4" fill="#2563EB"/>
                <rect x="68" y="44" width="8" height="8" fill="#0F172A"/>
                <rect x="80" y="52" width="12" height="6" fill="#0F172A"/>
                <rect x="68" y="68" width="10" height="10" fill="#0F172A"/>
                <rect x="82" y="82" width="8" height="8" fill="#0F172A"/>
                <rect x="16" y="44" width="8" height="8" fill="#0F172A"/>
                <rect x="26" y="52" width="6" height="6" fill="#0F172A"/>
              </svg>
            </div>

            <!-- Brand Header -->
            <div class="canvas-brand-header">
              <div class="canvas-brand-logo-icon">E</div>
              <div class="canvas-brand-titles">
                <h4>Edurup Learning</h4>
                <span>Learn • Practice • Internship</span>
              </div>
            </div>

            <!-- Title & Star -->
            <div class="canvas-cert-title-row">
              <h2 id="canvasTitle">Certificate of Completion</h2>
              <i class="fa-solid fa-star"></i>
            </div>

            <span class="canvas-subtext">This is to certify that</span>
            <h1 class="canvas-recipient-name" id="canvasStudentName">Ananya Kumar</h1>
            <span class="canvas-desc-text">has successfully completed the</span>
            <div class="canvas-course-title" id="canvasCourse">Data Analytics Course</div>
            <span class="canvas-meta-info" id="canvasMeta">Duration: 4 Months &nbsp;|&nbsp; Completed on: Nov 14, 2026</span>

            <!-- Signatures Row -->
            <div class="canvas-signatures-row">
              <div class="canvas-sig-col">
                <span class="canvas-sig-cursive">Rupesh Kumar</span>
                <span class="canvas-sig-name">Rupesh Kumar</span>
                <span class="canvas-sig-title">Director</span>
              </div>

              <div class="canvas-gold-seal">
                <i class="fa-solid fa-award"></i>
              </div>

              <div class="canvas-sig-col">
                <span class="canvas-sig-cursive">Sirija Devi</span>
                <span class="canvas-sig-name">Sirija Devi</span>
                <span class="canvas-sig-title">Authorized Signatory</span>
              </div>

              <span class="canvas-verif-pill-badge" id="canvasBadgeCode">Verification ID: EDU-CC-2026-0891</span>
            </div>

          </div>

          <!-- Document Details Card -->
          <div class="doc-details-card">
            <div class="doc-details-header">
              <i class="fa-regular fa-file-lines" style="color: #2563EB;"></i>
              <h3>Document Details</h3>
            </div>

            <div class="details-split-layout">
              <!-- Left Definition List -->
              <div class="definition-list-wrap">
                <div class="def-row">
                  <span class="def-label">Verification ID</span>
                  <span class="def-val" id="detVerifId">: EDU-CC-2026-0891</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Student Name</span>
                  <span class="def-val" id="detStudentName">: Ananya Kumar</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Document Type</span>
                  <span class="def-val" id="detDocType">: Course Certificate</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Course</span>
                  <span class="def-val" id="detCourse">: Data Analytics</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Duration</span>
                  <span class="def-val" id="detDuration">: 4 Months</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Completion Date</span>
                  <span class="def-val" id="detCompletionDate">: Nov 14, 2026</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Issue Date</span>
                  <span class="def-val" id="detIssueDate">: Nov 14, 2026</span>
                </div>
                <div class="def-row">
                  <span class="def-label">Status</span>
                  <span class="def-val valid-green" id="detStatus">: <i class="fa-solid fa-check"></i> Valid (Issued by Edurup Learning)</span>
                </div>
              </div>

              <!-- Right Actions Stack -->
              <div class="action-buttons-stack">
                <button class="btn-act-primary" onclick="downloadCertificatePDF()">
                  <i class="fa-solid fa-download"></i>
                  <span>Download Certificate</span>
                </button>
                <button class="btn-act-outline" onclick="copyVerificationLink()">
                  <i class="fa-solid fa-link"></i>
                  <span>Share Verification Link</span>
                </button>
                <button class="btn-act-outline" onclick="reportIssue()">
                  <i class="fa-regular fa-flag"></i>
                  <span>Report an Issue</span>
                </button>
              </div>
            </div>

          </div>

        </div>

      </div>

    </div>
  </main>

  <!-- Toast Notification -->
  <div class="toast-msg" id="toastMsg">
    <i class="fa-solid fa-circle-check" style="color: #22c55e;"></i>
    <span id="toastText">Action completed successfully</span>
  </div>

  <!-- ================= CLIENT JAVASCRIPT ================= -->
  <script>
    let activeModeTab = 'Certificate / Internship';
    let cachedRecent = [];
    let currentDocument = null;

    // Static fallback records from exact screenshot
    const fallbackRecords = [
      {
        order: 1,
        verificationId: 'EDU-CC-2026-0891',
        documentType: 'Course Certificate',
        typeIcon: 'fa-graduation-cap',
        typeColor: '#2563EB',
        studentName: 'Ananya Kumar',
        studentId: 'EDU-ST-1024',
        course: 'Data Analytics',
        duration: '4 Months',
        completionDate: 'Nov 14, 2026',
        issueDate: 'Nov 14, 2026',
        status: 'Valid',
        verifiedOn: 'Nov 23, 2026'
      },
      {
        order: 2,
        verificationId: 'EDU-IC-2026-0312',
        documentType: 'Internship Certificate',
        typeIcon: 'fa-briefcase',
        typeColor: '#10B981',
        studentName: 'Rahul Sharma',
        studentId: 'EDU-ST-1019',
        course: 'Data Science',
        duration: '3 Months',
        completionDate: 'Nov 13, 2026',
        issueDate: 'Nov 13, 2026',
        status: 'Valid',
        verifiedOn: 'Nov 22, 2026'
      },
      {
        order: 3,
        verificationId: 'EDU-LOR-2026-0261',
        documentType: 'LOR',
        typeIcon: 'fa-star',
        typeColor: '#8B5CF6',
        studentName: 'Priya Verma',
        studentId: 'EDU-ST-1033',
        course: 'Full Stack Developer',
        duration: '6 Months',
        completionDate: 'Nov 12, 2026',
        issueDate: 'Nov 12, 2026',
        status: 'Valid',
        verifiedOn: 'Nov 22, 2026'
      },
      {
        order: 4,
        verificationId: 'EDU-EL-2026-0118',
        documentType: 'Experience Letter',
        typeIcon: 'fa-file-lines',
        typeColor: '#F59E0B',
        studentName: 'Vikram Kumar',
        studentId: 'EDU-ST-1011',
        course: 'Digital Marketing',
        duration: '4 Months',
        completionDate: 'Nov 12, 2026',
        issueDate: 'Nov 12, 2026',
        status: 'Valid',
        verifiedOn: 'Nov 21, 2026'
      },
      {
        order: 5,
        verificationId: 'EDU-CC-2026-0890',
        documentType: 'Course Certificate',
        typeIcon: 'fa-graduation-cap',
        typeColor: '#2563EB',
        studentName: 'Sneha Murthy',
        studentId: 'EDU-ST-1045',
        course: 'Python Full Stack',
        duration: '5 Months',
        completionDate: 'Nov 11, 2026',
        issueDate: 'Nov 11, 2026',
        status: 'Valid',
        verifiedOn: 'Nov 21, 2026'
      }
    ];

    document.addEventListener('DOMContentLoaded', () => {
      fetchVerificationData();
    });

    async function fetchVerificationData() {
      try {
        const res = await fetch('/api/admin/verifications');
        if (res.ok) {
          const data = await res.json();
          if (data.success) {
            updateKpis(data.kpis);
            cachedRecent = data.recent && data.recent.length ? data.recent : fallbackRecords;
            renderRecentTable(cachedRecent);
            loadDocument(cachedRecent[0]);
            return;
          }
        }
      } catch (err) {
        console.warn('API error, falling back to embedded dataset:', err);
      }

      cachedRecent = fallbackRecords;
      renderRecentTable(cachedRecent);
      loadDocument(fallbackRecords[0]);
    }

    function updateKpis(kpis) {
      if (!kpis) return;
      if (document.getElementById('kpiTotal')) document.getElementById('kpiTotal').textContent = kpis.total || '4,892';
      if (document.getElementById('kpiValid')) document.getElementById('kpiValid').textContent = kpis.valid || '4,721';
      if (document.getElementById('kpiInvalid')) document.getElementById('kpiInvalid').textContent = kpis.invalid || '121';
      if (document.getElementById('kpiSuccessRate')) document.getElementById('kpiSuccessRate').textContent = kpis.successRate || '99.4%';
      if (document.getElementById('kpiLast7Days')) document.getElementById('kpiLast7Days').textContent = kpis.last7Days || '30';
    }

    function renderRecentTable(records) {
      const tbody = document.getElementById('recentTableBody');
      if (!tbody) return;
      tbody.innerHTML = '';

      records.forEach((rec, idx) => {
        const tr = document.createElement('tr');
        if (currentDocument && currentDocument.verificationId === rec.verificationId) {
          tr.className = 'active-row';
        }
        tr.onclick = () => {
          document.getElementById('verificationInputId').value = rec.verificationId;
          loadDocument(rec);
        };

        const icon = rec.typeIcon || (rec.documentType === 'Internship Certificate' ? 'fa-briefcase' : (rec.documentType === 'LOR' ? 'fa-star' : (rec.documentType === 'Experience Letter' ? 'fa-file-lines' : 'fa-graduation-cap')));
        const color = rec.typeColor || (rec.documentType === 'Internship Certificate' ? '#10B981' : (rec.documentType === 'LOR' ? '#8B5CF6' : (rec.documentType === 'Experience Letter' ? '#F59E0B' : '#2563EB')));

        tr.innerHTML = `
          <td style="font-weight: 600; color: #64748b;">${rec.order || (idx + 1)}</td>
          <td><span class="table-verif-code">${rec.verificationId}</span></td>
          <td>
            <span class="doc-type-cell">
              <i class="fa-solid ${icon}" style="color: ${color};"></i>
              <span>${rec.documentType}</span>
            </span>
          </td>
          <td style="font-weight: 600; color: #0f172a;">${rec.studentName}</td>
          <td><span class="status-valid-badge"><i class="fa-solid fa-check"></i> Valid</span></td>
          <td style="color: #64748b; font-size: 12px;">${rec.verifiedOn || 'Nov 23, 2026'}</td>
        `;

        tbody.appendChild(tr);
      });
    }

    function loadDocument(doc) {
      currentDocument = doc;

      // Update active table highlight
      const rows = document.querySelectorAll('#recentTableBody tr');
      rows.forEach(r => {
        if (r.innerHTML.includes(doc.verificationId)) r.classList.add('active-row');
        else r.classList.remove('active-row');
      });

      // Canvas preview
      if (document.getElementById('canvasStudentName')) document.getElementById('canvasStudentName').textContent = doc.studentName;
      if (document.getElementById('canvasCourse')) document.getElementById('canvasCourse').textContent = `${doc.course} Course`;
      if (document.getElementById('canvasTitle')) {
        if (doc.documentType === 'LOR') document.getElementById('canvasTitle').textContent = 'Letter of Recommendation';
        else if (doc.documentType === 'Internship Certificate') document.getElementById('canvasTitle').textContent = 'Certificate of Internship';
        else if (doc.documentType === 'Experience Letter') document.getElementById('canvasTitle').textContent = 'Experience Letter';
        else document.getElementById('canvasTitle').textContent = 'Certificate of Completion';
      }
      if (document.getElementById('canvasMeta')) {
        document.getElementById('canvasMeta').innerHTML = `Duration: ${doc.duration || '4 Months'} &nbsp;|&nbsp; Completed on: ${doc.completionDate || 'Nov 14, 2026'}`;
      }
      if (document.getElementById('canvasBadgeCode')) {
        document.getElementById('canvasBadgeCode').textContent = `Verification ID: ${doc.verificationId}`;
      }
      if (document.getElementById('chipSampleCode')) {
        document.getElementById('chipSampleCode').textContent = doc.verificationId;
      }

      // Details card
      if (document.getElementById('detVerifId')) document.getElementById('detVerifId').textContent = `: ${doc.verificationId}`;
      if (document.getElementById('detStudentName')) document.getElementById('detStudentName').textContent = `: ${doc.studentName}`;
      if (document.getElementById('detDocType')) document.getElementById('detDocType').textContent = `: ${doc.documentType}`;
      if (document.getElementById('detCourse')) document.getElementById('detCourse').textContent = `: ${doc.course}`;
      if (document.getElementById('detDuration')) document.getElementById('detDuration').textContent = `: ${doc.duration || '4 Months'}`;
      if (document.getElementById('detCompletionDate')) document.getElementById('detCompletionDate').textContent = `: ${doc.completionDate || 'Nov 14, 2026'}`;
      if (document.getElementById('detIssueDate')) document.getElementById('detIssueDate').textContent = `: ${doc.issueDate || 'Nov 14, 2026'}`;

      // Reset banner to green success
      const banner = document.getElementById('verifiedBanner');
      banner.style.background = '#f0fdf4';
      banner.style.borderColor = '#bbf7d0';
      document.getElementById('bannerIcon').className = 'fa-solid fa-circle-check';
      document.getElementById('bannerIcon').style.color = '#16a34a';
      document.getElementById('bannerTitle').textContent = 'Document Verified Successfully';
      document.getElementById('bannerTitle').style.color = '#15803d';
      document.getElementById('bannerSub').textContent = 'This is a valid document issued by Edurup Learning.';
      document.getElementById('bannerSub').style.color = '#166534';
    }

    async function handleVerifySubmit(e) {
      e.preventDefault();
      const code = document.getElementById('verificationInputId').value.trim();
      if (!code) return;

      try {
        const res = await fetch('/api/admin/verifications/verify', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ verificationId: code, documentType: activeModeTab })
        });

        if (res.ok) {
          const data = await res.json();
          if (data.success && data.document) {
            loadDocument(data.document);
            showToast(`Document #${code} verified successfully!`);
            return;
          }
        } else {
          // Document not found
          showInvalidDocument(code);
          return;
        }
      } catch (err) {
        console.warn('Backend verify error:', err);
      }

      // Fallback lookup
      const found = fallbackRecords.find(r => r.verificationId.toLowerCase() === code.toLowerCase());
      if (found) {
        loadDocument(found);
        showToast(`Document #${code} verified successfully!`);
      } else {
        showInvalidDocument(code);
      }
    }

    function showInvalidDocument(code) {
      const banner = document.getElementById('verifiedBanner');
      banner.style.background = '#fef2f2';
      banner.style.borderColor = '#fecaca';
      document.getElementById('bannerIcon').className = 'fa-solid fa-circle-xmark';
      document.getElementById('bannerIcon').style.color = '#dc2626';
      document.getElementById('bannerTitle').textContent = 'Document Verification Failed';
      document.getElementById('bannerTitle').style.color = '#991b1b';
      document.getElementById('bannerSub').textContent = `No authentic record found for ID: ${code}`;
      document.getElementById('bannerSub').style.color = '#b91c1c';
      showToast(`Verification failed: ID ${code} not found in system.`);
    }

    function switchVerifyTab(mode, btn) {
      activeModeTab = mode;
      document.querySelectorAll('.mode-tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      // Update sample placeholder based on mode
      const input = document.getElementById('verificationInputId');
      if (mode === 'Experience Letter') {
        input.value = 'EDU-EL-2026-0118';
      } else if (mode === 'LOR') {
        input.value = 'EDU-LOR-2026-0261';
      } else {
        input.value = 'EDU-CC-2026-0891';
      }
      handleVerifySubmit({ preventDefault: () => {} });
    }

    function downloadCertificatePDF() {
      showToast(`Downloading official Certificate PDF for ${currentDocument ? currentDocument.studentName : 'Student'}...`);
    }

    function copyVerificationLink() {
      const id = currentDocument ? currentDocument.verificationId : 'EDU-CC-2026-0891';
      const link = `${window.location.origin}/admin-verification.html?id=${id}`;
      navigator.clipboard.writeText(link).then(() => {
        showToast(`Verification link copied to clipboard!`);
      }).catch(() => {
        showToast(`Verification link: ${link}`);
      });
    }

    function reportIssue() {
      showToast('Support ticket opened for manual certificate audit.');
    }

    function handleGlobalSearch(e) {
      if (e.key === 'Enter') {
        const q = document.getElementById('topNavSearch').value.trim();
        if (q) {
          document.getElementById('verificationInputId').value = q;
          handleVerifySubmit({ preventDefault: () => {} });
        }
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

target_file = '/Users/riyasingh/Downloads/production_site/admin-verification.html'
with open(target_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Created {target_file} successfully!")
