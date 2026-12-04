import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Finance Overview | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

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
      --success: #16A34A;
      --success-light: #DCFCE7;
      --warning: #F59E0B;
      --warning-light: #FEF3C7;
      --danger: #DC2626;
      --danger-light: #FEE2E2;
      --purple: #7C3AED;
      --purple-light: #F3E8FF;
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

    /* ---------------- MAIN WRAPPER ---------------- */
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
      max-width: 1560px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 18px;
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

    .header-controls {
      display: flex;
      align-items: center;
      gap: 12px;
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
      transition: all 0.2s;
    }

    .period-select:hover {
      border-color: #CBD5E1;
    }

    .btn-add-payment {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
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

    .btn-add-payment:hover {
      background: var(--primary-hover);
      transform: translateY(-1px);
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

    @media (max-width: 600px) {
      .subnav-tabs {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .subnav-tab {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 10px 14px;
      border-radius: 10px;
      font-size: 13px;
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

    .subnav-tab i {
      font-size: 13px;
      opacity: 0.85;
    }

    .subnav-tab.active i {
      opacity: 1;
    }

    /* ---------------- 6 KPI CARDS ROW ---------------- */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 14px;
    }

    @media (max-width: 1380px) {
      .kpi-grid {
        grid-template-columns: repeat(3, 1fr);
      }
    }

    @media (max-width: 768px) {
      .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    @media (max-width: 480px) {
      .kpi-grid {
        grid-template-columns: 1fr;
      }
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px 16px;
      display: flex;
      align-items: flex-start;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: transform 0.2s, box-shadow 0.2s;
    }

    .kpi-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 18px rgba(15, 23, 42, 0.04);
    }

    .kpi-icon-box {
      width: 42px;
      height: 42px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 17px;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .kpi-green-icon { background: #DCFCE7; color: #16A34A; }
    .kpi-blue-icon { background: #EFF6FF; color: #2563EB; }
    .kpi-amber-icon { background: #FEF3C7; color: #D97706; }
    .kpi-purple-icon { background: #F3E8FF; color: #9333EA; }
    .kpi-rose-icon { background: #FFE4E6; color: #E11D48; }

    .kpi-body {
      min-width: 0;
      flex: 1;
    }

    .kpi-val {
      font-size: 18px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.2;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .kpi-lbl {
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      margin-bottom: 6px;
    }

    .kpi-badge {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
    }

    .badge-up { background: #DCFCE7; color: #15803D; }
    .badge-down { background: #FEE2E2; color: #DC2626; }
    .badge-rose { background: #FFE4E6; color: #E11D48; }

    /* ---------------- ROW 2: 3 ANALYTICS CARDS ---------------- */
    .analytics-grid-3 {
      display: grid;
      grid-template-columns: 1.15fr 1fr 1fr;
      gap: 16px;
    }

    @media (max-width: 1220px) {
      .analytics-grid-3 {
        grid-template-columns: 1fr;
      }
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

    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 14px;
    }

    .card-title-left {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .card-title-left i {
      color: var(--primary);
      font-size: 15px;
    }

    .trend-meta {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 11.5px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .trend-chart-wrap {
      position: relative;
      height: 195px;
      width: 100%;
    }

    /* Fee Collection Status Donut */
    .donut-layout {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
      flex: 1;
    }

    @media (max-width: 500px) {
      .donut-layout {
        flex-direction: column;
      }
    }

    .donut-container {
      position: relative;
      width: 155px;
      height: 155px;
      flex-shrink: 0;
    }

    .donut-center-label {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      pointer-events: none;
      text-align: center;
    }

    .donut-center-val {
      font-size: 17px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.15;
    }

    .donut-center-sub {
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      line-height: 1.2;
    }

    .donut-legend {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .legend-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12.5px;
    }

    .legend-label {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 600;
      color: var(--text-main);
    }

    .legend-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .dot-green { background: #16A34A; }
    .dot-amber { background: #F59E0B; }

    .legend-val {
      font-weight: 700;
      color: var(--text-main);
      font-size: 12px;
    }

    .legend-val span {
      font-weight: 600;
      color: var(--text-muted);
      margin-left: 2px;
    }

    .collection-rate-box {
      background: #DCFCE7;
      border-radius: 10px;
      padding: 10px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 4px;
    }

    .collection-rate-box span {
      font-size: 12.5px;
      font-weight: 700;
      color: #166534;
    }

    .collection-rate-box strong {
      font-size: 16px;
      font-weight: 800;
      color: #15803D;
    }

    /* Progress Bar Lists (Outstanding Dues & Course Revenue) */
    .bar-list {
      display: flex;
      flex-direction: column;
      gap: 14px;
      flex: 1;
      justify-content: center;
    }

    .bar-row {
      display: grid;
      grid-template-columns: 125px 1fr auto;
      align-items: center;
      gap: 12px;
      font-size: 12.5px;
    }

    .bar-row-name {
      font-weight: 600;
      color: var(--text-main);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .bar-track {
      height: 9px;
      background: #F1F5F9;
      border-radius: 99px;
      overflow: hidden;
    }

    .bar-fill-pink {
      height: 100%;
      background: linear-gradient(90deg, #F43F5E, #FB7185);
      border-radius: 99px;
      transition: width 0.4s ease;
    }

    .bar-fill-blue {
      height: 100%;
      background: linear-gradient(90deg, #2563EB, #3B82F6);
      border-radius: 99px;
      transition: width 0.4s ease;
    }

    .bar-row-val {
      font-weight: 700;
      color: var(--text-main);
      font-size: 12px;
      white-space: nowrap;
    }

    .bar-row-val span {
      color: var(--text-muted);
      font-weight: 600;
      margin-left: 4px;
    }

    /* ---------------- ROW 3 & ROW 4: 2-COLUMN SPLIT ---------------- */
    .split-grid-main {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 16px;
    }

    @media (max-width: 1180px) {
      .split-grid-main {
        grid-template-columns: 1fr;
      }
    }

    .link-action {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--primary);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      cursor: pointer;
      border: none;
      background: none;
    }

    .link-action:hover {
      text-decoration: underline;
    }

    /* Recent Transactions Table */
    .table-wrap {
      overflow-x: auto;
    }

    .tx-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12.5px;
      text-align: left;
    }

    .tx-table th {
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11.5px;
      padding: 10px 10px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }

    .tx-table td {
      padding: 11px 10px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
    }

    .tx-table tr:last-child td {
      border-bottom: none;
    }

    .tx-table tr:hover {
      background: #F8FAFC;
    }

    .course-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 7px;
      font-size: 11.5px;
      font-weight: 600;
    }

    .pill-payment {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 7px;
      font-size: 11px;
      font-weight: 700;
      background: #DCFCE7;
      color: #15803D;
    }

    .pill-success {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 7px;
      font-size: 11px;
      font-weight: 700;
      background: #DCFCE7;
      color: #15803D;
    }

    /* Quick Actions 3x2 Grid */
    .quick-actions-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      flex: 1;
    }

    @media (max-width: 600px) {
      .quick-actions-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .quick-action-tile {
      border-radius: 12px;
      padding: 16px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 8px;
      cursor: pointer;
      border: 1px solid transparent;
      transition: all 0.2s ease;
      text-align: center;
    }

    .quick-action-tile:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 14px rgba(15, 23, 42, 0.06);
    }

    .quick-action-tile i {
      font-size: 20px;
    }

    .quick-action-tile span {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-main);
    }

    .qa-blue { background: #EFF6FF; color: #2563EB; }
    .qa-blue:hover { border-color: #BFDBFE; }

    .qa-purple { background: #F5F3FF; color: #7C3AED; }
    .qa-purple:hover { border-color: #DDD6FE; }

    .qa-amber { background: #FEF9C3; color: #D97706; }
    .qa-amber:hover { border-color: #FDE68A; }

    .qa-rose { background: #FFF1F2; color: #E11D48; }
    .qa-rose:hover { border-color: #FECDD3; }

    .qa-green { background: #ECFDF5; color: #16A34A; }
    .qa-green:hover { border-color: #BBF7D0; }

    .qa-slate { background: #EFF6FF; color: #1D4ED8; }
    .qa-slate:hover { border-color: #CBD5E1; }

    /* Financial Summary 5 Tiles Row */
    .summary-tiles-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
      flex: 1;
    }

    @media (max-width: 900px) {
      .summary-tiles-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .summary-tile {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      gap: 6px;
    }

    .summary-tile.profit-highlight {
      background: #ECFDF5;
      border-color: #BBF7D0;
    }

    .summary-tile-icon {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
    }

    .sum-icon-green { background: #DCFCE7; color: #16A34A; }
    .sum-icon-blue { background: #DBEAFE; color: #2563EB; }
    .sum-icon-amber { background: #FEF3C7; color: #D97706; }
    .sum-icon-pink { background: #FFE4E6; color: #E11D48; }

    .summary-tile-val {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .profit-highlight .summary-tile-val {
      color: #16A34A;
    }

    .summary-tile-lbl {
      font-size: 11px;
      font-weight: 600;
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

    .modal-overlay.open {
      display: flex;
    }

    .modal-dialog {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 520px;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      overflow: hidden;
    }

    .modal-dialog.modal-wide {
      max-width: 780px;
    }

    .modal-head {
      padding: 18px 22px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-head h3 {
      font-size: 16px;
      font-weight: 700;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn-modal-close {
      background: none;
      border: none;
      font-size: 18px;
      color: var(--text-muted);
      cursor: pointer;
    }

    .modal-body {
      padding: 20px 22px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      max-height: 75vh;
      overflow-y: auto;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .form-group label {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .form-input {
      padding: 10px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      outline: none;
    }

    .form-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    .modal-footer {
      padding: 14px 22px;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: flex-end;
      gap: 10px;
    }

    .btn-secondary {
      padding: 9px 16px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-primary-submit {
      padding: 9px 18px;
      border-radius: 8px;
      border: none;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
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
          <input type="text" id="financeSearchInput" placeholder="Search students, payments, invoices..." onkeyup="filterTransactions(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('3 fee reminders scheduled today')" title="Notifications">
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
        <span class="current">Overview</span>
      </div>

      <!-- TITLE & ACTIONS -->
      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-layer-group"></i>
          </div>
          <div class="page-title-text">
            <h1>Finance Overview</h1>
            <p>Track fees, payments, dues, expenses and overall financial performance.</p>
          </div>
        </div>

        <div class="header-controls">
          <div class="period-select-wrap">
            <i class="fa-regular fa-calendar"></i>
            <select class="period-select" id="periodSelector" onchange="changeFinancePeriod(this.value)">
              <option value="Last 6 Months" selected>Last 6 Months</option>
              <option value="Last 30 Days">Last 30 Days</option>
              <option value="Last 1 Year">Last 1 Year</option>
            </select>
          </div>

          <button class="btn-add-payment" onclick="openModal('modalAddPayment')">
            <i class="fa-solid fa-plus"></i> Add Payment
          </button>
        </div>
      </div>

      <!-- SUB-NAV TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" onclick="setActiveTab(this, 'overview')">
          <i class="fa-solid fa-chart-column"></i> Overview
        </button>
        <button class="subnav-tab" onclick="window.location.href='admin-fees-payments.html'">
          <i class="fa-regular fa-credit-card"></i> Fees & Payments
        </button>
        <button class="subnav-tab" onclick="window.location.href='admin-invoices.html'">
          <i class="fa-regular fa-file-lines"></i> Invoices
        </button>
        <button class="subnav-tab" onclick="window.location.href='admin-expenses.html'">
          <i class="fa-solid fa-layer-group"></i> Expenses
        </button>
        <button class="subnav-tab" onclick="showToast('Net Profit: ' + document.getElementById('sumProfit').textContent + ' (82% Operating Margin)')">
          <i class="fa-solid fa-arrow-trend-up"></i> Profit & Loss
        </button>
        <button class="subnav-tab" onclick="window.location.href='admin-financial-reports.html'">
          <i class="fa-regular fa-file-lines"></i> Reports
        </button>
      </div>

      <!-- ROW 1: 6 KPI CARDS -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green-icon"><i class="fa-solid fa-indian-rupee-sign"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiTotalRevenue">₹1,36,00,000</div>
            <div class="kpi-lbl">Total Revenue</div>
            <span class="kpi-badge badge-up" id="kpiRevGrowth">↑ +28%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-blue-icon"><i class="fa-solid fa-users"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiFeesCollected">₹1,08,00,000</div>
            <div class="kpi-lbl">Fees Collected</div>
            <span class="kpi-badge badge-up" id="kpiCollGrowth">↑ +25%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-amber-icon"><i class="fa-solid fa-wallet"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiOutstandingDues">₹28,00,000</div>
            <div class="kpi-lbl">Outstanding Dues</div>
            <span class="kpi-badge badge-down" id="kpiDuesGrowth">↓ -12%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-purple-icon"><i class="fa-solid fa-graduation-cap"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiEnrollments">3,248</div>
            <div class="kpi-lbl">Total Enrollments</div>
            <span class="kpi-badge badge-up" id="kpiEnrollGrowth">↑ +18%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-green-icon"><i class="fa-regular fa-circle-check"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiPaidStudents">2,862</div>
            <div class="kpi-lbl">Fully Paid Students</div>
            <span class="kpi-badge badge-up" id="kpiPaidPct">88%</span>
          </div>
        </div>

        <div class="kpi-card">
          <div class="kpi-icon-box kpi-rose-icon"><i class="fa-regular fa-clock"></i></div>
          <div class="kpi-body">
            <div class="kpi-val" id="kpiPendingStudents">386</div>
            <div class="kpi-lbl">Pending Payments</div>
            <span class="kpi-badge badge-rose" id="kpiPendingPct">12%</span>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 ANALYTICS CARDS -->
      <div class="analytics-grid-3">

        <!-- Revenue Trend -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-column"></i> Revenue Trend
            </div>
            <div class="trend-meta">
              <span class="kpi-badge badge-up" id="trendGrowthBadge">↑ +28%</span>
              <span id="trendPeriodLbl">vs previous 6 months</span>
            </div>
          </div>
          <div class="trend-chart-wrap">
            <canvas id="revenueTrendChart"></canvas>
          </div>
        </div>

        <!-- Fee Collection Status -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-graduation-cap"></i> Fee Collection Status
            </div>
          </div>
          <div class="donut-layout">
            <div class="donut-container">
              <canvas id="feeCollectionDonut"></canvas>
              <div class="donut-center-label">
                <div class="donut-center-val" id="donutCenterTotal">₹1.36Cr</div>
                <div class="donut-center-sub">Total<br>Revenue</div>
              </div>
            </div>

            <div class="donut-legend">
              <div class="legend-row">
                <div class="legend-label"><span class="legend-dot dot-green"></span> Collected</div>
                <div class="legend-val" id="legendCollected">₹1,08,00,000 <span>(79%)</span></div>
              </div>
              <div class="legend-row">
                <div class="legend-label"><span class="legend-dot dot-amber"></span> Outstanding</div>
                <div class="legend-val" id="legendOutstanding">₹28,00,000 <span>(21%)</span></div>
              </div>
              <div class="collection-rate-box">
                <span>Collection Rate</span>
                <strong id="collectionRateVal">79%</strong>
              </div>
            </div>
          </div>
        </div>

        <!-- Outstanding Dues (Top Courses) -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-simple"></i> Outstanding Dues (Top Courses)
            </div>
          </div>
          <div class="bar-list" id="outstandingDuesList">
            <div class="bar-row">
              <div class="bar-row-name">Data Analytics</div>
              <div class="bar-track"><div class="bar-fill-pink" style="width: 54%;"></div></div>
              <div class="bar-row-val">₹7,50,000 <span>(27%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Data Science</div>
              <div class="bar-track"><div class="bar-fill-pink" style="width: 42%;"></div></div>
              <div class="bar-row-val">₹6,00,000 <span>(21%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Full Stack Developer</div>
              <div class="bar-track"><div class="bar-fill-pink" style="width: 42%;"></div></div>
              <div class="bar-row-val">₹5,80,000 <span>(21%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Digital Marketing</div>
              <div class="bar-track"><div class="bar-fill-pink" style="width: 30%;"></div></div>
              <div class="bar-row-val">₹4,20,000 <span>(15%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Other Courses</div>
              <div class="bar-track"><div class="bar-fill-pink" style="width: 32%;"></div></div>
              <div class="bar-row-val">₹4,50,000 <span>(16%)</span></div>
            </div>
          </div>
        </div>

      </div>

      <!-- ROW 3: RECENT TRANSACTIONS + QUICK ACTIONS -->
      <div class="split-grid-main">

        <!-- Recent Transactions -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-regular fa-file-lines"></i> Recent Transactions
            </div>
            <button class="link-action" onclick="openModal('modalAllTransactions')">
              View All <i class="fa-solid fa-arrow-right"></i>
            </button>
          </div>
          <div class="table-wrap">
            <table class="tx-table">
              <thead>
                <tr>
                  <th>#</th>
                  <th>Student Name</th>
                  <th>Course</th>
                  <th>Amount</th>
                  <th>Type</th>
                  <th>Payment Mode</th>
                  <th>Status</th>
                  <th>Date</th>
                </tr>
              </thead>
              <tbody id="recentTxBody">
                <tr>
                  <td>1</td>
                  <td><strong>Ananya Kumar</strong></td>
                  <td><span class="course-pill" style="background:#DBEAFE;color:#1D4ED8;">Data Analytics</span></td>
                  <td><strong>₹40,000</strong></td>
                  <td><span class="pill-payment">Payment</span></td>
                  <td>UPI</td>
                  <td><span class="pill-success">Success</span></td>
                  <td>Nov 23, 2026</td>
                </tr>
                <tr>
                  <td>2</td>
                  <td><strong>Rahul Sharma</strong></td>
                  <td><span class="course-pill" style="background:#EDE9FE;color:#6D28D9;">Data Science</span></td>
                  <td><strong>₹20,000</strong></td>
                  <td><span class="pill-payment">Payment</span></td>
                  <td>Net Banking</td>
                  <td><span class="pill-success">Success</span></td>
                  <td>Nov 22, 2026</td>
                </tr>
                <tr>
                  <td>3</td>
                  <td><strong>Priya Verma</strong></td>
                  <td><span class="course-pill" style="background:#FCE7F3;color:#BE185D;">Full Stack Developer</span></td>
                  <td><strong>₹20,000</strong></td>
                  <td><span class="pill-payment">Payment</span></td>
                  <td>Card</td>
                  <td><span class="pill-success">Success</span></td>
                  <td>Nov 22, 2026</td>
                </tr>
                <tr>
                  <td>4</td>
                  <td><strong>Vikram Kumar</strong></td>
                  <td><span class="course-pill" style="background:#FEF3C7;color:#B45309;">Digital Marketing</span></td>
                  <td><strong>₹40,000</strong></td>
                  <td><span class="pill-payment">Payment</span></td>
                  <td>UPI</td>
                  <td><span class="pill-success">Success</span></td>
                  <td>Nov 21, 2026</td>
                </tr>
                <tr>
                  <td>5</td>
                  <td><strong>Sneha Murthy</strong></td>
                  <td><span class="course-pill" style="background:#DBEAFE;color:#1D4ED8;">Data Analytics</span></td>
                  <td><strong>₹20,000</strong></td>
                  <td><span class="pill-payment">Payment</span></td>
                  <td>UPI</td>
                  <td><span class="pill-success">Success</span></td>
                  <td>Nov 21, 2026</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Quick Actions -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-bolt"></i> Quick Actions
            </div>
          </div>
          <div class="quick-actions-grid">
            <button class="quick-action-tile qa-blue" onclick="openModal('modalAddPayment')">
              <i class="fa-regular fa-credit-card"></i>
              <span>Record Payment</span>
            </button>
            <button class="quick-action-tile qa-purple" onclick="openModal('modalInvoice')">
              <i class="fa-solid fa-file-circle-plus"></i>
              <span>Create Invoice</span>
            </button>
            <button class="quick-action-tile qa-amber" onclick="window.location.href='admin-expenses.html'">
              <i class="fa-solid fa-layer-group"></i>
              <span>Add Expense</span>
            </button>
            <button class="quick-action-tile qa-rose" onclick="window.location.href='admin-refunds.html'">
              <i class="fa-solid fa-rotate-left"></i>
              <span>Manage Refund</span>
            </button>
            <button class="quick-action-tile qa-green" onclick="window.location.href='admin-financial-reports.html'">
              <i class="fa-solid fa-chart-simple"></i>
              <span>Generate Report</span>
            </button>
            <button class="quick-action-tile qa-slate" onclick="showToast('Payment Gateway: Razorpay & UPI Active')">
              <i class="fa-solid fa-gear"></i>
              <span>Payment Settings</span>
            </button>
          </div>
        </div>

      </div>

      <!-- ROW 4: FINANCIAL SUMMARY + COURSE-WISE REVENUE -->
      <div class="split-grid-main">

        <!-- Financial Summary -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-pie"></i> Financial Summary
            </div>
          </div>
          <div class="summary-tiles-grid">
            <div class="summary-tile">
              <div class="summary-tile-icon sum-icon-green"><i class="fa-solid fa-indian-rupee-sign"></i></div>
              <div class="summary-tile-val" id="sumRevenue">₹1,36,00,000</div>
              <div class="summary-tile-lbl">Total Revenue</div>
            </div>
            <div class="summary-tile">
              <div class="summary-tile-icon sum-icon-blue"><i class="fa-solid fa-layer-group"></i></div>
              <div class="summary-tile-val" id="sumCollections">₹1,08,00,000</div>
              <div class="summary-tile-lbl">Total Collections</div>
            </div>
            <div class="summary-tile">
              <div class="summary-tile-icon sum-icon-amber"><i class="fa-solid fa-indian-rupee-sign"></i></div>
              <div class="summary-tile-val" id="sumDues">₹28,00,000</div>
              <div class="summary-tile-lbl">Total Dues</div>
            </div>
            <div class="summary-tile">
              <div class="summary-tile-icon sum-icon-pink"><i class="fa-regular fa-credit-card"></i></div>
              <div class="summary-tile-val" id="sumExpenses">₹19,50,000</div>
              <div class="summary-tile-lbl">Total Expenses</div>
            </div>
            <div class="summary-tile profit-highlight">
              <div class="summary-tile-icon sum-icon-green"><i class="fa-solid fa-arrow-trend-up"></i></div>
              <div class="summary-tile-val" id="sumProfit">₹88,50,000</div>
              <div class="summary-tile-lbl">Net Profit</div>
            </div>
          </div>
        </div>

        <!-- Course-wise Revenue -->
        <div class="panel-card">
          <div class="card-header">
            <div class="card-title-left">
              <i class="fa-solid fa-chart-column"></i> Course-wise Revenue
            </div>
            <button class="link-action" onclick="showToast('Course-wise financial breakdown exported')">
              View Details <i class="fa-solid fa-arrow-right"></i>
            </button>
          </div>
          <div class="bar-list" id="courseRevenueList">
            <div class="bar-row">
              <div class="bar-row-name">Data Analytics</div>
              <div class="bar-track"><div class="bar-fill-blue" style="width: 72%;"></div></div>
              <div class="bar-row-val">₹36,00,000 <span>(26%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Data Science</div>
              <div class="bar-track"><div class="bar-fill-blue" style="width: 58%;"></div></div>
              <div class="bar-row-val">₹28,00,000 <span>(21%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Full Stack Developer</div>
              <div class="bar-track"><div class="bar-fill-blue" style="width: 52%;"></div></div>
              <div class="bar-row-val">₹26,00,000 <span>(19%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Digital Marketing</div>
              <div class="bar-track"><div class="bar-fill-blue" style="width: 48%;"></div></div>
              <div class="bar-row-val">₹24,00,000 <span>(18%)</span></div>
            </div>
            <div class="bar-row">
              <div class="bar-row-name">Other Courses</div>
              <div class="bar-track"><div class="bar-fill-blue" style="width: 44%;"></div></div>
              <div class="bar-row-val">₹22,00,000 <span>(16%)</span></div>
            </div>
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
        <h3><i class="fa-solid fa-plus" style="color:var(--primary);"></i> Record Student Payment</h3>
        <button class="btn-modal-close" onclick="closeModal('modalAddPayment')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student Name *</label>
          <input type="text" class="form-input" id="payStudentName" placeholder="e.g. Rohan Mehta">
        </div>
        <div class="form-group">
          <label>Course</label>
          <select class="form-input" id="payCourse">
            <option value="Data Analytics">Data Analytics</option>
            <option value="Data Science">Data Science</option>
            <option value="Full Stack Developer">Full Stack Developer</option>
            <option value="Digital Marketing">Digital Marketing</option>
          </select>
        </div>
        <div class="form-group">
          <label>Amount (₹) *</label>
          <input type="number" class="form-input" id="payAmount" value="25000">
        </div>
        <div class="form-group">
          <label>Payment Mode</label>
          <select class="form-input" id="payMode">
            <option value="UPI">UPI</option>
            <option value="Net Banking">Net Banking</option>
            <option value="Card">Card</option>
          </select>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeModal('modalAddPayment')">Cancel</button>
        <button class="btn-primary-submit" onclick="submitPayment()">Save Payment</button>
      </div>
    </div>
  </div>

  <!-- Add Expense Modal -->
  <div class="modal-overlay" id="modalAddExpense" onclick="handleBackdrop(event, 'modalAddExpense')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-solid fa-layer-group" style="color:#D97706;"></i> Add Operational Expense</h3>
        <button class="btn-modal-close" onclick="closeModal('modalAddExpense')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Expense Category</label>
          <select class="form-input" id="expCategory">
            <option value="Faculty & Mentor Payouts">Faculty & Mentor Payouts</option>
            <option value="Cloud Infrastructure">Cloud Infrastructure</option>
            <option value="Marketing & Campaigns">Marketing & Campaigns</option>
            <option value="Operations">Operations</option>
          </select>
        </div>
        <div class="form-group">
          <label>Amount (₹) *</label>
          <input type="number" class="form-input" id="expAmount" value="50000">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeModal('modalAddExpense')">Cancel</button>
        <button class="btn-primary-submit" onclick="submitExpense()">Record Expense</button>
      </div>
    </div>
  </div>

  <!-- Create Invoice Modal -->
  <div class="modal-overlay" id="modalInvoice" onclick="handleBackdrop(event, 'modalInvoice')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-regular fa-file-lines" style="color:#7C3AED;"></i> Create Student Invoice</h3>
        <button class="btn-modal-close" onclick="closeModal('modalInvoice')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student Name</label>
          <input type="text" class="form-input" id="invStudent" placeholder="e.g. Ananya Kumar">
        </div>
        <div class="form-group">
          <label>Invoice Amount (₹)</label>
          <input type="number" class="form-input" id="invAmount" value="40000">
        </div>
        <div class="form-group">
          <label>Due Date</label>
          <input type="date" class="form-input" id="invDue" value="2026-12-15">
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeModal('modalInvoice')">Cancel</button>
        <button class="btn-primary-submit" onclick="closeModal('modalInvoice'); showToast('Invoice generated and emailed to student!');">Generate Invoice</button>
      </div>
    </div>
  </div>

  <!-- Manage Refund Modal -->
  <div class="modal-overlay" id="modalRefund" onclick="handleBackdrop(event, 'modalRefund')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-solid fa-rotate-left" style="color:#E11D48;"></i> Refund Queue</h3>
        <button class="btn-modal-close" onclick="closeModal('modalRefund')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <p style="font-size:13px; color:var(--text-muted);">Currently there are 0 pending refund requests requiring manual approval.</p>
      </div>
      <div class="modal-footer">
        <button class="btn-primary-submit" onclick="closeModal('modalRefund')">Done</button>
      </div>
    </div>
  </div>

  <!-- All Transactions Modal -->
  <div class="modal-overlay" id="modalAllTransactions" onclick="handleBackdrop(event, 'modalAllTransactions')">
    <div class="modal-dialog modal-wide">
      <div class="modal-head">
        <h3><i class="fa-regular fa-credit-card" style="color:var(--primary);"></i> All Fee Transactions</h3>
        <button class="btn-modal-close" onclick="closeModal('modalAllTransactions')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <table class="tx-table">
          <thead>
            <tr>
              <th>#</th>
              <th>Student Name</th>
              <th>Course</th>
              <th>Amount</th>
              <th>Type</th>
              <th>Mode</th>
              <th>Status</th>
              <th>Date</th>
            </tr>
          </thead>
          <tbody id="modalTxBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let revenueChart = null;
    let collectionDonut = null;
    let cachedTransactions = [];

    // Custom Chart.js plugin for the "₹26.0L" callout pill above Nov peak
    const peakBadgePlugin = {
      id: 'peakBadgePlugin',
      afterDatasetsDraw(chart) {
        const { ctx, data } = chart;
        const meta = chart.getDatasetMeta(0);
        if (!meta || !meta.data || !meta.data.length) return;
        const lastPt = meta.data[meta.data.length - 1];
        const peakText = chart.options.plugins.peakBadgeText || '₹26.0L';

        ctx.save();
        ctx.font = '700 11px "Plus Jakarta Sans", sans-serif';
        const textWidth = ctx.measureText(peakText).width;
        const padX = 10;
        const boxW = textWidth + padX * 2;
        const boxH = 22;
        const x = Math.min(Math.max(lastPt.x - boxW / 2, 10), chart.width - boxW - 6);
        const y = lastPt.y - 34;

        ctx.fillStyle = '#2563EB';
        ctx.beginPath();
        ctx.roundRect(x, y, boxW, boxH, 6);
        ctx.fill();

        // Small pointer triangle
        ctx.beginPath();
        ctx.moveTo(lastPt.x - 4, y + boxH);
        ctx.lineTo(lastPt.x + 4, y + boxH);
        ctx.lineTo(lastPt.x, y + boxH + 5);
        ctx.closePath();
        ctx.fill();

        ctx.fillStyle = '#FFFFFF';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(peakText, x + boxW / 2, y + boxH / 2 + 0.5);
        ctx.restore();
      }
    };

    function initCharts(trend, status) {
      const revCtx = document.getElementById('revenueTrendChart').getContext('2d');
      const gradient = revCtx.createLinearGradient(0, 0, 0, 180);
      gradient.addColorStop(0, 'rgba(37, 99, 235, 0.25)');
      gradient.addColorStop(1, 'rgba(37, 99, 235, 0.0)');

      if (revenueChart) revenueChart.destroy();
      revenueChart = new Chart(revCtx, {
        type: 'line',
        data: {
          labels: trend.labels || ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{
            label: 'Revenue (Lakhs)',
            data: trend.values || [7.5, 13.0, 14.5, 17.0, 20.5, 26.0],
            borderColor: '#2563EB',
            borderWidth: 2.5,
            backgroundColor: gradient,
            fill: true,
            tension: 0.25,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#2563EB',
            pointBorderWidth: 2.5,
            pointRadius: 4.5,
            pointHoverRadius: 6
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          layout: { padding: { top: 28, right: 16, left: 4, bottom: 0 } },
          plugins: {
            legend: { display: false },
            peakBadgeText: trend.peakValue || '₹26.0L',
            tooltip: {
              callbacks: {
                label: (ctx) => ` ₹${ctx.parsed.y}L`
              }
            }
          },
          scales: {
            x: {
              grid: { display: true, color: '#F1F5F9' },
              ticks: { color: '#64748B', font: { size: 11, weight: '600' } }
            },
            y: {
              min: 0,
              max: 30,
              ticks: {
                stepSize: 5,
                color: '#64748B',
                font: { size: 11, weight: '600' },
                callback: (val) => val === 0 ? '₹0' : `₹${val}L`
              },
              grid: { color: '#F1F5F9' }
            }
          }
        },
        plugins: [peakBadgePlugin]
      });

      const donutCtx = document.getElementById('feeCollectionDonut').getContext('2d');
      if (collectionDonut) collectionDonut.destroy();
      collectionDonut = new Chart(donutCtx, {
        type: 'doughnut',
        data: {
          labels: ['Collected', 'Outstanding'],
          datasets: [{
            data: [status.collectedPercentage || 79, status.outstandingPercentage || 21],
            backgroundColor: ['#16A34A', '#F59E0B'],
            borderWidth: 0,
            hoverOffset: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '70%',
          plugins: {
            legend: { display: false }
          }
        }
      });
    }

    function renderFinanceData(fin) {
      if (!fin) return;

      // KPIs
      if (fin.kpis) {
        document.getElementById('kpiTotalRevenue').textContent = fin.kpis.totalRevenue.formatted;
        document.getElementById('kpiRevGrowth').textContent = '↑ ' + fin.kpis.totalRevenue.growth;
        document.getElementById('kpiFeesCollected').textContent = fin.kpis.feesCollected.formatted;
        document.getElementById('kpiCollGrowth').textContent = '↑ ' + fin.kpis.feesCollected.growth;
        document.getElementById('kpiOutstandingDues').textContent = fin.kpis.outstandingDues.formatted;
        document.getElementById('kpiDuesGrowth').textContent = '↓ ' + fin.kpis.outstandingDues.growth;
        document.getElementById('kpiEnrollments').textContent = Number(fin.kpis.totalEnrollments.value).toLocaleString();
        document.getElementById('kpiEnrollGrowth').textContent = '↑ ' + fin.kpis.totalEnrollments.growth;
        document.getElementById('kpiPaidStudents').textContent = Number(fin.kpis.fullyPaidStudents.value).toLocaleString();
        document.getElementById('kpiPaidPct').textContent = fin.kpis.fullyPaidStudents.percentage;
        document.getElementById('kpiPendingStudents').textContent = Number(fin.kpis.pendingPayments.value).toLocaleString();
        document.getElementById('kpiPendingPct').textContent = fin.kpis.pendingPayments.percentage;
      }

      // Trend metadata & charts
      if (fin.revenueTrend && fin.feeCollectionStatus) {
        document.getElementById('trendGrowthBadge').textContent = '↑ ' + fin.revenueTrend.growth;
        document.getElementById('trendPeriodLbl').textContent = fin.revenueTrend.periodLabel;
        document.getElementById('donutCenterTotal').textContent = fin.feeCollectionStatus.totalShort;
        document.getElementById('legendCollected').innerHTML = `${fin.feeCollectionStatus.collectedAmount} <span>(${fin.feeCollectionStatus.collectedPercentage}%)</span>`;
        document.getElementById('legendOutstanding').innerHTML = `${fin.feeCollectionStatus.outstandingAmount} <span>(${fin.feeCollectionStatus.outstandingPercentage}%)</span>`;
        document.getElementById('collectionRateVal').textContent = fin.feeCollectionStatus.collectionRate + '%';
        initCharts(fin.revenueTrend, fin.feeCollectionStatus);
      }

      // Financial Summary
      if (fin.financialSummary) {
        document.getElementById('sumRevenue').textContent = fin.financialSummary.totalRevenue;
        document.getElementById('sumCollections').textContent = fin.financialSummary.totalCollections;
        document.getElementById('sumDues').textContent = fin.financialSummary.totalDues;
        document.getElementById('sumExpenses').textContent = fin.financialSummary.totalExpenses;
        document.getElementById('sumProfit').textContent = fin.financialSummary.netProfit;
      }

      // Transactions
      if (fin.recentTransactions) {
        cachedTransactions = fin.recentTransactions;
        renderTransactionsTable(cachedTransactions.slice(0, 5), 'recentTxBody');
        renderTransactionsTable(cachedTransactions, 'modalTxBody');
      }
    }

    function renderTransactionsTable(rows, targetId) {
      const tbody = document.getElementById(targetId);
      if (!tbody) return;
      tbody.innerHTML = rows.map((tx, idx) => `
        <tr>
          <td>${tx.order || idx + 1}</td>
          <td><strong>${tx.studentName}</strong></td>
          <td><span class="course-pill" style="background:${tx.courseBg || '#DBEAFE'};color:${tx.courseColor || '#1D4ED8'};">${tx.course}</span></td>
          <td><strong>${tx.formattedAmount}</strong></td>
          <td><span class="pill-payment">${tx.type || 'Payment'}</span></td>
          <td>${tx.paymentMode || 'UPI'}</td>
          <td><span class="pill-success">${tx.status || 'Success'}</span></td>
          <td>${tx.date}</td>
        </tr>
      `).join('');
    }

    function filterTransactions(query) {
      const q = (query || '').trim().toLowerCase();
      if (!q) {
        renderTransactionsTable(cachedTransactions.slice(0, 5), 'recentTxBody');
        return;
      }
      const filtered = cachedTransactions.filter(tx =>
        tx.studentName.toLowerCase().includes(q) ||
        tx.course.toLowerCase().includes(q) ||
        tx.paymentMode.toLowerCase().includes(q)
      );
      renderTransactionsTable(filtered.slice(0, 5), 'recentTxBody');
    }

    function loadFinanceOverview(period = 'Last 6 Months') {
      fetch(`/api/admin/finance/overview?period=${encodeURIComponent(period)}`)
        .then(r => r.json())
        .then(res => {
          if (res.success && res.finance) {
            renderFinanceData(res.finance);
          }
        })
        .catch(() => {
          initCharts(
            { labels: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'], values: [7.5, 13.0, 14.5, 17.0, 20.5, 26.0], peakValue: '₹26.0L' },
            { collectedPercentage: 79, outstandingPercentage: 21 }
          );
        });
    }

    function changeFinancePeriod(period) {
      showToast(`Loading data for ${period}...`);
      loadFinanceOverview(period);
    }

    function submitPayment() {
      const studentName = document.getElementById('payStudentName').value.trim() || 'Aarav Patel';
      const course = document.getElementById('payCourse').value;
      const amount = Number(document.getElementById('payAmount').value) || 25000;
      const paymentMode = document.getElementById('payMode').value;

      fetch('/api/admin/finance/payment', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ studentName, course, amount, paymentMode })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalAddPayment');
        if (res.success && res.finance) {
          renderFinanceData(res.finance);
          showToast(`Recorded ₹${amount.toLocaleString('en-IN')} payment from ${studentName}`);
        }
      })
      .catch(() => {
        closeModal('modalAddPayment');
        showToast('Payment saved locally');
      });
    }

    function submitExpense() {
      const amount = Number(document.getElementById('expAmount').value) || 50000;
      fetch('/api/admin/finance/expense', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ amount })
      })
      .then(r => r.json())
      .then(res => {
        closeModal('modalAddExpense');
        if (res.success && res.finance) {
          renderFinanceData(res.finance);
          showToast(`Recorded expense of ₹${amount.toLocaleString('en-IN')}`);
        }
      });
    }

    function exportFinanceCSV() {
      const rows = [
        ['Metric', 'Value'],
        ['Total Revenue', document.getElementById('sumRevenue').textContent],
        ['Total Collections', document.getElementById('sumCollections').textContent],
        ['Total Dues', document.getElementById('sumDues').textContent],
        ['Total Expenses', document.getElementById('sumExpenses').textContent],
        ['Net Profit', document.getElementById('sumProfit').textContent]
      ];
      const csv = 'data:text/csv;charset=utf-8,' + rows.map(r => r.join(',')).join('\\n');
      const a = document.createElement('a');
      a.href = encodeURI(csv);
      a.download = 'finance_overview_report.csv';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('Finance summary CSV exported!');
    }

    function setActiveTab(el) {
      document.querySelectorAll('.subnav-tab').forEach(t => t.classList.remove('active'));
      el.classList.add('active');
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
      loadFinanceOverview('Last 6 Months');
    });
  </script>
</body>
</html>
"""

for fname in [
    'admin-finance.html',
    'admin-finance-overview.html',
    'finance-overview.html',
    'admin-finance-dashboard.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-finance.html and aliases successfully!")
