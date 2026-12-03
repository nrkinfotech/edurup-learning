import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Invoices | Finance | Edurup Learning</title>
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

    .breadcrumbs .sep {
      font-size: 10px;
      color: var(--text-sub);
    }

    .breadcrumbs .current {
      color: var(--primary);
      font-weight: 600;
    }

    /* Title Row */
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

    .kpi-blue { background: #DBEAFE; color: #2563EB; }
    .kpi-green { background: #DCFCE7; color: #16A34A; }
    .kpi-amber { background: #FEF3C7; color: #D97706; }
    .kpi-pink { background: #FCE7F3; color: #DB2777; }
    .kpi-purple { background: #F3E8FF; color: #7C3AED; }

    .kpi-body { min-width: 0; }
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
      font-weight: 700;
      color: #16A34A;
    }
    .kpi-sub.muted {
      color: var(--text-sub);
    }

    /* ---------------- 2-COLUMN WORKSPACE ---------------- */
    .workspace-grid {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 16px;
      align-items: start;
    }

    @media (max-width: 1220px) {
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

    /* Subnav Filter Tabs in Left Column */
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

    .inv-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .inv-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 10px 8px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      background: #FAFBFD;
    }

    .inv-table td {
      padding: 10px 8px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
      vertical-align: middle;
    }

    .inv-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    .inv-table tbody tr:hover {
      background: #F8FAFC;
    }

    .inv-table tbody tr.row-selected {
      background: #EFF6FF;
    }

    .inv-link {
      color: var(--primary);
      font-weight: 700;
      text-decoration: none;
    }

    .inv-link:hover {
      text-decoration: underline;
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

    .st-paid { background: #DCFCE7; color: #15803D; }
    .st-pending { background: #FEF3C7; color: #B45309; }
    .st-overdue { background: #FEE2E2; color: #DC2626; }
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

    /* ---------------- RIGHT COLUMN: INVOICE PREVIEW ---------------- */
    .preview-wrapper-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .preview-top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
    }

    .preview-title {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .preview-title i { color: var(--primary); }

    .btn-download-pdf {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-download-pdf:hover {
      background: #F8FAFC;
      border-color: #CBD5E1;
    }

    /* Invoice Paper Sheet */
    .invoice-sheet {
      border: 1px solid #E2E8F0;
      border-radius: 12px;
      padding: 20px 20px 28px;
      background: #FFFFFF;
      position: relative;
      overflow: hidden;
    }

    .invoice-sheet::after {
      content: '';
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      height: 16px;
      background: linear-gradient(90deg, rgba(16, 185, 129, 0.28), rgba(6, 182, 212, 0.25), rgba(37, 99, 235, 0.22));
      border-top-left-radius: 50% 8px;
      border-top-right-radius: 50% 8px;
    }

    .sheet-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 14px;
    }

    .sheet-brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .sheet-brand-icon {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      background: linear-gradient(135deg, #2563EB, #1D4ED8);
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      font-size: 16px;
    }

    .sheet-brand-text h2 {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.2;
    }

    .sheet-brand-text span {
      font-size: 10px;
      color: var(--text-muted);
      font-weight: 600;
    }

    .sheet-invoice-meta {
      text-align: right;
    }

    .sheet-invoice-meta h3 {
      font-size: 18px;
      font-weight: 800;
      letter-spacing: 0.04em;
      color: var(--text-main);
      margin-bottom: 3px;
    }

    .sheet-invoice-meta p {
      font-size: 10.5px;
      color: var(--text-muted);
      line-height: 1.45;
    }

    .sheet-billed-row {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 14px;
      font-size: 11.5px;
    }

    .billed-to h4 {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 700;
      margin-bottom: 4px;
    }

    .billed-to .b-name {
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 3px;
    }

    .billed-to p {
      font-size: 10.5px;
      color: var(--text-muted);
      line-height: 1.45;
    }

    .course-meta-box {
      background: #F8FAFC;
      border: 1px solid var(--border-light);
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 10.5px;
      display: flex;
      flex-direction: column;
      gap: 5px;
      min-width: 175px;
    }

    .cm-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }

    .cm-k { color: var(--text-muted); }
    .cm-v { font-weight: 700; color: var(--text-main); }

    /* Particulars Table */
    .particulars-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 11px;
      margin-bottom: 14px;
      border: 1px solid var(--border-light);
      border-radius: 8px;
      overflow: hidden;
    }

    .particulars-table th {
      background: #F8FAFC;
      color: var(--text-muted);
      font-weight: 700;
      padding: 7px 10px;
      text-align: left;
      border-bottom: 1px solid var(--border);
    }

    .particulars-table th:last-child,
    .particulars-table td:last-child {
      text-align: right;
    }

    .particulars-table td {
      padding: 8px 10px;
      color: var(--text-main);
      font-weight: 600;
      border-bottom: 1px solid var(--border-light);
    }

    .particulars-table tr.total-row td {
      font-weight: 800;
      background: #FAFBFD;
      border-bottom: none;
    }

    /* Side-by-Side Payment & Installment Boxes */
    .sheet-boxes-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      margin-bottom: 16px;
    }

    @media (max-width: 520px) {
      .sheet-boxes-grid {
        grid-template-columns: 1fr;
      }
    }

    .sheet-mini-card {
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px;
      background: #FFFFFF;
    }

    .sheet-mini-card.blue-bg {
      background: #F0F7FF;
      border-color: #DBEAFE;
    }

    .mini-card-head {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 5px;
      margin-bottom: 8px;
    }

    .mini-card-head i { color: var(--primary); }

    .sum-item {
      display: flex;
      justify-content: space-between;
      font-size: 11px;
      margin-bottom: 5px;
    }

    .sum-item span { color: var(--text-muted); }
    .sum-item strong { color: var(--text-main); }

    .outstanding-bar {
      background: #FEE2E2;
      color: #DC2626;
      border-radius: 6px;
      padding: 5px 8px;
      display: flex;
      justify-content: space-between;
      font-size: 11px;
      font-weight: 700;
      margin-top: 4px;
    }

    .inst-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      margin-bottom: 7px;
      font-size: 10.5px;
    }

    .inst-left {
      display: flex;
      align-items: flex-start;
      gap: 6px;
    }

    .inst-left i { margin-top: 2px; font-size: 11px; }
    .inst-label { font-weight: 700; color: var(--text-main); line-height: 1.2; }
    .inst-date { font-size: 9.5px; color: var(--text-muted); }

    /* Footer Terms + Signature */
    .sheet-footer {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 10px;
      margin-top: 8px;
      padding-bottom: 8px;
    }

    .terms-box h5 {
      font-size: 10.5px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 4px;
    }

    .terms-box ul {
      list-style: disc;
      padding-left: 14px;
      font-size: 9.5px;
      color: var(--text-muted);
      line-height: 1.45;
    }

    .sig-box {
      text-align: right;
      flex-shrink: 0;
    }

    .sig-box strong {
      display: block;
      font-size: 10.5px;
      color: var(--text-main);
    }

    .sig-box span {
      font-size: 9.5px;
      color: var(--text-muted);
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

    @media print {
      aside.sidebar, header.top-header, .breadcrumbs, .page-header-row, .kpi-grid, .left-column, .preview-top-bar {
        display: none !important;
      }
      .workspace-grid {
        grid-template-columns: 1fr !important;
      }
      .preview-wrapper-card {
        border: none !important;
        box-shadow: none !important;
      }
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
          <input type="text" id="topSearchInput" placeholder="Search students, invoices, invoice number..." onkeyup="applyFilters()">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('386 pending invoices awaiting settlement')" title="Notifications">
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
        <span class="current">Invoices</span>
      </div>

      <!-- HEADER ROW -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-regular fa-file-lines"></i>
          </div>
          <div class="page-title-text">
            <h1>Invoices</h1>
            <p>Create, manage and track student invoices for course enrollments and payments.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" onchange="showToast('Filtered period: ' + this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-primary" onclick="openModal('modalCreateInvoice')">
            <i class="fa-solid fa-plus"></i> Create Invoice
          </button>

          <button class="btn-outline" onclick="downloadReportCSV()">
            <i class="fa-solid fa-download"></i> Download Report
          </button>
        </div>
      </div>

      <!-- 6 KPI CARDS -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-regular fa-file-lines"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">3,248</div>
            <div class="kpi-lbl">Total Invoices</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">2,862</div>
            <div class="kpi-lbl">Paid Invoices</div>
            <div class="kpi-sub">(88%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber"><i class="fa-regular fa-clock"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">386</div>
            <div class="kpi-lbl">Pending Invoices</div>
            <div class="kpi-sub">(12%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-pink"><i class="fa-solid fa-indian-rupee-sign"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,36,00,000</div>
            <div class="kpi-lbl">Invoice Value</div>
            <div class="kpi-sub muted">(Total)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue"><i class="fa-solid fa-coins"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹1,08,00,000</div>
            <div class="kpi-lbl">Paid Amount</div>
            <div class="kpi-sub muted">(79%)</div>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple"><i class="fa-solid fa-sack-dollar"></i></div>
          <div class="kpi-body">
            <div class="kpi-val">₹28,00,000</div>
            <div class="kpi-lbl">Outstanding Amount</div>
            <div class="kpi-sub muted">(21%)</div>
          </div>
        </div>
      </div>

      <!-- MAIN 2-COLUMN WORKSPACE -->
      <div class="workspace-grid">

        <!-- LEFT COLUMN: TABS + TABLE -->
        <div class="left-column">
          <div class="subnav-tabs">
            <button class="subnav-tab active" onclick="filterByTab(this, 'All Status')">
              <i class="fa-regular fa-file-lines"></i> All Invoices
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Paid')">
              <i class="fa-regular fa-square-check"></i> Paid
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Pending')">
              <i class="fa-regular fa-clock"></i> Pending
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Overdue')">
              <i class="fa-solid fa-circle-exclamation"></i> Overdue
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Cancelled')">
              <i class="fa-regular fa-circle-xmark"></i> Cancelled
            </button>
            <button class="subnav-tab" onclick="filterByTab(this, 'Draft')">
              <i class="fa-regular fa-note-sticky"></i> Drafts
            </button>
          </div>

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
                <label>Subscription Month</label>
                <select class="filter-select" id="filterMonth" onchange="applyFilters()">
                  <option value="All Months">All Months</option>
                  <option value="Nov 2026">Nov 2026</option>
                  <option value="Oct 2026">Oct 2026</option>
                </select>
              </div>

              <div class="filter-col">
                <label>Invoice Status</label>
                <select class="filter-select" id="filterStatus" onchange="applyFilters()">
                  <option value="All Status">All Status</option>
                  <option value="Paid">Paid</option>
                  <option value="Pending">Pending</option>
                  <option value="Overdue">Overdue</option>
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
                  <input type="text" id="tableSearchInput" placeholder="Search by student, invoice no..." onkeyup="applyFilters()">
                </div>
              </div>
            </div>

            <div class="table-wrap">
              <table class="inv-table">
                <thead>
                  <tr>
                    <th><input type="checkbox" onclick="toggleAllRows(this.checked)"></th>
                    <th>#</th>
                    <th>Invoice No.</th>
                    <th>Student Name<br><span style="font-weight:500;font-size:10px;">(Student ID)</span></th>
                    <th>Course</th>
                    <th>Amount</th>
                    <th>Paid</th>
                    <th>Due</th>
                    <th>Issue Date</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody id="invoicesTableBody">
                  <!-- Populated by JS / API -->
                </tbody>
              </table>
            </div>

            <div class="pagination-bar">
              <div id="paginationSummary">Showing 1 to 8 of 3,248 invoices</div>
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
        </div>

        <!-- RIGHT COLUMN: LIVE INVOICE PREVIEW -->
        <div class="preview-wrapper-card">
          <div class="preview-top-bar">
            <div class="preview-title">
              <i class="fa-regular fa-eye"></i> Invoice Preview
            </div>
            <button class="btn-download-pdf" onclick="window.print()">
              <i class="fa-solid fa-download"></i> Download PDF
            </button>
          </div>

          <div class="invoice-sheet" id="invoiceSheet">
            <div class="sheet-head">
              <div class="sheet-brand">
                <div class="sheet-brand-icon">E</div>
                <div class="sheet-brand-text">
                  <h2>Edurup Learning</h2>
                  <span>Learn · Practice · Internship</span>
                </div>
              </div>
              <div class="sheet-invoice-meta">
                <h3>INVOICE</h3>
                <p id="prevInvoiceNo">Invoice No: INV-2026-0347</p>
                <p id="prevIssueDate">Issue Date: Nov 22, 2026</p>
              </div>
            </div>

            <div class="sheet-billed-row">
              <div class="billed-to">
                <h4>Billed To</h4>
                <div class="b-name" id="prevStudentName">Rahul Sharma</div>
                <p id="prevStudentId">Student ID: EDU-S-10433</p>
                <p id="prevEmail">Email: rahul.sharma@gmail.com</p>
                <p id="prevPhone">Phone: +91 98765 43210</p>
              </div>

              <div class="course-meta-box">
                <div class="cm-row">
                  <span class="cm-k">Course:</span>
                  <span class="course-pill" id="prevCourseBadge" style="background:#EDE9FE;color:#6D28D9;">Data Science</span>
                </div>
                <div class="cm-row">
                  <span class="cm-k">Subscription Month:</span>
                  <span class="cm-v" id="prevSubMonth">Nov 2026</span>
                </div>
                <div class="cm-row">
                  <span class="cm-k">Payment Plan:</span>
                  <span class="cm-v" id="prevPayPlan">2 Installments</span>
                </div>
              </div>
            </div>

            <table class="particulars-table">
              <thead>
                <tr>
                  <th style="width:28px;">#</th>
                  <th>Particulars</th>
                  <th>Amount</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>1</td>
                  <td id="prevParticulars">Data Science Course - Training + Internship</td>
                  <td id="prevPartAmt">₹40,000</td>
                </tr>
                <tr class="total-row">
                  <td></td>
                  <td style="text-align:center;">Total Course Fee</td>
                  <td id="prevTotalFee">₹40,000</td>
                </tr>
              </tbody>
            </table>

            <div class="sheet-boxes-grid">
              <div class="sheet-mini-card blue-bg">
                <div class="mini-card-head">
                  <i class="fa-regular fa-credit-card"></i> Payment Summary
                </div>
                <div class="sum-item">
                  <span>Total Amount</span>
                  <strong id="prevSumTotal">₹40,000</strong>
                </div>
                <div class="sum-item">
                  <span>Amount Paid</span>
                  <strong id="prevSumPaid">₹20,000</strong>
                </div>
                <div class="outstanding-bar">
                  <span>Outstanding Amount</span>
                  <span id="prevSumDue">₹20,000</span>
                </div>
              </div>

              <div class="sheet-mini-card">
                <div class="mini-card-head">
                  <i class="fa-regular fa-calendar-check"></i> Installment Details
                </div>
                <div id="prevInstallmentsList">
                  <div class="inst-item">
                    <div class="inst-left">
                      <i class="fa-solid fa-circle-check" style="color:#16A34A;"></i>
                      <div>
                        <div class="inst-label">1st Installment</div>
                        <div class="inst-date">Paid on Nov 22, 2026</div>
                      </div>
                    </div>
                    <strong>₹20,000</strong>
                  </div>
                  <div class="inst-item">
                    <div class="inst-left">
                      <i class="fa-regular fa-circle" style="color:#94A3B8;"></i>
                      <div>
                        <div class="inst-label">2nd Installment</div>
                        <div class="inst-date">Due on Dec 22, 2026</div>
                      </div>
                    </div>
                    <strong>₹20,000</strong>
                  </div>
                </div>
              </div>
            </div>

            <div class="sheet-footer">
              <div class="terms-box">
                <h5>Terms & Conditions</h5>
                <ul>
                  <li>This invoice is for the Edurup Learning course enrollment.</li>
                  <li>Fees are payable as per the selected payment plan.</li>
                  <li>This is a computer generated invoice and does not require a signature.</li>
                </ul>
              </div>

              <div class="sig-box">
                <svg width="86" height="28" viewBox="0 0 90 30" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M8 22C16 14 24 6 28 14C31 20 38 11 45 16C52 21 63 8 76 15C80 17 84 14 87 12" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <strong>Edurup Learning</strong>
                <span>Authorized Signatory</span>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  </main>

  <!-- ================= CREATE INVOICE MODAL ================= -->
  <div class="modal-overlay" id="modalCreateInvoice" onclick="handleBackdrop(event, 'modalCreateInvoice')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3>Create New Student Invoice</h3>
        <button class="btn-modal-close" onclick="closeModal('modalCreateInvoice')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student Name *</label>
          <input type="text" class="form-input" id="invStuName" placeholder="e.g. Rohan Mehta">
        </div>
        <div class="form-group">
          <label>Student Email</label>
          <input type="email" class="form-input" id="invStuEmail" placeholder="rohan.mehta@gmail.com">
        </div>
        <div class="form-group">
          <label>Course</label>
          <select class="form-input" id="invCourse">
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science" selected>Data Science</option>
            <option value="Full Stack Developer">Full Stack Developer</option>
            <option value="Digital Marketing">Digital Marketing</option>
          </select>
        </div>
        <div class="form-group">
          <label>Course Fee Amount (₹)</label>
          <input type="number" class="form-input" id="invTotal" value="40000">
        </div>
        <div class="form-group">
          <label>Initial Paid Amount (₹)</label>
          <input type="number" class="form-input" id="invPaid" value="20000">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-outline" onclick="closeModal('modalCreateInvoice')">Cancel</button>
        <button class="btn-primary" onclick="submitCreateInvoice()">Generate Invoice</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allInvoices = [];
    let selectedInvoiceNo = 'INV-2026-0347';

    function formatINR(num) {
      return '₹' + Number(num || 0).toLocaleString('en-IN');
    }

    function getStatusClass(st) {
      if (st === 'Paid') return 'st-paid';
      if (st === 'Pending') return 'st-pending';
      if (st === 'Overdue') return 'st-overdue';
      return 'st-cancelled';
    }

    function renderTable(rows) {
      const tbody = document.getElementById('invoicesTableBody');
      if (!tbody) return;
      if (!rows.length) {
        tbody.innerHTML = '<tr><td colspan="11" style="text-align:center; padding:24px; color:var(--text-muted);">No matching invoices found.</td></tr>';
        return;
      }

      tbody.innerHTML = rows.map(inv => {
        const isSel = inv.invoiceNo === selectedInvoiceNo;
        return `
          <tr class="${isSel ? 'row-selected' : ''}" onclick="selectInvoice('${inv.invoiceNo}')">
            <td onclick="event.stopPropagation()"><input type="checkbox" class="row-chk"></td>
            <td>${inv.order}</td>
            <td><a href="javascript:void(0)" class="inv-link" onclick="event.stopPropagation(); selectInvoice('${inv.invoiceNo}')">${inv.invoiceNo}</a></td>
            <td>
              <div class="student-cell">
                <div class="stu-avatar" style="background:${inv.avatarBg};color:${inv.avatarColor};">${inv.initials}</div>
                <div>
                  <div class="stu-name">${inv.studentName}</div>
                  <div class="stu-id">${inv.studentId}</div>
                </div>
              </div>
            </td>
            <td><span class="course-pill" style="background:${inv.courseBg};color:${inv.courseColor};">${inv.course}</span></td>
            <td>${formatINR(inv.amount)}</td>
            <td><strong>${formatINR(inv.paidAmount)}</strong></td>
            <td>${formatINR(inv.dueAmount)}</td>
            <td>${inv.issueDate}</td>
            <td><span class="status-badge ${getStatusClass(inv.status)}">${inv.status}</span></td>
            <td>
              <div class="action-icons">
                <button class="action-icon-btn" title="Preview Invoice" onclick="event.stopPropagation(); selectInvoice('${inv.invoiceNo}')"><i class="fa-regular fa-eye"></i></button>
                <button class="action-more-btn" title="Mark Paid" onclick="event.stopPropagation(); markInvoicePaid('${inv.invoiceNo}')"><i class="fa-solid fa-ellipsis"></i></button>
              </div>
            </td>
          </tr>
        `;
      }).join('');
    }

    function selectInvoice(invoiceNo) {
      const inv = allInvoices.find(i => i.invoiceNo === invoiceNo);
      if (!inv) return;
      selectedInvoiceNo = invoiceNo;
      renderTable(getFilteredRows());

      document.getElementById('prevInvoiceNo').textContent = `Invoice No: ${inv.invoiceNo}`;
      document.getElementById('prevIssueDate').textContent = `Issue Date: ${inv.issueDate}`;
      document.getElementById('prevStudentName').textContent = inv.studentName;
      document.getElementById('prevStudentId').textContent = `Student ID: ${inv.studentId}`;
      document.getElementById('prevEmail').textContent = `Email: ${inv.email}`;
      document.getElementById('prevPhone').textContent = `Phone: ${inv.phone}`;

      const badge = document.getElementById('prevCourseBadge');
      badge.textContent = inv.course;
      badge.style.background = inv.courseBg;
      badge.style.color = inv.courseColor;

      document.getElementById('prevSubMonth').textContent = inv.subscriptionMonth;
      document.getElementById('prevPayPlan').textContent = inv.paymentPlan;
      document.getElementById('prevParticulars').textContent = inv.particulars;
      document.getElementById('prevPartAmt').textContent = formatINR(inv.amount);
      document.getElementById('prevTotalFee').textContent = formatINR(inv.amount);

      document.getElementById('prevSumTotal').textContent = formatINR(inv.amount);
      document.getElementById('prevSumPaid').textContent = formatINR(inv.paidAmount);
      document.getElementById('prevSumDue').textContent = formatINR(inv.dueAmount);

      const instContainer = document.getElementById('prevInstallmentsList');
      instContainer.innerHTML = (inv.installments || []).map(ins => `
        <div class="inst-item">
          <div class="inst-left">
            <i class="${ins.status === 'Paid' ? 'fa-solid fa-circle-check' : 'fa-regular fa-circle'}" style="color:${ins.status === 'Paid' ? '#16A34A' : '#94A3B8'};"></i>
            <div>
              <div class="inst-label">${ins.label}</div>
              <div class="inst-date">${ins.dateNote}</div>
            </div>
          </div>
          <strong>${formatINR(ins.amount)}</strong>
        </div>
      `).join('');
    }

    function getFilteredRows() {
      const course = document.getElementById('filterCourse').value;
      const month = document.getElementById('filterMonth').value;
      const status = document.getElementById('filterStatus').value;
      const q = (document.getElementById('tableSearchInput').value || document.getElementById('topSearchInput').value || '').trim().toLowerCase();

      return allInvoices.filter(inv => {
        if (course !== 'All Courses' && inv.course !== course) return false;
        if (month !== 'All Months' && inv.subscriptionMonth !== month) return false;
        if (status !== 'All Status' && inv.status !== status) return false;
        if (q) {
          const hay = `${inv.invoiceNo} ${inv.studentName} ${inv.studentId} ${inv.course}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function applyFilters() {
      const rows = getFilteredRows();
      renderTable(rows);
      document.getElementById('paginationSummary').textContent = `Showing 1 to ${rows.length} of 3,248 invoices`;
    }

    function filterByTab(btn, statusVal) {
      document.querySelectorAll('.subnav-tab').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const sel = document.getElementById('filterStatus');
      if (['All Status', 'Paid', 'Pending', 'Overdue'].includes(statusVal)) {
        sel.value = statusVal;
        applyFilters();
      } else {
        sel.value = 'All Status';
        renderTable([]);
        document.getElementById('paginationSummary').textContent = `Showing 0 ${statusVal} invoices`;
        showToast(`No ${statusVal.toLowerCase()} invoices recorded`);
      }
    }

    function submitCreateInvoice() {
      const studentName = document.getElementById('invStuName').value.trim() || 'Rohan Mehta';
      const email = document.getElementById('invStuEmail').value.trim();
      const course = document.getElementById('invCourse').value;
      const amount = Number(document.getElementById('invTotal').value) || 40000;
      const paidAmount = Number(document.getElementById('invPaid').value) || 0;

      fetch('/api/admin/finance/invoices/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ studentName, email, course, amount, paidAmount })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalCreateInvoice');
        if (res.success && res.invoices) {
          allInvoices = res.invoices;
          if (res.invoice) selectedInvoiceNo = res.invoice.invoiceNo;
          applyFilters();
          if (res.invoice) selectInvoice(res.invoice.invoiceNo);
          showToast(res.message || 'Invoice created!');
        }
      });
    }

    function markInvoicePaid(invoiceNo) {
      fetch('/api/admin/finance/invoices/mark-paid', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ invoiceNo })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success && res.invoices) {
          allInvoices = res.invoices;
          applyFilters();
          selectInvoice(invoiceNo);
          showToast(res.message);
        }
      });
    }

    function downloadReportCSV() {
      const rows = [
        ['Order', 'Invoice No', 'Student ID', 'Student Name', 'Course', 'Amount', 'Paid', 'Due', 'Issue Date', 'Status'],
        ...allInvoices.map(i => [i.order, i.invoiceNo, i.studentId, i.studentName, i.course, i.amount, i.paidAmount, i.dueAmount, i.issueDate, i.status])
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = 'finance_invoices_report.csv';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('Invoices report CSV downloaded!');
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
      fetch('/api/admin/finance/invoices')
        .then(r => r.json())
        .then(res => {
          if (res.success && res.invoices) {
            allInvoices = res.invoices;
            const defaultTarget = allInvoices.find(i => i.invoiceNo === 'INV-2026-0347') || allInvoices[0];
            if (defaultTarget) {
              selectedInvoiceNo = defaultTarget.invoiceNo;
              applyFilters();
              selectInvoice(defaultTarget.invoiceNo);
            }
          }
        });
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-invoices.html',
    'admin-finance-invoices.html',
    'admin-invoice.html',
    'invoices.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-invoices.html and aliases successfully!")
