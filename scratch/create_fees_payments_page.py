import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fees & Payments | Finance | Edurup Learning</title>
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
      --warning: #D97706;
      --warning-light: #FEF3C7;
      --danger: #DC2626;
      --danger-light: #FEE2E2;
      --rose: #E11D48;
      --rose-light: #FFE4E6;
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

    .header-left {
      display: flex;
      align-items: center;
      gap: 16px;
    }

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

    .search-bar-wrap {
      position: relative;
      width: 440px;
      max-width: 100%;
    }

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
      transition: all 0.2s ease;
      outline: none;
    }

    .search-bar-wrap input:focus {
      background: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }

    .header-right {
      display: flex;
      align-items: center;
      gap: 18px;
    }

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
      transition: all 0.2s;
    }

    .header-icon-btn:hover {
      background: var(--bg-body);
      color: var(--text-main);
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
      transition: background 0.2s;
    }

    .user-profile:hover {
      background: #F1F5F9;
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

    .user-info {
      line-height: 1.25;
    }

    .user-info .name {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .user-info .role {
      font-size: 11px;
      font-weight: 500;
      color: var(--text-muted);
    }

    /* ---------------- PAGE CONTENT ---------------- */
    .page-content {
      padding: 20px 28px 48px;
      max-width: 1580px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* Breadcrumbs */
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
      transition: color 0.2s;
    }

    .breadcrumbs a:hover {
      color: var(--primary);
    }

    .breadcrumbs .sep {
      font-size: 10px;
      color: var(--text-sub);
    }

    .breadcrumbs .current {
      color: var(--primary);
      font-weight: 600;
    }

    /* Page Title Row */
    .page-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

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
      font-size: 17px;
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

    .header-controls {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .period-select-wrap {
      position: relative;
      display: inline-flex;
      align-items: center;
    }

    .period-select-wrap i {
      position: absolute;
      left: 12px;
      color: var(--text-muted);
      font-size: 13px;
      pointer-events: none;
    }

    .period-select {
      padding: 9px 14px 9px 34px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      outline: none;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 16px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      border-radius: 10px;
      border: none;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
    }

    .btn-primary:hover {
      background: var(--primary-hover);
      transform: translateY(-1px);
    }

    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      border-radius: 10px;
      border: 1px solid var(--border);
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-outline:hover {
      background: #F8FAFC;
      border-color: #CBD5E1;
    }

    /* ---------------- 6 KPI CARDS ROW ---------------- */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 12px;
    }

    @media (max-width: 1360px) {
      .kpi-grid {
        grid-template-columns: repeat(3, 1fr);
      }
    }

    @media (max-width: 768px) {
      .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 13px 14px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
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
    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-purple { background: #F3E8FF; color: #9333EA; }
    .kpi-rose { background: #FFE4E6; color: #E11D48; }

    .kpi-body {
      min-width: 0;
    }

    .kpi-val {
      font-size: 17px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.15;
    }

    .kpi-lbl {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .kpi-sub {
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-sub);
    }

    /* ---------------- SUB-NAV TABS ---------------- */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 10px;
    }

    @media (max-width: 1100px) {
      .subnav-tabs {
        grid-template-columns: repeat(3, 1fr);
      }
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

    .subnav-tab:hover {
      background: #F8FAFC;
      border-color: #CBD5E1;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- MAIN 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.95fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) {
      .workspace-grid {
        grid-template-columns: 1fr;
      }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    /* Filter Bar inside Left Panel */
    .filter-bar {
      display: grid;
      grid-template-columns: repeat(5, minmax(110px, 1fr)) 1.6fr;
      gap: 10px;
      margin-bottom: 14px;
      align-items: end;
    }

    @media (max-width: 1000px) {
      .filter-bar {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .filter-col {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .filter-col label {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .filter-select, .filter-input {
      width: 100%;
      padding: 7px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #FFFFFF;
      color: var(--text-main);
      font-weight: 500;
      outline: none;
    }

    .filter-search-wrap {
      position: relative;
    }

    .filter-search-wrap i {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 12px;
      color: var(--text-sub);
    }

    .filter-search-wrap input {
      width: 100%;
      padding: 7px 10px 7px 30px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      background: #F8FAFC;
      outline: none;
    }

    .filter-search-wrap input:focus {
      background: #FFFFFF;
      border-color: var(--primary);
    }

    /* Student Fees Table */
    .table-wrap {
      overflow-x: auto;
      border-top: 1px solid var(--border-light);
    }

    .fees-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .fees-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .fees-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .fees-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    .fees-table tbody tr:hover {
      background: #F8FAFC;
    }

    .fees-table tbody tr.row-selected {
      background: #EFF6FF;
    }

    .student-cell {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .stu-avatar {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      font-size: 11px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .stu-name {
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.2;
    }

    .stu-id {
      font-size: 10.5px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .course-pill {
      display: inline-block;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 600;
    }

    .status-badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
    }

    .st-fully-paid { background: #DCFCE7; color: #15803D; }
    .st-partial { background: #FEF3C7; color: #B45309; }
    .st-pending { background: #FEE2E2; color: #DC2626; }

    .action-icons {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: var(--text-muted);
    }

    .action-icon-btn {
      background: none;
      border: none;
      color: var(--primary);
      cursor: pointer;
      font-size: 13px;
      padding: 2px;
    }

    .action-more-btn {
      background: none;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 13px;
    }

    /* Pagination */
    .pagination-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 14px;
      font-size: 12px;
      color: var(--text-muted);
      flex-wrap: wrap;
      gap: 10px;
    }

    .page-btns {
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .page-btn {
      min-width: 28px;
      height: 28px;
      padding: 0 7px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }

    .page-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }

    /* ---------------- RIGHT PANEL: STUDENT PAYMENT DETAILS ---------------- */
    .details-header {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 14px;
    }

    .details-header i {
      color: var(--primary);
    }

    .details-profile-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 14px;
    }

    .details-profile-left {
      display: flex;
      align-items: center;
      gap: 11px;
    }

    .details-avatar-lg {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: #DBEAFE;
      color: #2563EB;
      font-size: 15px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .details-name {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .details-id {
      font-size: 11.5px;
      color: var(--text-muted);
    }

    .details-meta-grid {
      display: flex;
      flex-direction: column;
      gap: 6px;
      font-size: 12px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 14px;
    }

    .meta-row {
      display: grid;
      grid-template-columns: 95px 12px 1fr;
      align-items: center;
    }

    .meta-k {
      color: var(--text-muted);
      font-weight: 500;
    }

    .meta-v {
      color: var(--text-main);
      font-weight: 700;
    }

    .section-mini-title {
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 10px;
    }

    .section-mini-title i {
      color: var(--primary);
    }

    .summary-box {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 16px;
    }

    .sum-line {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }

    .sum-left {
      display: flex;
      align-items: center;
      gap: 7px;
      color: var(--text-muted);
      font-weight: 600;
    }

    .sum-right {
      font-weight: 800;
      color: var(--text-main);
    }

    .sum-right.green { color: #16A34A; }
    .sum-right.amber { color: #D97706; }

    .inst-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 11.5px;
      margin-bottom: 16px;
    }

    .inst-table th {
      color: var(--text-muted);
      font-weight: 600;
      padding: 6px 4px;
      border-bottom: 1px solid var(--border);
      text-align: left;
    }

    .inst-table td {
      padding: 8px 4px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 600;
    }

    .inst-badge-paid {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 10.5px;
      font-weight: 700;
    }

    .inst-badge-pending {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      background: #FEF3C7;
      color: #B45309;
      font-size: 10.5px;
      font-weight: 700;
    }

    .details-actions-row {
      display: grid;
      grid-template-columns: 1fr 1.15fr 1.15fr;
      gap: 8px;
    }

    .btn-mini-blue {
      padding: 8px 10px;
      border-radius: 8px;
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
    }

    .btn-mini-outline {
      padding: 8px 8px;
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--text-main);
      border: 1px solid var(--border);
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
    }

    .btn-mini-outline:hover {
      background: #F8FAFC;
    }

    /* ---------------- MODALS ---------------- */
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

    .modal-overlay.open {
      display: flex;
    }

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

    .modal-head h3 {
      font-size: 15.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .btn-modal-close {
      background: none;
      border: none;
      font-size: 17px;
      color: var(--text-muted);
      cursor: pointer;
    }

    .modal-body {
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .form-group label {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .form-input {
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      outline: none;
    }

    .modal-footer {
      padding: 14px 20px;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: flex-end;
      gap: 10px;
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
          <input type="text" id="topSearchInput" placeholder="Search students, payments, transaction ID..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('386 pending student installments tracked')" title="Notifications">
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
        <span class="current">Fees & Payments</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-wallet"></i>
          </div>
          <div class="page-title-text">
            <h1>Fees & Payments</h1>
            <p>Track student fees, installments, collections and outstanding payments.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" id="periodFilter" onchange="showToast('Viewing period: ' + this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="openPaymentModal()">
            <i class="fa-solid fa-plus"></i> Add Payment
          </button>

          <button class="btn-outline" onclick="downloadReportCSV()">
            <i class="fa-solid fa-download"></i> Download Report
          </button>
        </div>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-indian-rupee-sign"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,36,00,000</div>
            <div class="kpi-lbl">Total Course Fees</div>
            <div class="kpi-sub">(Enrolled Value)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-hand-holding-dollar"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,08,00,000</div>
            <div class="kpi-lbl">Fees Collected</div>
            <div class="kpi-sub">(79%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-solid fa-wallet"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹28,00,000</div>
            <div class="kpi-lbl">Outstanding Dues</div>
            <div class="kpi-sub">(21%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-users"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">3,248</div>
            <div class="kpi-lbl">Total Enrollments</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">2,862</div>
            <div class="kpi-lbl">Fully Paid</div>
            <div class="kpi-sub">(88%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-regular fa-clock"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">386</div>
            <div class="kpi-lbl">Pending Payments</div>
            <div class="kpi-sub">(12%)</div>
          </div>
        </div>
      </div>

      <!-- 6 SUB-NAV FILTER TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="filterByTab(this, 'all')">
          <i class="fa-regular fa-credit-card"></i> All Payments
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'installments')">
          <i class="fa-regular fa-calendar-check"></i> Installments
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'dues')">
          <i class="fa-regular fa-clock"></i> Outstanding Dues
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'history')">
          <i class="fa-solid fa-graduation-cap"></i> Payment History
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'plans')">
          <i class="fa-regular fa-calendar"></i> Payment Plans
        </button>
        <button class="subnav-tab" onclick="filterByTab(this, 'failed')">
          <i class="fa-regular fa-circle-xmark"></i> Failed Payments
        </button>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT: FILTERS + TABLE + PAGINATION -->
        <div class="panel-card">
          <div class="filter-bar">
            <div class="filter-col">
              <label>Course</label>
              <select class="filter-select" id="filterCourse" onchange="applyFilters()">
                <option value="All Courses">All Courses</option>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
                <option value="Java Full Stack">Java Full Stack</option>
                <option value="Cloud (AWS & Azure)">Cloud (AWS & Azure)</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Payment Status</label>
              <select class="filter-select" id="filterStatus" onchange="applyFilters()">
                <option value="All Status">All Status</option>
                <option value="Fully Paid">Fully Paid</option>
                <option value="Partial">Partial</option>
                <option value="Pending">Pending</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Installment</label>
              <select class="filter-select" id="filterInstallment" onchange="applyFilters()">
                <option value="All Installments">All Installments</option>
                <option value="2 / 2">2 / 2</option>
                <option value="1 / 2">1 / 2</option>
                <option value="0 / 2">0 / 2</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Subscription Month</label>
              <select class="filter-select" id="filterMonth" onchange="applyFilters()">
                <option value="All Months">All Months</option>
                <option value="Sep 2026">Sep 2026</option>
                <option value="Oct 2026">Oct 2026</option>
                <option value="Nov 2026">Nov 2026</option>
              </select>
            </div>

            <div class="filter-col">
              <label>Date Range</label>
              <select class="filter-select" id="filterDateRange" onchange="applyFilters()">
                <option value="Select Period">📅 Select Period</option>
                <option value="Nov 2026">Nov 2026</option>
                <option value="Last 30 Days">Last 30 Days</option>
              </select>
            </div>

            <div class="filter-col">
              <label style="opacity:0;">Search</label>
              <div class="filter-search-wrap">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="tableSearchInput" placeholder="Search by student name, email or ID..." onkeyup="applyFilters()">
              </div>
            </div>
          </div>

          <div class="table-wrap">
            <table class="fees-table">
              <thead>
                <tr>
                  <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                  <th>#</th>
                  <th>Student Name<br><span style="font-weight:500;font-size:10px;">(Student ID)</span></th>
                  <th>Course</th>
                  <th>Course Fee</th>
                  <th>Paid Amount</th>
                  <th>Outstanding</th>
                  <th>Installments</th>
                  <th>Payment Status</th>
                  <th>Last Payment</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="feesTableBody">
                <!-- Populated by JS / API -->
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div id="paginationSummary">Showing 1 to 8 of 3,248 students</div>
            <div class="page-btns">
              <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
              <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
              <button class="page-btn" onclick="showToast('Page 4 selected')">4</button>
              <button class="page-btn" onclick="showToast('Page 5 selected')">5</button>
              <span style="padding:0 4px;">...</span>
              <button class="page-btn" onclick="showToast('Page 406 selected')">406</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- RIGHT: STUDENT PAYMENT DETAILS -->
        <div class="panel-card" id="detailsPanel">
          <div class="details-header">
            <i class="fa-regular fa-user"></i> Student Payment Details
          </div>

          <div class="details-profile-card">
            <div class="details-profile-left">
              <div class="details-avatar-lg" id="detAvatar">AK</div>
              <div>
                <div class="details-name" id="detName">Ananya Kumar</div>
                <div class="details-id" id="detId">EDU-S-10432</div>
              </div>
            </div>
            <span class="status-badge st-fully-paid" id="detStatusBadge">Fully Paid</span>
          </div>

          <div class="details-meta-grid">
            <div class="meta-row">
              <span class="meta-k">Course</span>
              <span>:</span>
              <span class="meta-v" id="detCourse">Data Analytics</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Enrolled On</span>
              <span>:</span>
              <span class="meta-v" id="detEnrolled">Sep 15, 2026</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Course Fee</span>
              <span>:</span>
              <span class="meta-v" id="detCourseFee">₹40,000</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Payment Plan</span>
              <span>:</span>
              <span class="meta-v" id="detPlan">2 Installments (₹20,000 + ₹20,000)</span>
            </div>
          </div>

          <div class="section-mini-title">
            <i class="fa-regular fa-file-lines"></i> Payment Summary
          </div>
          <div class="summary-box">
            <div class="sum-line">
              <div class="sum-left"><i class="fa-solid fa-circle-check" style="color:#16A34A;"></i> Total Fee :</div>
              <div class="sum-right" id="detSumTotal">₹40,000</div>
            </div>
            <div class="sum-line">
              <div class="sum-left"><i class="fa-solid fa-circle-check" style="color:#16A34A;"></i> Amount Paid :</div>
              <div class="sum-right" id="detSumPaid">₹40,000</div>
            </div>
            <div class="sum-line">
              <div class="sum-left"><i class="fa-solid fa-coins" style="color:#D97706;"></i> Outstanding :</div>
              <div class="sum-right" id="detSumOut">₹0</div>
            </div>
            <div class="sum-line">
              <div class="sum-left"><i class="fa-solid fa-award" style="color:#D97706;"></i> Payment Status :</div>
              <div class="sum-right green" id="detSumStatus">Fully Paid</div>
            </div>
          </div>

          <div class="section-mini-title">
            <i class="fa-solid fa-building-columns"></i> Installment Details
          </div>
          <table class="inst-table">
            <thead>
              <tr>
                <th>#</th>
                <th>Installment</th>
                <th>Amount</th>
                <th>Paid On</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody id="detInstallmentsBody">
              <tr>
                <td>1</td>
                <td>1st Installment</td>
                <td>₹20,000</td>
                <td>Sep 15, 2026</td>
                <td><span class="inst-badge-paid">Paid</span></td>
              </tr>
              <tr>
                <td>2</td>
                <td>2nd Installment</td>
                <td>₹20,000</td>
                <td>Nov 23, 2026</td>
                <td><span class="inst-badge-paid">Paid</span></td>
              </tr>
            </tbody>
          </table>

          <div class="details-actions-row">
            <button class="btn-mini-blue" onclick="openPaymentModal(true)">
              <i class="fa-solid fa-plus"></i> Add Payment
            </button>
            <button class="btn-mini-outline" onclick="openModal('modalAdjustment')">
              <i class="fa-solid fa-pen"></i> Record Adjustment
            </button>
            <button class="btn-mini-outline" onclick="downloadInvoice()">
              <i class="fa-solid fa-download"></i> Download Invoice
            </button>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= MODALS ================= -->

  <!-- Add Payment Modal -->
  <div class="modal-overlay" id="modalAddPayment" onclick="handleBackdrop(event, 'modalAddPayment')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Record Fee Installment Payment</h3>
        <button class="btn-modal-close" onclick="closeModal('modalAddPayment')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student ID (leave blank for new student)</label>
          <input type="text" class="form-input" id="payStuId" placeholder="EDU-S-10433">
        </div>
        <div class="form-group">
          <label>Student Name</label>
          <input type="text" class="form-input" id="payStuName" placeholder="e.g. Rahul Sharma">
        </div>
        <div class="form-group">
          <label>Course</label>
          <select class="form-input" id="payStuCourse">
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science">Data Science</option>
            <option value="Full Stack Developer">Full Stack Developer</option>
            <option value="Digital Marketing">Digital Marketing</option>
          </select>
        </div>
        <div class="form-group">
          <label>Amount (₹)</label>
          <input type="number" class="form-input" id="payStuAmount" value="20000">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalAddPayment')">Cancel</button>
        <button class="btn-primary" onclick="submitFeePayment()">Save Payment</button>
      </div>
    </div>
  </div>

  <!-- Record Adjustment Modal -->
  <div class="modal-overlay" id="modalAdjustment" onclick="handleBackdrop(event, 'modalAdjustment')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Record Fee Adjustment / Scholarship</h3>
        <button class="btn-modal-close" onclick="closeModal('modalAdjustment')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Selected Student</label>
          <input type="text" class="form-input" id="adjStuLabel" readonly>
        </div>
        <div class="form-group">
          <label>Adjustment / Waiver Amount (₹)</label>
          <input type="number" class="form-input" id="adjAmount" value="5000">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalAdjustment')">Cancel</button>
        <button class="btn-primary" onclick="submitAdjustment()">Apply Adjustment</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allStudents = [];
    let selectedStudent = null;

    function formatINR(num) {
      return '₹' + Number(num || 0).toLocaleString('en-IN');
    }

    function getStatusBadgeClass(status) {
      if (status === 'Fully Paid') return 'st-fully-paid';
      if (status === 'Partial') return 'st-partial';
      return 'st-pending';
    }

    function renderTable(rows) {
      const tbody = document.getElementById('feesTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="11" style="text-align:center; padding:24px; color:var(--text-muted);">No matching student payment records found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(row => {
        const isSelected = selectedStudent && selectedStudent.studentId === row.studentId;
        return `
          <tr class="${isSelected ? 'row-selected' : ''}" onclick="selectStudent('${row.studentId}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td>${row.order}</td>
            <td>
              <div class="student-cell">
                <div class="stu-avatar" style="background:${row.avatarBg};color:${row.avatarColor};">${row.initials}</div>
                <div>
                  <div class="stu-name">${row.studentName}</div>
                  <div class="stu-id">${row.studentId}</div>
                </div>
              </div>
            </td>
            <td><span class="course-pill" style="background:${row.courseBg};color:${row.courseColor};">${row.course}</span></td>
            <td>${formatINR(row.courseFee)}</td>
            <td><strong>${formatINR(row.paidAmount)}</strong></td>
            <td>${formatINR(row.outstandingAmount)}</td>
            <td>${row.installmentsCompleted} / ${row.installmentsTotal}</td>
            <td><span class="status-badge ${getStatusBadgeClass(row.paymentStatus)}">${row.paymentStatus}</span></td>
            <td>${row.lastPaymentDate || '—'}</td>
            <td>
              <div class="action-icons">
                <button class="action-icon-btn" title="View Details" onclick="event.stopPropagation(); selectStudent('${row.studentId}')"><i class="fa-regular fa-eye"></i></button>
                <button class="action-more-btn" title="More Actions" onclick="event.stopPropagation(); selectStudent('${row.studentId}'); openPaymentModal(true)"><i class="fa-solid fa-ellipsis"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    function selectStudent(studentId) {
      const st = allStudents.find(s => s.studentId === studentId);
      if (!st) return;
      selectedStudent = st;
      renderTable(getFilteredRows());

      document.getElementById('detAvatar').textContent = st.initials;
      document.getElementById('detAvatar').style.background = st.avatarBg;
      document.getElementById('detAvatar').style.color = st.avatarColor;
      document.getElementById('detName').textContent = st.studentName;
      document.getElementById('detId').textContent = st.studentId;

      const badge = document.getElementById('detStatusBadge');
      badge.textContent = st.paymentStatus;
      badge.className = 'status-badge ' + getStatusBadgeClass(st.paymentStatus);

      document.getElementById('detCourse').textContent = st.course;
      document.getElementById('detEnrolled').textContent = st.enrolledOn;
      document.getElementById('detCourseFee').textContent = formatINR(st.courseFee);
      document.getElementById('detPlan').textContent = st.paymentPlan;

      document.getElementById('detSumTotal').textContent = formatINR(st.courseFee);
      document.getElementById('detSumPaid').textContent = formatINR(st.paidAmount);
      document.getElementById('detSumOut').textContent = formatINR(st.outstandingAmount);

      const sumStatus = document.getElementById('detSumStatus');
      sumStatus.textContent = st.paymentStatus;
      sumStatus.className = 'sum-right ' + (st.paymentStatus === 'Fully Paid' ? 'green' : 'amber');

      const instBody = document.getElementById('detInstallmentsBody');
      instBody.innerHTML = (st.installments || []).map(ins => `
        <tr>
          <td>${ins.number}</td>
          <td>${ins.label}</td>
          <td>${ins.formattedAmount || formatINR(ins.amount)}</td>
          <td>${ins.paidOn}</td>
          <td><span class="${ins.status === 'Paid' ? 'inst-badge-paid' : 'inst-badge-pending'}">${ins.status}</span></td>
        </tr>
      `).join('');

      document.getElementById('adjStuLabel').value = `${st.studentName} (${st.studentId})`;
    }

    function getFilteredRows() {
      const course = document.getElementById('filterCourse').value;
      const status = document.getElementById('filterStatus').value;
      const inst = document.getElementById('filterInstallment').value;
      const month = document.getElementById('filterMonth').value;
      const q = (document.getElementById('tableSearchInput').value || document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      return allStudents.filter(row => {
        if (course !== 'All Courses' && row.course !== course) return false;
        if (status !== 'All Status' && row.paymentStatus !== status) return false;
        if (inst !== 'All Installments' && `${row.installmentsCompleted} / ${row.installmentsTotal}` !== inst) return false;
        if (month !== 'All Months' && row.subscriptionMonth !== month) return false;
        if (q) {
          const hay = `${row.studentName} ${row.studentId} ${row.email} ${row.course}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function applyFilters() {
      const rows = getFilteredRows();
      renderTable(rows);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${rows.length} of 3,248 students`;
    }

    function filterByTab(btn, mode) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const statusSel = document.getElementById('filterStatus');
      if (mode === 'all' || mode === 'history' || mode === 'plans' || mode === 'installments') {
        statusSel.value = 'All Status';
        applyFilters();
        if (mode !== 'all') showToast(`Showing ${btn.textContent.trim()} view`);
      } else if (mode === 'dues') {
        statusSel.value = 'Partial';
        applyFilters();
        showToast('Filtered to students with Partial / Outstanding Dues');
      } else if (mode === 'failed') {
        statusSel.value = 'Pending';
        applyFilters();
        showToast('Showing Pending / Retry Payment accounts');
      }
    }

    function openPaymentModal(useSelected = false) {
      if (useSelected && selectedStudent) {
        document.getElementById('payStuId').value = selectedStudent.studentId;
        document.getElementById('payStuName').value = selectedStudent.studentName;
        document.getElementById('payStuCourse').value = selectedStudent.course;
        document.getElementById('payStuAmount').value = selectedStudent.outstandingAmount > 0 ? selectedStudent.outstandingAmount : 20000;
      } else {
        document.getElementById('payStuId').value = '';
        document.getElementById('payStuName').value = '';
        document.getElementById('payStuAmount').value = 20000;
      }
      openModal('modalAddPayment');
    }

    function submitFeePayment() {
      const studentId = document.getElementById('payStuId').value.trim();
      const studentName = document.getElementById('payStuName').value.trim();
      const course = document.getElementById('payStuCourse').value;
      const amount = Number(document.getElementById('payStuAmount').value) || 20000;

      fetch('/api/admin/finance/fees-payments/record', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ studentId, studentName, course, amount })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalAddPayment');
        if (res.success && res.records) {
          allStudents = res.records;
          applyFilters();
          if (res.student) selectStudent(res.student.studentId);
          showToast(`Payment of ${formatINR(amount)} recorded!`);
        }
      });
    }

    function submitAdjustment() {
      if (!selectedStudent) return;
      const adjustmentAmount = Number(document.getElementById('adjAmount').value) || 5000;
      fetch('/api/admin/finance/fees-payments/adjustment', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ studentId: selectedStudent.studentId, adjustmentAmount })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalAdjustment');
        if (res.success && res.records) {
          allStudents = res.records;
          applyFilters();
          selectStudent(selectedStudent.studentId);
          showToast(`Fee adjustment of ${formatINR(adjustmentAmount)} applied!`);
        }
      });
    }

    function downloadReportCSV() {
      const rows = [
        ['Order', 'Student ID', 'Student Name', 'Course', 'Course Fee', 'Paid Amount', 'Outstanding', 'Status', 'Last Payment'],
        ...allStudents.map(s => [s.order, s.studentId, s.studentName, s.course, s.courseFee, s.paidAmount, s.outstandingAmount, s.paymentStatus, s.lastPaymentDate])
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = 'fees_and_payments_report.csv';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('Fees & Payments report CSV downloaded!');
    }

    function downloadInvoice() {
      if (!selectedStudent) return;
      showToast(`Preparing receipt invoice for ${selectedStudent.studentName} (${selectedStudent.studentId})...`);
      window.print();
    }

    function toggleAllRows(checked) {
      document.querySelectorAll('.row-chk').forEach(c => c.checked = checked);
    }

    function openModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.add('open');
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.remove('open');
    }

    function handleBackdrop(e, id) {
      if (e.target.id === id) closeModal(id);
    }

    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/finance/fees-payments')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.records) {
            allStudents = res.records;
            applyFilters();
            if (allStudents.length > 0) {
              selectStudent(allStudents[0].studentId);
            }
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-fees-payments.html',
    'admin-finance-payments.html',
    'admin-payments.html',
    'fees-payments.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-fees-payments.html and aliases successfully!")
