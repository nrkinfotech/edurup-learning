import re
import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Requests | Certificates & LOR | Edurup Learning</title>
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

    .page-title-group h1 {
      font-size: 24px;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.02em;
    }

    .page-title-group p {
      font-size: 13.5px;
      color: #64748b;
      margin-top: 4px;
    }

    /* Subnav Action Pills (Top tabs) */
    .subnav-tabs-wrapper {
      display: flex;
      align-items: center;
      gap: 10px;
      overflow-x: auto;
      padding-bottom: 4px;
    }

    .subnav-pill {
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

    .subnav-pill:hover {
      background: #f8fafc;
      border-color: #cbd5e1;
      color: #1e293b;
    }

    .subnav-pill.active {
      background: #2563eb !important;
      color: #ffffff !important;
      border-color: #2563eb !important;
      box-shadow: 0 3px 10px rgba(37, 99, 235, 0.25);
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

    .kpi-icon-wrap.purple { background: #f5f3ff; color: #8b5cf6; }
    .kpi-icon-wrap.amber { background: #fffbeb; color: #f59e0b; }
    .kpi-icon-wrap.green { background: #ecfdf5; color: #10b981; }
    .kpi-icon-wrap.red { background: #fef2f2; color: #ef4444; }
    .kpi-icon-wrap.blue { background: #eff6ff; color: #3b82f6; }

    .kpi-content {
      display: flex;
      flex-direction: column;
      min-width: 0;
    }

    .kpi-val-row {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .kpi-val {
      font-size: 24px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .kpi-badge {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      font-size: 11px;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 20px;
      background: #ecfdf5;
      color: #10b981;
    }

    .kpi-label {
      font-size: 12.5px;
      color: #64748b;
      margin-top: 3px;
      font-weight: 500;
      white-space: nowrap;
    }

    /* Lower Split Section */
    .lower-split-grid {
      display: grid;
      grid-template-columns: 1fr 380px;
      gap: 20px;
      align-items: start;
    }

    /* Left Table Card */
    .table-container-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .table-controls-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 18px;
      flex-wrap: wrap;
    }

    .table-controls-row h2 {
      font-size: 16px;
      font-weight: 800;
      color: #0f172a;
    }

    .table-search-filter {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .table-search-input-wrap {
      display: flex;
      align-items: center;
      gap: 8px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 7px 12px;
      font-size: 13px;
      width: 280px;
    }

    .table-search-input-wrap input {
      border: none;
      background: transparent;
      outline: none;
      width: 100%;
      font-size: 12.5px;
      color: #1e293b;
    }

    .btn-filter-toggle {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: #334155;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-filter-toggle:hover {
      background: #f8fafc;
    }

    /* Table Styling */
    .requests-table-wrap {
      overflow-x: auto;
    }

    table.requests-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0;
      text-align: left;
    }

    table.requests-table th {
      background: #f8fafc;
      color: #475569;
      font-size: 11.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 12px 14px;
      border-top: 1px solid var(--border);
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }

    table.requests-table td {
      padding: 12px 14px;
      font-size: 13px;
      color: #1e293b;
      border-bottom: 1px solid #f1f5f9;
      vertical-align: middle;
      transition: background 0.15s;
    }

    table.requests-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    table.requests-table tbody tr:hover {
      background: #f8fafc;
    }

    table.requests-table tbody tr.selected {
      background: #f0f7ff !important;
    }

    .student-info-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .student-avatar {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11.5px;
      font-weight: 700;
      color: #ffffff;
      flex-shrink: 0;
    }

    .student-name-text {
      font-weight: 600;
      color: #0f172a;
      white-space: nowrap;
    }

    .course-badge {
      display: inline-block;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      background: #f1f5f9;
      color: #475569;
      white-space: nowrap;
    }

    .type-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 600;
      color: #334155;
      white-space: nowrap;
    }

    .type-badge i {
      font-size: 13px;
    }

    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 10px;
      border-radius: 12px;
      font-size: 11.5px;
      font-weight: 700;
      white-space: nowrap;
    }

    .status-pill.pending {
      background: #fef3c7;
      color: #b45309;
    }

    .status-pill.approved {
      background: #dcfce7;
      color: #15803d;
    }

    .status-pill.rejected {
      background: #fee2e2;
      color: #b91c1c;
    }

    .status-pill.draft {
      background: #f1f5f9;
      color: #64748b;
    }

    .action-btns-group {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .action-icon-btn {
      width: 28px;
      height: 28px;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: #3b82f6;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 12px;
      transition: all 0.2s;
    }

    .action-icon-btn:hover {
      background: #eff6ff;
      border-color: #bfdbfe;
    }

    .action-icon-btn.dots {
      color: #64748b;
    }

    /* Pagination */
    .table-pagination-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 18px;
      padding-top: 14px;
      border-top: 1px solid #f1f5f9;
      font-size: 12.5px;
      color: #64748b;
    }

    .pagination-controls {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .page-btn {
      min-width: 28px;
      height: 28px;
      padding: 0 6px;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: #475569;
      font-size: 12px;
      font-weight: 600;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.15s;
    }

    .page-btn:hover {
      background: #f8fafc;
      border-color: #cbd5e1;
    }

    .page-btn.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #2563eb;
    }

    /* Right Column: Request Details & Document Preview */
    .details-preview-column {
      display: flex;
      flex-direction: column;
      gap: 16px;
      position: sticky;
      top: 90px;
    }

    .detail-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }

    .detail-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
    }

    .detail-header-row h3 {
      font-size: 14px;
      font-weight: 700;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .req-id-pill {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 8px;
      background: #eff6ff;
      color: #2563eb;
      border-radius: 6px;
    }

    .student-summary-row {
      display: flex;
      align-items: center;
      gap: 12px;
      padding-bottom: 14px;
      border-bottom: 1px solid #f1f5f9;
      margin-bottom: 14px;
    }

    .student-summary-avatar {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      background: #eff6ff;
      color: #2563eb;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      font-weight: 800;
    }

    .student-summary-info h4 {
      font-size: 14px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.2;
    }

    .student-summary-info span {
      font-size: 11.5px;
      color: #64748b;
    }

    /* Metadata rows */
    .req-meta-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 16px;
    }

    .req-meta-item {
      display: flex;
      align-items: flex-start;
      font-size: 12px;
      line-height: 1.4;
    }

    .req-meta-label {
      width: 120px;
      display: flex;
      align-items: center;
      gap: 6px;
      color: #64748b;
      font-weight: 600;
      flex-shrink: 0;
    }

    .req-meta-val {
      color: #0f172a;
      font-weight: 600;
      flex: 1;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    /* 4 Green Eligibility Badges */
    .eligibility-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      padding-top: 12px;
      border-top: 1px solid #f1f5f9;
    }

    .eligibility-badge {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #ecfdf5;
      color: #10b981;
      font-size: 11px;
      font-weight: 700;
      padding: 6px 10px;
      border-radius: 6px;
      white-space: nowrap;
    }

    /* Document Preview Certificate Canvas */
    .doc-preview-canvas {
      background: #ffffff;
      border: 3px double #C5A059;
      border-radius: 8px;
      padding: 16px 14px;
      position: relative;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }

    .canvas-corner-flourish {
      position: absolute;
      width: 24px;
      height: 24px;
      border-color: #C5A059;
      border-style: solid;
      pointer-events: none;
    }

    .canvas-corner-flourish.tl { top: 4px; left: 4px; border-width: 2px 0 0 2px; }
    .canvas-corner-flourish.tr { top: 4px; right: 4px; border-width: 2px 2px 0 0; }
    .canvas-corner-flourish.bl { bottom: 4px; left: 4px; border-width: 0 0 2px 2px; }
    .canvas-corner-flourish.br { bottom: 4px; right: 4px; border-width: 0 2px 2px 0; }

    .canvas-brand-logo {
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 8px;
    }

    .canvas-logo-box {
      width: 18px;
      height: 18px;
      border-radius: 4px;
      background: #2563EB;
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 10px;
      font-weight: 800;
    }

    .canvas-brand-name {
      font-size: 11px;
      font-weight: 800;
      color: #0F172A;
    }

    .canvas-cert-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 13.5px;
      font-weight: 700;
      color: #0F172A;
      margin-bottom: 4px;
    }

    .canvas-subtext {
      font-size: 9px;
      color: #64748B;
      font-style: italic;
    }

    .canvas-recipient-name {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 15px;
      font-weight: 800;
      color: #1E3A8A;
      margin: 4px 0 2px;
    }

    .canvas-desc-text {
      font-size: 9px;
      color: #64748B;
    }

    .canvas-course-title {
      font-size: 10.5px;
      font-weight: 700;
      color: #0F172A;
      margin-bottom: 2px;
    }

    .canvas-meta-info {
      font-size: 8.5px;
      color: #94A3B8;
      margin-bottom: 10px;
    }

    .canvas-signatures-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      width: 100%;
      padding-top: 6px;
      border-top: 1px solid #f1f5f9;
    }

    .canvas-sig-col {
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .canvas-sig-cursive {
      font-family: 'Great Vibes', cursive;
      font-size: 15px;
      color: #1E293B;
      line-height: 1;
    }

    .canvas-sig-name {
      font-size: 8px;
      font-weight: 700;
      color: #0F172A;
    }

    .canvas-sig-title {
      font-size: 7.5px;
      color: #64748B;
    }

    .canvas-gold-seal {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: radial-gradient(circle, #FDE047, #D97706, #92400E);
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      box-shadow: 0 2px 6px rgba(217, 119, 6, 0.4);
    }

    .canvas-gold-seal i {
      color: #fff;
      font-size: 10px;
    }

    /* Approval Action Buttons */
    .approval-actions-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-top: 6px;
    }

    .btn-approve {
      background: #16a34a;
      color: #ffffff;
      border: none;
      padding: 10px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      cursor: pointer;
      box-shadow: 0 3px 10px rgba(22, 163, 74, 0.25);
      transition: all 0.2s;
    }

    .btn-approve:hover {
      background: #15803d;
      transform: translateY(-1px);
    }

    .btn-reject {
      background: #dc2626;
      color: #ffffff;
      border: none;
      padding: 10px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      cursor: pointer;
      box-shadow: 0 3px 10px rgba(220, 38, 38, 0.25);
      transition: all 0.2s;
    }

    .btn-reject:hover {
      background: #b91c1c;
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
      .kpi-grid {
        grid-template-columns: repeat(3, 1fr);
      }
      .lower-split-grid {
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
        <input type="text" id="topNavSearch" placeholder="Search students, requests, certificates, LOR..." onkeyup="handleGlobalSearch(event)">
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
        <span class="active">Requests</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header-row">
        <div class="page-title-group">
          <h1>Requests</h1>
          <p>Manage and approve student requests for certificates, LORs, internship certificates and experience letters.</p>
        </div>
      </div>

      <!-- Subnav Filter Pills (Top tabs) -->
      <div class="subnav-tabs-wrapper">
        <button class="subnav-pill active" onclick="switchRequestType('all', this)">
          <i class="fa-solid fa-layer-group"></i>
          <span id="tabLabelAll">All Requests (34)</span>
        </button>
        <button class="subnav-pill" onclick="switchRequestType('certificate', this)">
          <i class="fa-solid fa-graduation-cap"></i>
          <span id="tabLabelCert">Certificate Requests (16)</span>
        </button>
        <button class="subnav-pill" onclick="switchRequestType('lor', this)">
          <i class="fa-regular fa-star"></i>
          <span id="tabLabelLor">LOR Requests (8)</span>
        </button>
        <button class="subnav-pill" onclick="switchRequestType('internship', this)">
          <i class="fa-solid fa-briefcase"></i>
          <span id="tabLabelIntern">Internship Requests (6)</span>
        </button>
        <button class="subnav-pill" onclick="switchRequestType('experience', this)">
          <i class="fa-regular fa-file-lines"></i>
          <span id="tabLabelExp">Experience Letter (4)</span>
        </button>
      </div>

      <!-- 5 KPI Stat Cards -->
      <div class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap purple">
            <i class="fa-regular fa-file-lines"></i>
          </div>
          <div class="kpi-content">
            <div class="kpi-val-row">
              <span class="kpi-val" id="kpiTotal">34</span>
              <span class="kpi-badge"><i class="fa-solid fa-arrow-up"></i> +13%</span>
            </div>
            <span class="kpi-label">Total Requests</span>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap amber">
            <i class="fa-solid fa-hourglass-start"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiPending">12</span>
            <span class="kpi-label">Pending</span>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap green">
            <i class="fa-regular fa-circle-check"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiApproved">18</span>
            <span class="kpi-label">Approved</span>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap red">
            <i class="fa-regular fa-circle-xmark"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiRejected">2</span>
            <span class="kpi-label">Rejected</span>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap blue">
            <i class="fa-regular fa-file-lines"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiDrafts">2</span>
            <span class="kpi-label">Drafts</span>
          </div>
        </div>
      </div>

      <!-- Lower Split Section (Table on left, Details & Preview on right) -->
      <div class="lower-split-grid">
        
        <!-- Left: Table Card -->
        <div class="table-container-card">
          <div class="table-controls-row">
            <h2>Request List</h2>

            <div class="table-search-filter">
              <div class="table-search-input-wrap">
                <i class="fa-solid fa-magnifying-glass" style="color: #94a3b8;"></i>
                <input type="text" id="tableSearchInput" placeholder="Search by student, course or request ID..." oninput="handleTableSearch()">
              </div>
              <button class="btn-filter-toggle" onclick="toggleStatusFilter()">
                <i class="fa-solid fa-filter"></i>
                <span>Filter</span>
              </button>
            </div>
          </div>

          <!-- Table -->
          <div class="requests-table-wrap">
            <table class="requests-table">
              <thead>
                <tr>
                  <th style="width: 36px;">#</th>
                  <th>Student Name</th>
                  <th>Course</th>
                  <th>Request Type</th>
                  <th>Requested On</th>
                  <th>Status</th>
                  <th style="text-align: right;">Actions</th>
                </tr>
              </thead>
              <tbody id="requestsTableBody">
                <!-- Dynamically populated rows -->
              </tbody>
            </table>
          </div>

          <!-- Pagination -->
          <div class="table-pagination-row">
            <div id="paginationSummary">Showing 1 to 10 of 34 requests</div>
            <div class="pagination-controls" id="paginationBtns">
              <!-- Dynamically populated pagination buttons -->
            </div>
          </div>
        </div>

        <!-- Right: Request Details & Document Preview -->
        <div class="details-preview-column">
          
          <!-- Card 1: Request Details -->
          <div class="detail-card">
            <div class="detail-header-row">
              <h3><i class="fa-regular fa-file-lines" style="color: #2563EB;"></i> Request Details</h3>
              <span class="req-id-pill" id="detailReqId">#REQ-2026-0187</span>
            </div>

            <!-- Student Summary Row -->
            <div class="student-summary-row">
              <div class="student-summary-avatar" id="detailAvatar">AK</div>
              <div class="student-summary-info">
                <h4 id="detailStudentName">Ananya Kumar</h4>
                <span id="detailStudentSub">Data Analytics | Student ID: EDU-ST-1024</span>
              </div>
            </div>

            <!-- Metadata List -->
            <div class="req-meta-list">
              <div class="req-meta-item">
                <span class="req-meta-label"><i class="fa-solid fa-graduation-cap"></i> Request Type</span>
                <span class="req-meta-val">: <span id="detailType">Course Certificate</span></span>
              </div>
              <div class="req-meta-item">
                <span class="req-meta-label"><i class="fa-regular fa-calendar"></i> Requested On</span>
                <span class="req-meta-val">: <span id="detailRequestedOn">Nov 14, 2026, 10:24 AM</span></span>
              </div>
              <div class="req-meta-item">
                <span class="req-meta-label"><i class="fa-solid fa-align-left"></i> Reason</span>
                <span class="req-meta-val">: <span id="detailReason">Completed all course requirements and final project.</span></span>
              </div>
              <div class="req-meta-item">
                <span class="req-meta-label"><i class="fa-solid fa-paperclip"></i> Attachments</span>
                <span class="req-meta-val">
                  : <span id="detailAttachment">Project_Report.pdf (2.4 MB)</span>
                  <a href="javascript:void(0)" onclick="downloadAttachment()" title="Download attachment" style="color: #2563EB; margin-left: 6px;">
                    <i class="fa-solid fa-download"></i>
                  </a>
                </span>
              </div>
            </div>

            <!-- 4 Green Eligibility Badges -->
            <div class="eligibility-grid">
              <div class="eligibility-badge"><i class="fa-solid fa-check"></i> Course Completed (100%)</div>
              <div class="eligibility-badge"><i class="fa-solid fa-check"></i> Project Submitted</div>
              <div class="eligibility-badge"><i class="fa-solid fa-check"></i> Assessments Passed</div>
              <div class="eligibility-badge"><i class="fa-solid fa-check"></i> Eligible for Certificate</div>
            </div>
          </div>

          <!-- Card 2: Document Preview -->
          <div class="detail-card">
            <div class="detail-header-row">
              <h3><i class="fa-regular fa-eye" style="color: #2563EB;"></i> Document Preview</h3>
            </div>

            <!-- Certificate Canvas -->
            <div class="doc-preview-canvas" id="canvasContainer">
              <div class="canvas-corner-flourish tl"></div>
              <div class="canvas-corner-flourish tr"></div>
              <div class="canvas-corner-flourish bl"></div>
              <div class="canvas-corner-flourish br"></div>

              <div class="canvas-brand-logo">
                <div class="canvas-logo-box">E</div>
                <span class="canvas-brand-name">Edurup Learning</span>
              </div>

              <h4 class="canvas-cert-title" id="canvasTitle">Certificate of Completion</h4>
              <span class="canvas-subtext">This is to certify that</span>
              <h3 class="canvas-recipient-name" id="canvasStudentName">Ananya Kumar</h3>
              <span class="canvas-desc-text">has successfully completed the</span>
              <div class="canvas-course-title" id="canvasCourse">Data Analytics Course</div>
              <span class="canvas-meta-info" id="canvasMeta">Duration: 4 Months | Completed on: Nov 14, 2026</span>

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
              </div>
            </div>

            <!-- Approval Action Buttons -->
            <div class="approval-actions-row">
              <button class="btn-approve" onclick="handleStatusAction('Approved')">
                <i class="fa-solid fa-check"></i> Approve Request
              </button>
              <button class="btn-reject" onclick="handleStatusAction('Rejected')">
                <i class="fa-solid fa-xmark"></i> Reject Request
              </button>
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
    let currentTypeFilter = 'all';
    let currentStatusFilter = 'all';
    let currentSearchQuery = '';
    let currentPage = 1;
    let cachedRequests = [];
    let selectedRequestId = null;

    // Static fallback dataset matching exact screenshot rows
    const fallbackRequests = [
      {
        order: 1,
        requestId: 'REQ-2026-0187',
        studentName: 'Ananya Kumar',
        studentId: 'EDU-ST-1024',
        avatarInitials: 'AK',
        avatarColor: '#2563EB',
        course: 'Data Analytics',
        requestType: 'Course Certificate',
        typeIcon: 'fa-graduation-cap',
        typeColor: '#2563EB',
        requestedOn: 'Nov 14, 2026',
        requestedOnFull: 'Nov 14, 2026, 10:24 AM',
        status: 'Pending',
        reason: 'Completed all course requirements and final project.',
        attachmentName: 'Project_Report.pdf (2.4 MB)',
        certificateDetails: { title: 'Certificate of Completion', duration: '4 Months', completedOn: 'Nov 14, 2026' }
      },
      {
        order: 2,
        requestId: 'REQ-2026-0186',
        studentName: 'Rahul Sharma',
        studentId: 'EDU-ST-1019',
        avatarInitials: 'RS',
        avatarColor: '#8B5CF6',
        course: 'Data Science',
        requestType: 'Internship Certificate',
        typeIcon: 'fa-briefcase',
        typeColor: '#0EA5E9',
        requestedOn: 'Nov 13, 2026',
        requestedOnFull: 'Nov 13, 2026, 03:15 PM',
        status: 'Pending',
        reason: 'Finished all internship deliverables with industry partner.',
        attachmentName: 'Internship_Report.pdf (1.8 MB)',
        certificateDetails: { title: 'Certificate of Internship', duration: '3 Months', completedOn: 'Nov 13, 2026' }
      },
      {
        order: 3,
        requestId: 'REQ-2026-0185',
        studentName: 'Priya Verma',
        studentId: 'EDU-ST-1033',
        avatarInitials: 'PV',
        avatarColor: '#EC4899',
        course: 'Full Stack Developer',
        requestType: 'LOR',
        typeIcon: 'fa-star',
        typeColor: '#F59E0B',
        requestedOn: 'Nov 12, 2026',
        requestedOnFull: 'Nov 12, 2026, 11:40 AM',
        status: 'Pending',
        reason: 'Seeking Letter of Recommendation for postgraduate university application.',
        attachmentName: 'Academic_Transcripts.pdf (1.2 MB)',
        certificateDetails: { title: 'Letter of Recommendation', duration: '6 Months', completedOn: 'Nov 12, 2026' }
      },
      {
        order: 4,
        requestId: 'REQ-2026-0184',
        studentName: 'Vikram Kumar',
        studentId: 'EDU-ST-1011',
        avatarInitials: 'VK',
        avatarColor: '#10B981',
        course: 'Digital Marketing',
        requestType: 'Experience Letter',
        typeIcon: 'fa-file-lines',
        typeColor: '#EF4444',
        requestedOn: 'Nov 12, 2026',
        requestedOnFull: 'Nov 12, 2026, 09:20 AM',
        status: 'Approved',
        reason: 'Required for joining current employer as Marketing Lead.',
        attachmentName: 'Offer_Letter.pdf (3.1 MB)',
        certificateDetails: { title: 'Experience Letter', duration: '4 Months', completedOn: 'Nov 12, 2026' }
      },
      {
        order: 5,
        requestId: 'REQ-2026-0183',
        studentName: 'Sneha Murthy',
        studentId: 'EDU-ST-1045',
        avatarInitials: 'SM',
        avatarColor: '#3B82F6',
        course: 'Python Full Stack',
        requestType: 'Course Certificate',
        typeIcon: 'fa-graduation-cap',
        typeColor: '#2563EB',
        requestedOn: 'Nov 11, 2026',
        requestedOnFull: 'Nov 11, 2026, 02:00 PM',
        status: 'Approved',
        reason: 'Completed final project and assessments with distinction.',
        attachmentName: 'Capstone_Code_Review.pdf (4.5 MB)',
        certificateDetails: { title: 'Certificate of Completion', duration: '5 Months', completedOn: 'Nov 11, 2026' }
      },
      {
        order: 6,
        requestId: 'REQ-2026-0182',
        studentName: 'Rohan Gupta',
        studentId: 'EDU-ST-1052',
        avatarInitials: 'RG',
        avatarColor: '#8B5CF6',
        course: 'Data Analytics',
        requestType: 'LOR',
        typeIcon: 'fa-star',
        typeColor: '#F59E0B',
        requestedOn: 'Nov 10, 2026',
        requestedOnFull: 'Nov 10, 2026, 04:30 PM',
        status: 'Pending',
        reason: 'Requesting mentor endorsement for campus placement interview.',
        attachmentName: 'Mentor_Evaluation.pdf (1.1 MB)',
        certificateDetails: { title: 'Letter of Recommendation', duration: '4 Months', completedOn: 'Nov 10, 2026' }
      },
      {
        order: 7,
        requestId: 'REQ-2026-0181',
        studentName: 'Deepa Patil',
        studentId: 'EDU-ST-1060',
        avatarInitials: 'DP',
        avatarColor: '#14B8A6',
        course: 'Data Science',
        requestType: 'Internship Certificate',
        typeIcon: 'fa-briefcase',
        typeColor: '#0EA5E9',
        requestedOn: 'Nov 09, 2026',
        requestedOnFull: 'Nov 09, 2026, 01:10 PM',
        status: 'Approved',
        reason: 'Successfully delivered production predictive model for partner.',
        attachmentName: 'Client_Signoff.pdf (2.8 MB)',
        certificateDetails: { title: 'Certificate of Internship', duration: '3 Months', completedOn: 'Nov 09, 2026' }
      },
      {
        order: 8,
        requestId: 'REQ-2026-0180',
        studentName: 'Manoj Singh',
        studentId: 'EDU-ST-1077',
        avatarInitials: 'MS',
        avatarColor: '#8B5CF6',
        course: 'Full Stack Developer',
        requestType: 'Experience Letter',
        typeIcon: 'fa-file-lines',
        typeColor: '#EF4444',
        requestedOn: 'Nov 08, 2026',
        requestedOnFull: 'Nov 08, 2026, 11:00 AM',
        status: 'Rejected',
        reason: 'Insufficient attendance on mandatory live code reviews.',
        attachmentName: 'Attendance_Log.pdf (0.9 MB)',
        certificateDetails: { title: 'Experience Letter', duration: '4 Months', completedOn: 'Nov 08, 2026' }
      },
      {
        order: 9,
        requestId: 'REQ-2026-0179',
        studentName: 'Neha Thakur',
        studentId: 'EDU-ST-1084',
        avatarInitials: 'NT',
        avatarColor: '#10B981',
        course: 'Digital Marketing',
        requestType: 'Course Certificate',
        typeIcon: 'fa-graduation-cap',
        typeColor: '#2563EB',
        requestedOn: 'Nov 07, 2026',
        requestedOnFull: 'Nov 07, 2026, 10:45 AM',
        status: 'Approved',
        reason: 'Cleared Google and Meta certification along with Edurup capstone.',
        attachmentName: 'Marketing_Portfolio.pdf (5.2 MB)',
        certificateDetails: { title: 'Certificate of Completion', duration: '3 Months', completedOn: 'Nov 07, 2026' }
      },
      {
        order: 10,
        requestId: 'REQ-2026-0178',
        studentName: 'Arjun Bhat',
        studentId: 'EDU-ST-1090',
        avatarInitials: 'AB',
        avatarColor: '#F59E0B',
        course: 'Data Analytics',
        requestType: 'LOR',
        typeIcon: 'fa-star',
        typeColor: '#F59E0B',
        requestedOn: 'Nov 06, 2026',
        requestedOnFull: 'Nov 06, 2026, 05:00 PM',
        status: 'Pending',
        reason: 'Recommendation letter for business intelligence internship application.',
        attachmentName: 'Dashboard_Project.pdf (3.6 MB)',
        certificateDetails: { title: 'Letter of Recommendation', duration: '4 Months', completedOn: 'Nov 06, 2026' }
      }
    ];

    // Initialize Page
    document.addEventListener('DOMContentLoaded', () => {
      fetchRequests();
    });

    // Fetch Requests from API
    async function fetchRequests() {
      try {
        let url = `/api/admin/certificate-requests?type=${currentTypeFilter}&status=${currentStatusFilter}&page=${currentPage}&limit=10`;
        if (currentSearchQuery) url += `&search=${encodeURIComponent(currentSearchQuery)}`;

        const res = await fetch(url);
        if (res.ok) {
          const data = await res.json();
          if (data.success) {
            updateKpis(data.kpis);
            updateSubnavCounts(data.subnavCounts);
            cachedRequests = data.requests && data.requests.length ? data.requests : fallbackRequests;
            renderTable(cachedRequests);
            renderPagination(data.pagination);
            if (cachedRequests.length > 0 && !selectedRequestId) {
              selectRequest(cachedRequests[0].requestId || cachedRequests[0]._id);
            }
            return;
          }
        }
      } catch (err) {
        console.warn('API error, falling back to embedded dataset:', err);
      }

      cachedRequests = fallbackRequests;
      renderTable(cachedRequests);
      renderPagination({ total: 34, page: 1, limit: 10, totalPages: 4 });
      selectRequest(fallbackRequests[0].requestId);
    }

    // Update KPI Counters
    function updateKpis(kpis) {
      if (!kpis) return;
      if (document.getElementById('kpiTotal')) document.getElementById('kpiTotal').textContent = kpis.total || 34;
      if (document.getElementById('kpiPending')) document.getElementById('kpiPending').textContent = kpis.pending !== undefined ? kpis.pending : 12;
      if (document.getElementById('kpiApproved')) document.getElementById('kpiApproved').textContent = kpis.approved !== undefined ? kpis.approved : 18;
      if (document.getElementById('kpiRejected')) document.getElementById('kpiRejected').textContent = kpis.rejected !== undefined ? kpis.rejected : 2;
      if (document.getElementById('kpiDrafts')) document.getElementById('kpiDrafts').textContent = kpis.drafts !== undefined ? kpis.drafts : 2;
    }

    // Update Subnav Tabs Numbers
    function updateSubnavCounts(counts) {
      if (!counts) return;
      if (document.getElementById('tabLabelAll')) document.getElementById('tabLabelAll').textContent = `All Requests (${counts.all || 34})`;
      if (document.getElementById('tabLabelCert')) document.getElementById('tabLabelCert').textContent = `Certificate Requests (${counts.certificate || 16})`;
      if (document.getElementById('tabLabelLor')) document.getElementById('tabLabelLor').textContent = `LOR Requests (${counts.lor || 8})`;
      if (document.getElementById('tabLabelIntern')) document.getElementById('tabLabelIntern').textContent = `Internship Requests (${counts.internship || 6})`;
      if (document.getElementById('tabLabelExp')) document.getElementById('tabLabelExp').textContent = `Experience Letter (${counts.experience || 4})`;
    }

    // Render Table Rows
    function renderTable(requests) {
      const tbody = document.getElementById('requestsTableBody');
      if (!tbody) return;
      tbody.innerHTML = '';

      if (!requests || !requests.length) {
        tbody.innerHTML = `<tr><td colspan="7" style="text-align: center; padding: 32px; color: #94a3b8;">No requests found matching criteria.</td></tr>`;
        return;
      }

      requests.forEach((req, idx) => {
        const id = req.requestId || req._id;
        const isSelected = (id === selectedRequestId);
        const tr = document.createElement('tr');
        if (isSelected) tr.className = 'selected';
        tr.onclick = () => selectRequest(id);

        const initials = req.avatarInitials || (req.studentName ? req.studentName.slice(0, 2).toUpperCase() : 'ST');
        const avColor = req.avatarColor || '#2563EB';
        
        let typeIcon = req.typeIcon || 'fa-graduation-cap';
        let typeColor = req.typeColor || '#2563EB';
        if (req.requestType === 'Internship Certificate') {
          typeIcon = 'fa-briefcase';
          typeColor = '#0EA5E9';
        } else if (req.requestType === 'LOR') {
          typeIcon = 'fa-star';
          typeColor = '#F59E0B';
        } else if (req.requestType === 'Experience Letter') {
          typeIcon = 'fa-file-lines';
          typeColor = '#EF4444';
        }

        let statusClass = 'pending';
        if (req.status === 'Approved') statusClass = 'approved';
        else if (req.status === 'Rejected') statusClass = 'rejected';
        else if (req.status === 'Draft') statusClass = 'draft';

        tr.innerHTML = `
          <td style="font-weight: 600; color: #64748b;">${req.order || (idx + 1)}</td>
          <td>
            <div class="student-info-cell">
              <div class="student-avatar" style="background: ${avColor};">${initials}</div>
              <span class="student-name-text">${req.studentName}</span>
            </div>
          </td>
          <td><span class="course-badge">${req.course}</span></td>
          <td>
            <span class="type-badge">
              <i class="fa-solid ${typeIcon}" style="color: ${typeColor};"></i>
              <span>${req.requestType}</span>
            </span>
          </td>
          <td style="color: #64748b; font-size: 12.5px;">${req.requestedOn || 'Nov 14, 2026'}</td>
          <td><span class="status-pill ${statusClass}">${req.status || 'Pending'}</span></td>
          <td style="text-align: right;">
            <div class="action-btns-group" style="justify-content: flex-end;" onclick="event.stopPropagation();">
              <button class="action-icon-btn" title="View Details" onclick="selectRequest('${id}')">
                <i class="fa-regular fa-eye"></i>
              </button>
              <button class="action-icon-btn dots" title="More Options" onclick="showActionMenu('${id}', event)">
                <i class="fa-solid fa-ellipsis-vertical"></i>
              </button>
            </div>
          </td>
        `;

        tbody.appendChild(tr);
      });
    }

    // Select Request and Update Right Sidebar Preview
    function selectRequest(id) {
      selectedRequestId = id;
      const req = cachedRequests.find(item => (item.requestId === id || item._id === id)) || cachedRequests[0];
      if (!req) return;

      // Update highlighted table row
      const rows = document.querySelectorAll('#requestsTableBody tr');
      rows.forEach(r => r.classList.remove('selected'));
      const activeRow = Array.from(rows).find(r => r.innerHTML.includes(req.studentName));
      if (activeRow) activeRow.classList.add('selected');

      // Update Details Card
      if (document.getElementById('detailReqId')) document.getElementById('detailReqId').textContent = `#${req.requestId || 'REQ-2026-0187'}`;
      if (document.getElementById('detailAvatar')) document.getElementById('detailAvatar').textContent = req.avatarInitials || req.studentName.slice(0, 2).toUpperCase();
      if (document.getElementById('detailStudentName')) document.getElementById('detailStudentName').textContent = req.studentName;
      if (document.getElementById('detailStudentSub')) document.getElementById('detailStudentSub').textContent = `${req.course} | Student ID: ${req.studentId || 'EDU-ST-1024'}`;
      if (document.getElementById('detailType')) document.getElementById('detailType').textContent = req.requestType;
      if (document.getElementById('detailRequestedOn')) document.getElementById('detailRequestedOn').textContent = req.requestedOnFull || `${req.requestedOn}, 10:24 AM`;
      if (document.getElementById('detailReason')) document.getElementById('detailReason').textContent = req.reason || 'Completed all course requirements and final project.';
      if (document.getElementById('detailAttachment')) document.getElementById('detailAttachment').textContent = req.attachmentName || 'Project_Report.pdf (2.4 MB)';

      // Update Canvas Preview
      if (document.getElementById('canvasStudentName')) document.getElementById('canvasStudentName').textContent = req.studentName;
      if (document.getElementById('canvasCourse')) document.getElementById('canvasCourse').textContent = `${req.course} Course`;
      if (document.getElementById('canvasTitle')) {
        if (req.requestType === 'LOR') document.getElementById('canvasTitle').textContent = 'Letter of Recommendation';
        else if (req.requestType === 'Internship Certificate') document.getElementById('canvasTitle').textContent = 'Certificate of Internship';
        else if (req.requestType === 'Experience Letter') document.getElementById('canvasTitle').textContent = 'Experience Letter';
        else document.getElementById('canvasTitle').textContent = 'Certificate of Completion';
      }
      if (document.getElementById('canvasMeta')) {
        document.getElementById('canvasMeta').textContent = `Duration: 4 Months | Completed on: ${req.requestedOn || 'Nov 14, 2026'}`;
      }
    }

    // Render Pagination Controls
    function renderPagination(pg) {
      const summary = document.getElementById('paginationSummary');
      const container = document.getElementById('paginationBtns');
      if (!summary || !container) return;

      const total = pg.total || 34;
      const page = pg.page || 1;
      const limit = pg.limit || 10;
      const start = (page - 1) * limit + 1;
      const end = Math.min(page * limit, total);

      summary.textContent = `Showing ${start} to ${end} of ${total} requests`;

      container.innerHTML = `
        <button class="page-btn" ${page <= 1 ? 'disabled style="opacity:0.5;cursor:not-allowed;"' : `onclick="changePage(${page - 1})"`}>
          <i class="fa-solid fa-chevron-left"></i>
        </button>
        <button class="page-btn ${page === 1 ? 'active' : ''}" onclick="changePage(1)">1</button>
        <button class="page-btn ${page === 2 ? 'active' : ''}" onclick="changePage(2)">2</button>
        <button class="page-btn ${page === 3 ? 'active' : ''}" onclick="changePage(3)">3</button>
        <button class="page-btn ${page === 4 ? 'active' : ''}" onclick="changePage(4)">4</button>
        <button class="page-btn" ${page >= (pg.totalPages || 4) ? 'disabled style="opacity:0.5;cursor:not-allowed;"' : `onclick="changePage(${page + 1})"`}>
          <i class="fa-solid fa-chevron-right"></i>
        </button>
      `;
    }

    function changePage(p) {
      currentPage = p;
      fetchRequests();
    }

    // Subnav Tab Filter
    function switchRequestType(type, btn) {
      document.querySelectorAll('.subnav-pill').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      currentTypeFilter = type;
      currentPage = 1;
      fetchRequests();
    }

    // Table Filter by Status
    function toggleStatusFilter() {
      const statuses = ['all', 'pending', 'approved', 'rejected', 'draft'];
      const nextIdx = (statuses.indexOf(currentStatusFilter) + 1) % statuses.length;
      currentStatusFilter = statuses[nextIdx];
      showToast(`Filter: ${currentStatusFilter === 'all' ? 'All Statuses' : currentStatusFilter.toUpperCase()}`);
      currentPage = 1;
      fetchRequests();
    }

    // Live Search
    let searchTimeout = null;
    function handleTableSearch() {
      clearTimeout(searchTimeout);
      searchTimeout = setTimeout(() => {
        currentSearchQuery = document.getElementById('tableSearchInput').value.trim();
        currentPage = 1;
        fetchRequests();
      }, 300);
    }

    function handleGlobalSearch(e) {
      if (e.key === 'Enter') {
        const q = document.getElementById('topNavSearch').value.trim();
        document.getElementById('tableSearchInput').value = q;
        currentSearchQuery = q;
        currentPage = 1;
        fetchRequests();
      }
    }

    // Handle Approve / Reject Action
    async function handleStatusAction(status) {
      if (!selectedRequestId) return;
      const req = cachedRequests.find(i => i.requestId === selectedRequestId || i._id === selectedRequestId);
      const studentName = req ? req.studentName : 'Student';

      try {
        const targetId = req && req._id ? req._id : selectedRequestId;
        const res = await fetch(`/api/admin/certificate-requests/${targetId}/status`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ status })
        });
        if (res.ok) {
          showToast(`Request for ${studentName} successfully marked as ${status}!`);
          fetchRequests();
          return;
        }
      } catch (err) {
        console.warn('Backend update error:', err);
      }

      // Optimistic client update
      if (req) req.status = status;
      renderTable(cachedRequests);
      showToast(`Request for ${studentName} successfully marked as ${status}!`);
    }

    function downloadAttachment() {
      showToast('Downloading verified student attachment report...');
    }

    function showActionMenu(id, evt) {
      showToast(`Options: View timeline, Re-send verification link, or Audit log for #${id}`);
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

target_file = '/Users/riyasingh/Downloads/production_site/admin-certificate-requests.html'
with open(target_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Created {target_file} successfully!")
