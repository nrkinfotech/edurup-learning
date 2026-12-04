import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Refunds | Finance | Edurup Learning</title>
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
      padding: 18px 26px 48px;
      max-width: 1580px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 14px;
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
    }

    .breadcrumbs a:hover {
      color: var(--primary);
    }

    .breadcrumbs .sep { font-size: 10px; color: var(--text-sub); }
    .breadcrumbs .current { color: var(--primary); font-weight: 600; }

    /* Header Row */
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
    }

    /* ---------------- 7 KPI CARDS ROW ---------------- */
    .kpi-grid-7 {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 10px;
    }

    @media (max-width: 1400px) {
      .kpi-grid-7 {
        grid-template-columns: repeat(4, 1fr);
      }
    }

    @media (max-width: 820px) {
      .kpi-grid-7 {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 12px;
      display: flex;
      align-items: center;
      gap: 10px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .kpi-icon-box {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
      flex-shrink: 0;
    }

    .kpi-purple { background: #F3E8FF; color: #7C3AED; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-rose { background: #FFE4E6; color: #E11D48; }
    .kpi-blue { background: #DBEAFE; color: #2563EB; }

    .kpi-body { min-width: 0; }
    .kpi-val {
      font-size: 15.5px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.15;
    }
    .kpi-lbl {
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .kpi-pill {
      display: inline-block;
      margin-top: 3px;
      padding: 1px 6px;
      border-radius: 5px;
      font-size: 10px;
      font-weight: 700;
    }
    .pill-green { background: #DCFCE7; color: #15803D; }
    .pill-amber { background: #FEF3C7; color: #B45309; }
    .pill-rose { background: #FEE2E2; color: #DC2626; }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.72fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1240px) {
      .workspace-grid {
        grid-template-columns: 1fr;
      }
    }

    .left-column {
      display: flex;
      flex-direction: column;
      gap: 12px;
      min-width: 0;
    }

    /* Sub-nav Status Tabs */
    .subnav-tabs {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 8px;
    }

    @media (max-width: 900px) {
      .subnav-tabs {
        grid-template-columns: repeat(3, 1fr);
      }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 9px 10px;
      border-radius: 10px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      transition: all 0.2s ease;
      white-space: nowrap;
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

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    /* Filter Bar */
    .filter-bar {
      display: grid;
      grid-template-columns: repeat(4, minmax(100px, 1fr)) 1.5fr;
      gap: 10px;
      margin-bottom: 14px;
      align-items: end;
    }

    @media (max-width: 900px) {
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

    .filter-select {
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

    /* Table */
    .table-wrap {
      overflow-x: auto;
      border-top: 1px solid var(--border-light);
    }

    .refund-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .refund-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .refund-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .refund-table td.reason-cell {
      white-space: normal;
      max-width: 165px;
      line-height: 1.3;
      font-size: 11.5px;
    }

    .refund-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    .refund-table tbody tr:hover {
      background: #F8FAFC;
    }

    .refund-table tbody tr.row-selected {
      background: #EFF6FF;
    }

    .rfd-link {
      color: var(--primary);
      font-weight: 700;
      text-decoration: none;
    }

    .student-cell {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .stu-avatar {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      font-size: 10.5px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .stu-name { font-weight: 700; color: var(--text-main); line-height: 1.2; }
    .stu-id { font-size: 10px; color: var(--text-muted); }

    .course-pill {
      display: inline-block;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 10.5px;
      font-weight: 600;
    }

    .status-badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
    }

    .st-pending { background: #FEF3C7; color: #B45309; }
    .st-approved { background: #DCFCE7; color: #15803D; }
    .st-processed { background: #DBEAFE; color: #1D4ED8; }
    .st-rejected { background: #FEE2E2; color: #DC2626; }
    .st-cancelled { background: #F1F5F9; color: #475569; }

    .action-icons {
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .action-icon-btn {
      background: none;
      border: none;
      color: var(--primary);
      cursor: pointer;
      font-size: 13px;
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
    }

    .page-btn.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }

    /* ---------------- RIGHT PANEL: REFUND REQUEST DETAILS ---------------- */
    .details-head-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 14px;
    }

    .details-head-left {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .details-head-left i { color: var(--primary); }

    .req-id-tag {
      background: #F1F5F9;
      color: var(--text-muted);
      font-size: 11px;
      font-weight: 700;
      padding: 4px 9px;
      border-radius: 6px;
    }

    .details-profile-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 12px;
    }

    .details-profile-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .details-avatar-lg {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      font-size: 14px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .details-name { font-size: 14.5px; font-weight: 800; color: var(--text-main); }
    .details-id { font-size: 11px; color: var(--text-muted); }

    .details-meta-grid {
      display: flex;
      flex-direction: column;
      gap: 5px;
      font-size: 11.5px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 12px;
    }

    .meta-row {
      display: grid;
      grid-template-columns: 105px 10px 1fr;
      align-items: start;
    }

    .meta-k { color: var(--text-muted); font-weight: 500; }
    .meta-v { color: var(--text-main); font-weight: 700; line-height: 1.35; }

    .section-mini-title {
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 8px;
    }

    .section-mini-title i { color: var(--primary); }

    /* Refund Summary Box */
    .refund-sum-card {
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow: hidden;
      margin-bottom: 14px;
      font-size: 11.5px;
    }

    .rsum-row {
      display: flex;
      justify-content: space-between;
      padding: 7px 12px;
      background: #FFFFFF;
      border-bottom: 1px solid var(--border-light);
    }

    .rsum-row.blue-strip {
      background: #EFF6FF;
      font-weight: 700;
      color: #1D4ED8;
    }

    .rsum-row.green-strip {
      background: #DCFCE7;
      font-weight: 800;
      color: #15803D;
      border-bottom: none;
    }

    /* Request Timeline */
    .timeline-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 14px;
    }

    .tl-item {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 6px 10px;
      border-radius: 8px;
      font-size: 11.5px;
    }

    .tl-item.tl-current {
      background: #EFF6FF;
      border: 1px solid #BFDBFE;
      padding: 8px 10px;
    }

    .tl-item.tl-rejected {
      background: #FEF2F2;
      border: 1px solid #FECACA;
      padding: 8px 10px;
    }

    .tl-icon {
      width: 18px;
      height: 18px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      flex-shrink: 0;
      margin-top: 1px;
    }

    .tl-content {
      flex: 1;
      display: flex;
      justify-content: space-between;
      gap: 8px;
    }

    .tl-title { font-weight: 700; color: var(--text-main); }
    .tl-sub { font-size: 10.5px; color: var(--text-muted); margin-top: 1px; }
    .tl-time { font-size: 10px; color: var(--text-muted); white-space: nowrap; }

    /* Action Buttons Row */
    .details-actions-row {
      display: grid;
      grid-template-columns: 1fr 1fr 1.15fr;
      gap: 8px;
    }

    .btn-approve {
      padding: 9px 8px;
      border-radius: 8px;
      background: #16A34A;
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

    .btn-approve:hover { background: #15803D; }

    .btn-reject {
      padding: 9px 8px;
      border-radius: 8px;
      background: #FFF1F2;
      color: #DC2626;
      border: 1px solid #FECACA;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
    }

    .btn-reject:hover { background: #FFE4E6; }

    .btn-more-info {
      padding: 9px 8px;
      border-radius: 8px;
      background: #FFFFFF;
      color: var(--primary);
      border: 1px solid var(--border);
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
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

    .form-group label { font-size: 12px; font-weight: 600; color: var(--text-muted); }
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
          <input type="text" id="topSearchInput" placeholder="Search students, refund requests, reference ID..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('18 pending refund requests awaiting finance review')" title="Notifications">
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
        <span class="current">Refunds</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-rotate-left"></i>
          </div>
          <div class="page-title-text">
            <h1>Refunds</h1>
            <p>Manage student refund requests, approvals, and refund transactions.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" onchange="showToast('Viewing period: ' + this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="openModal('modalNewRefund')">
            <i class="fa-solid fa-plus"></i> New Refund Request
          </button>
        </div>
      </div>

      <!-- 7 KPI CARDS ROW -->
      <div class="kpi-grid-7">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-rotate-left"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">128</div>
            <div class="kpi-lbl">Total Refund Requests</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">92</div>
            <div class="kpi-lbl">Approved Refunds</div>
            <span class="kpi-pill pill-green">(72%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-clock"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">18</div>
            <div class="kpi-lbl">Pending Requests</div>
            <span class="kpi-pill pill-amber">(14%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose"><i class="fa-regular fa-circle-xmark"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">8</div>
            <div class="kpi-lbl">Rejected Requests</div>
            <span class="kpi-pill pill-rose">(6%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-coins"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹24,80,000</div>
            <div class="kpi-lbl">Total Refund Amount</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-solid fa-hand-holding-dollar"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹19,40,000</div>
            <div class="kpi-lbl">Amount Refunded</div>
            <span class="kpi-pill pill-green">(78%)</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-solid fa-landmark"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹5,40,000</div>
            <div class="kpi-lbl">Pending Refunds</div>
            <span class="kpi-pill pill-amber">(22%)</span>
          </div>
        </div>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COLUMN -->
        <div class="left-column">
          <div class="subnav-tabs">
            <button class="subnav-tab active" onclick="filterByTab(this, 'All Status')">
              <i class="fa-solid fa-table-list"></i> All Requests
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Pending')">
              <i class="fa-regular fa-clock"></i> Pending
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Approved')">
              <i class="fa-regular fa-circle-check"></i> Approved
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Rejected')">
              <i class="fa-regular fa-circle-xmark"></i> Rejected
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Processed')">
              <i class="fa-solid fa-landmark"></i> Processed
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Cancelled')">
              <i class="fa-solid fa-ban"></i> Cancelled
            </button>
          </div>

          <div class="panel-card">
            <div class="filter-bar">
              <div class="filter-col">
                <label>Course</label>
                <select class="filter-select" id="filterCourse" onchange="applyFilters()">
                  <option value="All Courses">All Courses</option>
                  <option value="Data Science">Data Science</option>
                  <option value="Data Analytics">Data Analytics</option>
                  <option value="Full Stack Developer">Full Stack Developer</option>
                  <option value="Digital Marketing">Digital Marketing</option>
                  <option value="Python Full Stack">Python Full Stack</option>
                  <option value="Java Full Stack">Java Full Stack</option>
                  <option value="Cloud (AWS & Azure)">Cloud (AWS & Azure)</option>
                </select>
              </div>

              <div class="filter-col">
                <label>Refund Reason</label>
                <select class="filter-select" id="filterReason" onchange="applyFilters()">
                  <option value="All Reasons">All Reasons</option>
                  <option value="personal">Personal reasons</option>
                  <option value="suitable">Course not suitable</option>
                  <option value="medical">Health/medical</option>
                  <option value="Duplicate">Duplicate enrollment</option>
                  <option value="Financial">Financial constraints</option>
                </select>
              </div>

              <div class="filter-col">
                <label>Request Status</label>
                <select class="filter-select" id="filterStatus" onchange="applyFilters()">
                  <option value="All Status">All Status</option>
                  <option value="Pending">Pending</option>
                  <option value="Approved">Approved</option>
                  <option value="Processed">Processed</option>
                  <option value="Rejected">Rejected</option>
                  <option value="Cancelled">Cancelled</option>
                </select>
              </div>

              <div class="filter-col">
                <label>Date Range</label>
                <select class="filter-select" onchange="applyFilters()">
                  <option value="Select Period">📅 Select Period</option>
                  <option value="Nov 2026">Nov 2026</option>
                </select>
              </div>

              <div class="filter-col">
                <label style="opacity:0;">Search</label>
                <div class="filter-search-wrap">
                  <i class="fa-solid fa-magnifying-glass"></i>
                  <input type="text" id="tableSearchInput" placeholder="Search by student name, request ID..." onkeyup="applyFilters()">
                </div>
              </div>
            </div>

            <div class="table-wrap">
              <table class="refund-table">
                <thead>
                  <tr>
                    <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                    <th>#</th>
                    <th>Refund ID</th>
                    <th>Student Name<br><span style="font-weight:500;font-size:10px;">(Student ID)</span></th>
                    <th>Course</th>
                    <th>Refund Amount</th>
                    <th>Reason</th>
                    <th>Request Date</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="refundsTableBody">
                  <!-- Populated via JS / API -->
                </tbody>
              </table>
            </div>

            <div class="pagination-bar">
              <div id="paginationSummary">Showing 1 to 8 of 128 refund requests</div>
              <div class="page-btns">
                <button class="page-btn" onclick="showToast('First page')"><i class="fa-solid fa-chevron-left"></i></button>
                <button class="page-btn active">1</button>
                <button class="page-btn" onclick="showToast('Page 2 selected')">2</button>
                <button class="page-btn" onclick="showToast('Page 3 selected')">3</button>
                <button class="page-btn" onclick="showToast('Page 4 selected')">4</button>
                <button class="page-btn" onclick="showToast('Page 5 selected')">5</button>
                <span style="padding:0 4px;">...</span>
                <button class="page-btn" onclick="showToast('Page 16 selected')">16</button>
                <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right"></i></button>
              </div>
            </div>
          </div>
        </div>

        <!-- RIGHT COLUMN: REFUND REQUEST DETAILS -->
        <div class="panel-card">
          <div class="details-head-bar">
            <div class="details-head-left">
              <i class="fa-solid fa-rotate-left"></i> Refund Request Details
            </div>
            <span class="req-id-tag" id="detReqIdTag">Request ID: RFD-2026-0154</span>
          </div>

          <div class="details-profile-card">
            <div class="details-profile-left">
              <div class="details-avatar-lg" id="detAvatar" style="background:#EDE9FE;color:#6D28D9;">RS</div>
              <div>
                <div class="details-name" id="detName">Rahul Sharma</div>
                <div class="details-id" id="detStuId">EDU-S-10433</div>
              </div>
            </div>
            <span class="status-badge st-pending" id="detStatusBadge">Pending</span>
          </div>

          <div class="details-meta-grid">
            <div class="meta-row">
              <span class="meta-k">Course</span><span>:</span><span class="meta-v" id="detCourse">Data Science</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Enrollment Date</span><span>:</span><span class="meta-v" id="detEnrollDate">Sep 15, 2026</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Total Course Fee</span><span>:</span><span class="meta-v" id="detTotalFee">₹40,000</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Amount Paid</span><span>:</span><span class="meta-v" id="detAmtPaid">₹20,000</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Refund Amount</span><span>:</span><span class="meta-v" id="detRefAmt">₹20,000</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Refund Reason</span><span>:</span><span class="meta-v" id="detReason">Not continuing (due to personal reasons)</span>
            </div>
            <div class="meta-row">
              <span class="meta-k">Request Date</span><span>:</span><span class="meta-v" id="detReqDate">Nov 23, 2026</span>
            </div>
          </div>

          <div class="section-mini-title">
            <i class="fa-solid fa-money-bill-transfer"></i> Refund Summary
          </div>
          <div class="refund-sum-card">
            <div class="rsum-row">
              <span>Amount Paid by Student :</span>
              <strong id="sumPaidByStu">₹20,000</strong>
            </div>
            <div class="rsum-row blue-strip">
              <span>Refund Amount (Requested) :</span>
              <strong id="sumRefRequested">₹20,000</strong>
            </div>
            <div class="rsum-row">
              <span>Processing Fee (if any) :</span>
              <strong id="sumProcFee">₹0</strong>
            </div>
            <div class="rsum-row green-strip">
              <span>Net Refund Amount :</span>
              <strong id="sumNetRefund">₹20,000</strong>
            </div>
          </div>

          <div class="section-mini-title">
            <i class="fa-regular fa-clock"></i> Request Timeline
          </div>
          <div class="timeline-list" id="detTimelineList">
            <!-- Populated dynamically -->
          </div>

          <div class="details-actions-row">
            <button class="btn-approve" onclick="handleRefundAction('Approved')">
              <i class="fa-solid fa-check"></i> Approve Refund
            </button>
            <button class="btn-reject" onclick="handleRefundAction('Rejected')">
              <i class="fa-solid fa-xmark"></i> Reject Request
            </button>
            <button class="btn-more-info" onclick="openModal('modalMoreInfo')">
              <i class="fa-regular fa-comment-dots"></i> Request More Info
            </button>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= MODALS ================= -->

  <!-- New Refund Request Modal -->
  <div class="modal-overlay" id="modalNewRefund" onclick="handleBackdrop(event, 'modalNewRefund')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Raise New Refund Request</h3>
        <button class="btn-modal-close" onclick="closeModal('modalNewRefund')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student Name *</label>
          <input type="text" class="form-input" id="newRefStuName" placeholder="e.g. Rohan Mehta">
        </div>
        <div class="form-group">
          <label>Course</label>
          <select class="form-input" id="newRefCourse">
            <option value="Data Science">Data Science</option>
            <option value="Data Analytics">Data Analytics</option>
            <option value="Full Stack Developer">Full Stack Developer</option>
            <option value="Digital Marketing">Digital Marketing</option>
          </select>
        </div>
        <div class="form-group">
          <label>Refund Amount (₹) *</label>
          <input type="number" class="form-input" id="newRefAmt" value="20000">
        </div>
        <div class="form-group">
          <label>Refund Reason *</label>
          <input type="text" class="form-input" id="newRefReason" value="Not continuing (due to personal reasons)">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalNewRefund')">Cancel</button>
        <button class="btn-primary" onclick="submitNewRefund()">Submit Request</button>
      </div>
    </div>
  </div>

  <!-- Request More Info Modal -->
  <div class="modal-overlay" id="modalMoreInfo" onclick="handleBackdrop(event, 'modalMoreInfo')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Request Additional Verification Info</h3>
        <button class="btn-modal-close" onclick="closeModal('modalMoreInfo')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Message to Student</label>
          <textarea class="form-input" rows="3" placeholder="Please share bank account confirmation or enrollment receipt for verification..."></textarea>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalMoreInfo')">Cancel</button>
        <button class="btn-primary" onclick="closeModal('modalMoreInfo'); showToast('Information request emailed to student!');">Send Request</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allRefunds = [];
    let selectedRefundId = 'RFD-2026-0154';

    function formatINR(num) {
      return '₹' + Number(num || 0).toLocaleString('en-IN');
    }

    function getStatusClass(st) {
      if (st === 'Pending') return 'st-pending';
      if (st === 'Approved') return 'st-approved';
      if (st === 'Processed') return 'st-processed';
      if (st === 'Rejected') return 'st-rejected';
      return 'st-cancelled';
    }

    function renderTable(rows) {
      const tbody = document.getElementById('refundsTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="10" style="text-align:center; padding:24px; color:var(--text-muted);">No matching refund requests found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(rfd => {
        const isSel = rfd.refundId === selectedRefundId;
        return `
          <tr class="${isSel ? 'row-selected' : ''}" onclick="selectRefund('${rfd.refundId}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td>${rfd.order}</td>
            <td><a href="javascript:void(0)" class="rfd-link" onclick="event.stopPropagation(); selectRefund('${rfd.refundId}')">${rfd.refundId}</a></td>
            <td>
              <div class="student-cell">
                <div class="stu-avatar" style="background:${rfd.avatarBg};color:${rfd.avatarColor};">${rfd.initials}</div>
                <div>
                  <div class="stu-name">${rfd.studentName}</div>
                  <div class="stu-id">${rfd.studentId}</div>
                </div>
              </div>
            </td>
            <td><span class="course-pill" style="background:${rfd.courseBg};color:${rfd.courseColor};">${rfd.course}</span></td>
            <td><strong>${formatINR(rfd.refundAmount)}</strong></td>
            <td class="reason-cell">${rfd.reason}</td>
            <td>${rfd.requestDate}</td>
            <td><span class="status-badge ${getStatusClass(rfd.status)}">${rfd.status}</span></td>
            <td>
              <div class="action-icons">
                <button class="action-icon-btn" title="View Details" onclick="event.stopPropagation(); selectRefund('${rfd.refundId}')"><i class="fa-regular fa-eye"></i></button>
                <button class="action-more-btn" title="Mark Processed" onclick="event.stopPropagation(); quickProcess('${rfd.refundId}')"><i class="fa-solid fa-ellipsis"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    function renderTimeline(items) {
      const container = document.getElementById('detTimelineList');
      if (!container) return;
      container.innerHTML = (items || []).map(item => {
        let iconHtml = '<i class="fa-regular fa-circle" style="color:#94A3B8;"></i>';
        let wrapCls = 'tl-item';
        if (item.state === 'completed') {
          iconHtml = '<i class="fa-solid fa-circle-check" style="color:#16A34A;"></i>';
        } else if (item.state === 'current') {
          iconHtml = '<i class="fa-solid fa-circle-dot" style="color:#2563EB;"></i>';
          wrapCls += ' tl-current';
        } else if (item.state === 'rejected') {
          iconHtml = '<i class="fa-solid fa-circle-xmark" style="color:#DC2626;"></i>';
          wrapCls += ' tl-rejected';
        }

        return `
          <div class="${wrapCls}">
            <div class="tl-icon">${iconHtml}</div>
            <div class="tl-content">
              <div>
                <div class="tl-title">${item.step}</div>
                ${item.note ? `<div class="tl-sub">${item.note}</div>` : ''}
              </div>
              ${item.timestamp ? `<div class="tl-time">${item.timestamp}</div>` : ''}
            </div>
          </div>
        `;
      }).join('');
    }

    function selectRefund(refundId) {
      const rfd = allRefunds.find(r => r.refundId === refundId);
      if (!rfd) return;
      selectedRefundId = refundId;
      renderTable(getFilteredRows());

      document.getElementById('detReqIdTag').textContent = `Request ID: ${rfd.refundId}`;
      document.getElementById('detAvatar').textContent = rfd.initials;
      document.getElementById('detAvatar').style.background = rfd.avatarBg;
      document.getElementById('detAvatar').style.color = rfd.avatarColor;
      document.getElementById('detName').textContent = rfd.studentName;
      document.getElementById('detStuId').textContent = rfd.studentId;

      const badge = document.getElementById('detStatusBadge');
      badge.textContent = rfd.status;
      badge.className = 'status-badge ' + getStatusClass(rfd.status);

      document.getElementById('detCourse').textContent = rfd.course;
      document.getElementById('detEnrollDate').textContent = rfd.enrollmentDate;
      document.getElementById('detTotalFee').textContent = formatINR(rfd.totalCourseFee);
      document.getElementById('detAmtPaid').textContent = formatINR(rfd.amountPaid);
      document.getElementById('detRefAmt').textContent = formatINR(rfd.refundAmount);
      document.getElementById('detReason').textContent = rfd.reason;
      document.getElementById('detReqDate').textContent = rfd.requestDate;

      document.getElementById('sumPaidByStu').textContent = formatINR(rfd.amountPaid);
      document.getElementById('sumRefRequested').textContent = formatINR(rfd.refundAmount);
      document.getElementById('sumProcFee').textContent = formatINR(rfd.processingFee);
      document.getElementById('sumNetRefund').textContent = formatINR(Math.max(0, rfd.refundAmount - (rfd.processingFee || 0)));

      renderTimeline(rfd.timeline);
    }

    function getFilteredRows() {
      const course = document.getElementById('filterCourse').value;
      const reason = document.getElementById('filterReason').value;
      const status = document.getElementById('filterStatus').value;
      const q = (document.getElementById('tableSearchInput').value || document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      return allRefunds.filter(rfd => {
        if (course !== 'All Courses' && rfd.course !== course) return false;
        if (reason !== 'All Reasons' && !rfd.reason.toLowerCase().includes(reason.toLowerCase())) return false;
        if (status !== 'All Status' && rfd.status !== status) return false;
        if (q) {
          const hay = `${rfd.refundId} ${rfd.studentName} ${rfd.studentId} ${rfd.course} ${rfd.reason}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function applyFilters() {
      const rows = getFilteredRows();
      renderTable(rows);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${rows.length} of 128 refund requests`;
    }

    function filterByTab(btn, statusVal) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('filterStatus').value = statusVal;
      applyFilters();
    }

    function handleRefundAction(action) {
      if (!selectedRefundId) return;
      fetch('/api/admin/finance/refunds/action', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ refundId: selectedRefundId, action })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.refunds) {
          allRefunds = res.refunds;
          applyFilters();
          selectRefund(selectedRefundId);
          showToast(res.message);
        }
      });
    }

    function quickProcess(refundId) {
      selectedRefundId = refundId;
      handleRefundAction('Processed');
    }

    function submitNewRefund() {
      const studentName = document.getElementById('newRefStuName').value.trim() || 'Rohan Mehta';
      const course = document.getElementById('newRefCourse').value;
      const refundAmount = Number(document.getElementById('newRefAmt').value) || 20000;
      const reason = document.getElementById('newRefReason').value.trim() || 'Not continuing';

      fetch('/api/admin/finance/refunds/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ studentName, course, amountPaid: refundAmount, refundAmount, reason })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalNewRefund');
        if (res.success && res.refunds) {
          allRefunds = res.refunds;
          if (res.refund) selectedRefundId = res.refund.refundId;
          applyFilters();
          if (res.refund) selectRefund(res.refund.refundId);
          showToast(res.message);
        }
      });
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
      fetch('/api/admin/finance/refunds')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.refunds) {
            allRefunds = res.refunds;
            const defaultTarget = allRefunds.find(r => r.refundId === 'RFD-2026-0154') || allRefunds[0];
            if (defaultTarget) {
              selectedRefundId = defaultTarget.refundId;
              applyFilters();
              selectRefund(defaultTarget.refundId);
            }
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-refunds.html',
    'admin-finance-refunds.html',
    'admin-refund.html',
    'refunds.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-refunds.html and aliases successfully!")
