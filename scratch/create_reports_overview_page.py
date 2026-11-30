import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Reports & Analytics | Overview | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <!-- Chart.js for smooth interactive charts -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <style>
    :root {
      --bg-sidebar: #0B132B;
      --sidebar-hover: #1C2541;
      --sidebar-active: #2563EB;
      --bg-body: #F8FAFC;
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
      --cyan: #06B6D4;
      --cyan-light: #ECFEFF;
      --orange: #F97316;
      --orange-light: #FFF7ED;
      --pink: #EC4899;
      --pink-light: #FDF2F8;
      --yellow: #EAB308;
      --yellow-light: #FEF9C3;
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
      height: 70px;
      padding: 0 32px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 40;
    }

    .search-bar-wrap {
      position: relative;
      width: 440px;
      max-width: 100%;
    }

    .search-bar-wrap i {
      position: absolute;
      left: 16px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 14px;
    }

    .search-input {
      width: 100%;
      height: 40px;
      padding: 0 16px 0 42px;
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 999px;
      font-size: 13px;
      color: var(--text-main);
      outline: none;
      transition: all 0.2s ease;
    }

    .search-input:focus {
      background: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 18px;
    }

    .icon-btn {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      position: relative;
      transition: all 0.2s ease;
    }

    .icon-btn:hover {
      background: #F8FAFC;
      color: var(--text-main);
    }

    .notif-badge {
      position: absolute;
      top: 9px;
      right: 9px;
      width: 8px;
      height: 8px;
      background: #EF4444;
      border-radius: 50%;
      border: 2px solid #FFFFFF;
    }

    .user-profile {
      display: flex;
      align-items: center;
      gap: 12px;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 8px;
      transition: background 0.2s ease;
    }

    .user-profile:hover {
      background: #F1F5F9;
    }

    .avatar {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: #8B5CF6;
      color: #FFFFFF;
      font-weight: 700;
      font-size: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .user-info {
      text-align: left;
      line-height: 1.2;
    }

    .user-info .name {
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
    }

    .user-info .role {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 500;
    }

    /* ---------------- PAGE CONTENT ---------------- */
    .content-container {
      padding: 24px 32px 60px;
      max-width: 1540px;
      margin: 0 auto;
      width: 100%;
    }

    /* Breadcrumbs */
    .breadcrumb-nav {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      font-weight: 500;
      color: var(--text-muted);
      margin-bottom: 12px;
    }

    .breadcrumb-nav a {
      color: var(--text-muted);
      text-decoration: none;
      transition: color 0.2s;
    }

    .breadcrumb-nav a:hover {
      color: var(--primary);
    }

    .breadcrumb-nav .active {
      color: var(--primary);
      font-weight: 600;
    }

    /* Page Header */
    .page-title-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 20px;
      flex-wrap: wrap;
      gap: 16px;
    }

    .title-left {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .page-title-icon {
      width: 42px;
      height: 42px;
      border-radius: 10px;
      background: #EFF6FF;
      color: #2563EB;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 20px;
    }

    .page-title-text h1 {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.2;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .page-title-text p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 3px;
      font-weight: 500;
    }

    .header-controls {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .date-filter-select {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 9px 14px;
      font-size: 13px;
      font-weight: 600;
      color: #334155;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 8px;
      outline: none;
      box-shadow: 0 1px 2px rgba(0,0,0,0.03);
      transition: all 0.2s ease;
    }

    .date-filter-select:hover {
      border-color: #CBD5E1;
      background: #F8FAFC;
    }

    .btn-export {
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      border-radius: 8px;
      padding: 9px 18px;
      font-size: 13px;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
      transition: all 0.2s ease;
    }

    .btn-export:hover {
      background: var(--primary-hover);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
      transform: translateY(-1px);
    }

    /* ---------------- HORIZONTAL CATEGORY TABS ---------------- */
    .category-tabs-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 24px;
      overflow-x: auto;
      padding-bottom: 4px;
    }

    .category-tab-btn {
      padding: 8px 18px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      text-decoration: none;
      display: flex;
      align-items: center;
      gap: 8px;
      white-space: nowrap;
      transition: all 0.2s ease;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: #475569;
    }

    .category-tab-btn:hover {
      background: #F8FAFC;
      border-color: #CBD5E1;
      color: var(--text-main);
    }

    .category-tab-btn.active {
      background: var(--primary) !important;
      color: #FFFFFF !important;
      border-color: var(--primary) !important;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 7 KPI STATS CARDS ---------------- */
    .kpi-stats-grid {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 12px;
      margin-bottom: 24px;
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 14px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: all 0.2s ease;
    }

    .kpi-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
      border-color: #CBD5E1;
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

    .kpi-info {
      flex: 1;
      min-width: 0;
      line-height: 1.15;
    }

    .kpi-value {
      font-size: 19px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.3px;
    }

    .kpi-label {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .kpi-trend {
      display: inline-flex;
      align-items: center;
      gap: 2px;
      font-size: 10px;
      font-weight: 700;
      color: #10B981;
      margin-top: 3px;
    }

    /* ---------------- THREE COLUMN CARDS GRID ---------------- */
    .three-col-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
      margin-bottom: 24px;
    }

    .dashboard-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px 22px;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.02);
      display: flex;
      flex-direction: column;
      position: relative;
    }

    .card-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }

    .card-title-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .card-title-icon {
      font-size: 15px;
      color: var(--primary);
    }

    .card-title-wrap h3 {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .growth-pill {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      background: #ECFDF5;
      color: #10B981;
      padding: 3px 8px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }

    .sub-period-text {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 500;
      margin-left: 6px;
    }

    /* Enrollments Trend Chart */
    .trend-chart-box {
      position: relative;
      width: 100%;
      height: 205px;
      margin-top: 6px;
    }

    .peak-tag {
      position: absolute;
      top: 6px;
      right: 18px;
      background: #2563EB;
      color: #FFFFFF;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 6px;
      box-shadow: 0 2px 6px rgba(37,99,235,0.3);
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .peak-tag::after {
      content: '';
      position: absolute;
      bottom: -4px;
      right: 18px;
      width: 0;
      height: 0;
      border-left: 4px solid transparent;
      border-right: 4px solid transparent;
      border-top: 4px solid #2563EB;
    }

    /* Course-wise Enrollments */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 16px;
      padding-top: 8px;
    }

    .donut-chart-box {
      width: 165px;
      height: 165px;
      position: relative;
      flex-shrink: 0;
    }

    .donut-center-info {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
      pointer-events: none;
    }

    .donut-center-info .big-num {
      font-size: 18px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.1;
    }

    .donut-center-info .sub-txt {
      font-size: 9px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
      white-space: nowrap;
    }

    .donut-legend-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
      flex: 1;
      min-width: 0;
    }

    .legend-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11px;
    }

    .legend-left {
      display: flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      color: #334155;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .legend-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      flex-shrink: 0;
    }

    .legend-right {
      font-weight: 700;
      color: var(--text-main);
      white-space: nowrap;
      margin-left: 8px;
    }

    /* Overall Performance */
    .perf-metrics-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      padding-top: 4px;
    }

    .perf-item-row {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .perf-labels {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
    }

    .perf-percent {
      font-weight: 700;
      color: var(--text-main);
    }

    .perf-bar-track {
      width: 100%;
      height: 8px;
      background: #F1F5F9;
      border-radius: 999px;
      overflow: hidden;
    }

    .perf-bar-fill {
      height: 100%;
      border-radius: 999px;
      transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Placement Analytics */
    .placement-content {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 10px 0;
    }

    .radial-gauge-box {
      width: 120px;
      height: 120px;
      position: relative;
      flex-shrink: 0;
    }

    .gauge-center-text {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
      pointer-events: none;
    }

    .gauge-center-text .rate-num {
      font-size: 20px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.1;
    }

    .gauge-center-text .rate-lbl {
      font-size: 10px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .placement-stats-col {
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex: 1;
    }

    .placement-stat-item {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .stat-circle-icon {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
      flex-shrink: 0;
    }

    .stat-text-meta .stat-val {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.2;
    }

    .stat-text-meta .stat-lbl {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 600;
    }

    /* Internship Analytics */
    .internship-kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      padding: 24px 0 16px;
      text-align: center;
    }

    .intern-kpi-col {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 4px;
    }

    .intern-kpi-val {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .intern-kpi-lbl {
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 600;
    }

    /* Certificates & LOR Analytics */
    .certs-lor-two-boxes {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
      padding: 10px 0;
    }

    .cert-stat-card {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 14px;
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .cert-icon-top {
      font-size: 20px;
    }

    .cert-val-row {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
    }

    .cert-val-num {
      font-size: 20px;
      font-weight: 800;
      color: var(--text-main);
    }

    .cert-val-lbl {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
    }

    /* Top Performing Courses Table */
    .courses-table-wrap {
      overflow-x: auto;
      margin-top: 6px;
    }

    .mini-courses-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }

    .mini-courses-table th {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      padding: 8px 10px;
      border-bottom: 1px solid var(--border);
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }

    .mini-courses-table td {
      font-size: 12px;
      padding: 10px 10px;
      border-bottom: 1px solid var(--border-light);
      color: #334155;
      font-weight: 600;
    }

    .mini-courses-table tr:last-child td {
      border-bottom: none;
    }

    .course-badge {
      display: inline-block;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .badge-blue { background: #EFF6FF; color: #2563EB; }
    .badge-purple { background: #F5F3FF; color: #7C3AED; }
    .badge-green { background: #ECFDF5; color: #059669; }
    .badge-yellow { background: #FEF9C3; color: #D97706; }
    .badge-pink { background: #FEE2E2; color: #DC2626; }

    /* Key Insights */
    .insights-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 6px;
    }

    .insight-card-item {
      padding: 10px 12px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12px;
      font-weight: 600;
      border: 1px solid transparent;
    }

    .insight-card-item i {
      font-size: 14px;
      flex-shrink: 0;
    }

    .insight-green { background: #ECFDF5; border-color: #A7F3D0; color: #065F46; }
    .insight-green i { color: #10B981; }

    .insight-blue { background: #EFF6FF; border-color: #BFDBFE; color: #1E40AF; }
    .insight-blue i { color: #2563EB; }

    .insight-yellow { background: #FFFBEB; border-color: #FDE68A; color: #92400E; }
    .insight-yellow i { color: #D97706; }

    /* Quick Reports */
    .quick-reports-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-top: 6px;
    }

    .quick-report-link {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid var(--border-light);
      background: #FFFFFF;
      text-decoration: none;
      color: #334155;
      font-size: 12px;
      font-weight: 600;
      transition: all 0.2s ease;
    }

    .quick-report-link:hover {
      background: #F8FAFC;
      border-color: var(--primary-light);
      color: var(--primary);
      transform: translateX(3px);
    }

    .quick-link-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .quick-link-left i {
      color: var(--primary);
      font-size: 14px;
    }

    .quick-report-link i.fa-chevron-right {
      color: var(--text-sub);
      font-size: 11px;
      transition: transform 0.2s;
    }

    .quick-report-link:hover i.fa-chevron-right {
      color: var(--primary);
      transform: translateX(2px);
    }

    /* ---------------- MODAL / TOAST ---------------- */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.5);
      backdrop-filter: blur(4px);
      z-index: 1000;
      display: none;
      align-items: center;
      justify-content: center;
      opacity: 0;
      transition: opacity 0.25s ease;
    }

    .modal-backdrop.open {
      display: flex;
      opacity: 1;
    }

    .modal-card {
      background: #FFFFFF;
      border-radius: 16px;
      width: 500px;
      max-width: 90vw;
      box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
      overflow: hidden;
      transform: scale(0.95);
      transition: transform 0.25s ease;
    }

    .modal-backdrop.open .modal-card {
      transform: scale(1);
    }

    .modal-header {
      padding: 20px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-header h3 {
      font-size: 17px;
      font-weight: 700;
      color: var(--text-main);
    }

    .modal-close-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 16px;
    }

    .modal-body {
      padding: 24px;
    }

    .modal-footer {
      padding: 16px 24px;
      background: #F8FAFC;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 12px;
    }

    .btn-secondary {
      background: #FFFFFF;
      border: 1px solid var(--border);
      color: #334155;
      padding: 9px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-primary {
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      padding: 9px 18px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }

    /* Toast */
    .toast-box {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #0F172A;
      color: #FFFFFF;
      padding: 12px 20px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 600;
      box-shadow: 0 10px 15px -3px rgba(0,0,0,0.2);
      display: flex;
      align-items: center;
      gap: 10px;
      z-index: 2000;
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .toast-box.show {
      transform: translateY(0);
      opacity: 1;
    }

    @media (max-width: 1200px) {
      .kpi-stats-grid {
        grid-template-columns: repeat(4, 1fr);
      }
      .three-col-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 768px) {
      .kpi-stats-grid {
        grid-template-columns: repeat(2, 1fr);
      }
      .top-header {
        padding: 0 16px;
      }
      .content-container {
        padding: 16px;
      }
      .search-bar-wrap {
        width: 220px;
      }
    }
  </style>
</head>
<body>

  <!-- SIDEBAR PLACEHOLDER -->
  <aside class="sidebar" id="adminSidebar"></aside>

  <!-- MAIN CONTENT WRAPPER -->
  <main class="main-content">
    
    <!-- TOP HEADER -->
    <header class="top-header">
      <div class="search-bar-wrap">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input type="text" class="search-input" id="adminGlobalSearch" placeholder="Search students, reports, courses, analytics..." />
      </div>

      <div class="header-actions">
        <button class="icon-btn" onclick="showToast('Notification: 3 new batch reports generated')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-badge"></span>
        </button>

        <div class="user-profile" onclick="showToast('Admin Profile Settings')">
          <div class="avatar">AD</div>
          <div class="user-info">
            <div class="name">Admin</div>
            <div class="role">Super Admin</div>
          </div>
          <i class="fa-solid fa-chevron-down" style="font-size: 11px; color: var(--text-sub); margin-left: 4px;"></i>
        </div>
      </div>
    </header>

    <!-- MAIN BODY CONTAINER -->
    <div class="content-container">
      
      <!-- BREADCRUMBS -->
      <div class="breadcrumb-nav">
        <a href="admin-dashboard.html"><i class="fa-solid fa-house" style="font-size: 11px; margin-right: 4px;"></i>Dashboard</a>
        <span>&rsaquo;</span>
        <a href="admin-reports.html">Reports & Analytics</a>
        <span>&rsaquo;</span>
        <span class="active">Overview</span>
      </div>

      <!-- TITLE ROW -->
      <div class="page-title-row">
        <div class="title-left">
          <div class="page-title-icon">
            <i class="fa-solid fa-chart-simple"></i>
          </div>
          <div class="page-title-text">
            <h1>Reports & Analytics</h1>
            <p>Comprehensive insights on students, courses, internships, placements and outcomes.</p>
          </div>
        </div>

        <div class="header-controls">
          <div style="position: relative;">
            <select class="date-filter-select" id="dateFilterSelect" onchange="handleDateRangeChange(this.value)">
              <option value="6months" selected>📅 Last 6 Months</option>
              <option value="30days">📅 Last 30 Days</option>
              <option value="3months">📅 Last 3 Months</option>
              <option value="year">📅 Current Year</option>
              <option value="all">📅 All Time</option>
            </select>
          </div>

          <button class="btn-export" onclick="openExportModal()">
            <i class="fa-solid fa-download"></i>
            <span>Export Report</span>
          </button>
        </div>
      </div>

      <!-- HORIZONTAL CATEGORY TABS -->
      <div class="category-tabs-bar">
        <a href="admin-reports.html" class="category-tab-btn active">
          <i class="fa-solid fa-house"></i>
          <span>Overview</span>
        </a>
        <a href="admin-student-reports.html" class="category-tab-btn">
          <i class="fa-solid fa-users"></i>
          <span>Students</span>
        </a>
        <a href="admin-course-reports.html" class="category-tab-btn">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>Courses</span>
        </a>
        <a href="admin-internships.html" class="category-tab-btn">
          <i class="fa-solid fa-briefcase"></i>
          <span>Internships</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Placement Analytics view opening soon')" class="category-tab-btn">
          <i class="fa-solid fa-users-viewfinder"></i>
          <span>Placements</span>
        </a>
        <a href="admin-certificates-overview.html" class="category-tab-btn">
          <i class="fa-solid fa-award"></i>
          <span>Certificates & LOR</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Custom Reports builder opening soon')" class="category-tab-btn">
          <i class="fa-solid fa-sliders"></i>
          <span>Custom Reports</span>
        </a>
      </div>

      <!-- ROW 1: 7 KPI STATS CARDS -->
      <div class="kpi-stats-grid">
        <!-- 1. Total Students -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FDF2F8; color: #EC4899;">
            <i class="fa-solid fa-users"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiTotalStudents">3,248</div>
            <div class="kpi-label">Total Students</div>
            <div class="kpi-trend" id="kpiTotalStudentsTrend"><i class="fa-solid fa-arrow-up"></i> +18%</div>
          </div>
        </div>

        <!-- 2. Total Courses -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #EFF6FF; color: #2563EB;">
            <i class="fa-solid fa-book-open"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiTotalCourses">12</div>
            <div class="kpi-label">Total Courses</div>
          </div>
        </div>

        <!-- 3. Active Learners -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #ECFDF5; color: #10B981;">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiActiveLearners">1,286</div>
            <div class="kpi-label">Active Learners</div>
            <div class="kpi-trend" id="kpiActiveLearnersTrend"><i class="fa-solid fa-arrow-up"></i> +22%</div>
          </div>
        </div>

        <!-- 4. Interns -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #F5F3FF; color: #8B5CF6;">
            <i class="fa-solid fa-user-graduate"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiInterns">842</div>
            <div class="kpi-label">Interns</div>
            <div class="kpi-trend" id="kpiInternsTrend"><i class="fa-solid fa-arrow-up"></i> +26%</div>
          </div>
        </div>

        <!-- 5. Placed Students -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FFF7ED; color: #F97316;">
            <i class="fa-solid fa-briefcase"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiPlacedStudents">589</div>
            <div class="kpi-label">Placed Students</div>
            <div class="kpi-trend" id="kpiPlacedStudentsTrend"><i class="fa-solid fa-arrow-up"></i> +19%</div>
          </div>
        </div>

        <!-- 6. Certificates Issued -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #EFF6FF; color: #3B82F6;">
            <i class="fa-solid fa-award"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiCertificatesIssued">4,721</div>
            <div class="kpi-label">Certificates Issued</div>
          </div>
        </div>

        <!-- 7. LORs Issued -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FEF9C3; color: #EAB308;">
            <i class="fa-regular fa-star"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiLorsIssued">228</div>
            <div class="kpi-label">LORs Issued</div>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 MAJOR ANALYTICS CARDS -->
      <div class="three-col-grid">
        <!-- 1. Enrollments Trend -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-arrow-trend-up card-title-icon"></i>
              <h3>Enrollments Trend</h3>
            </div>
            <div>
              <span class="growth-pill" id="trendGrowthBadge">+22%</span>
              <span class="sub-period-text" id="trendPeriodText">vs. previous period</span>
            </div>
          </div>

          <div class="trend-chart-box">
            <div class="peak-tag" id="peakBadge">520</div>
            <canvas id="enrollmentsTrendChart"></canvas>
          </div>
        </div>

        <!-- 2. Course-wise Enrollments -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-graduation-cap card-title-icon"></i>
              <h3>Course-wise Enrollments</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-chart-box">
              <canvas id="courseEnrollmentsDonutChart"></canvas>
              <div class="donut-center-info">
                <div class="big-num" id="donutTotalEnrollments">3,248</div>
                <div class="sub-txt">Total Enrollments</div>
              </div>
            </div>

            <div class="donut-legend-list" id="donutLegendList">
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #2563EB;"></span>Data Analytics</div>
                <div class="legend-right">24% (780)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #06B6D4;"></span>Data Science</div>
                <div class="legend-right">18% (584)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #10B981;"></span>Full Stack Developer</div>
                <div class="legend-right">20% (650)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #EC4899;"></span>Digital Marketing</div>
                <div class="legend-right">17% (552)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #8B5CF6;"></span>Python Full Stack</div>
                <div class="legend-right">11% (357)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #94A3B8;"></span>Others</div>
                <div class="legend-right">10% (325)</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 3. Overall Performance -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-chart-simple card-title-icon"></i>
              <h3>Overall Performance</h3>
            </div>
          </div>

          <div class="perf-metrics-list" id="overallPerfList">
            <div class="perf-item-row">
              <div class="perf-labels">
                <span>Course Completion</span>
                <span class="perf-percent">76%</span>
              </div>
              <div class="perf-bar-track">
                <div class="perf-bar-fill" style="width: 76%; background: #10B981;"></div>
              </div>
            </div>

            <div class="perf-item-row">
              <div class="perf-labels">
                <span>Assessment Average</span>
                <span class="perf-percent">82%</span>
              </div>
              <div class="perf-bar-track">
                <div class="perf-bar-fill" style="width: 82%; background: #2563EB;"></div>
              </div>
            </div>

            <div class="perf-item-row">
              <div class="perf-labels">
                <span>Project Completion</span>
                <span class="perf-percent">71%</span>
              </div>
              <div class="perf-bar-track">
                <div class="perf-bar-fill" style="width: 71%; background: #8B5CF6;"></div>
              </div>
            </div>

            <div class="perf-item-row">
              <div class="perf-labels">
                <span>Internship Conversion</span>
                <span class="perf-percent">68%</span>
              </div>
              <div class="perf-bar-track">
                <div class="perf-bar-fill" style="width: 68%; background: #F97316;"></div>
              </div>
            </div>

            <div class="perf-item-row">
              <div class="perf-labels">
                <span>Placement Rate</span>
                <span class="perf-percent">70%</span>
              </div>
              <div class="perf-bar-track">
                <div class="perf-bar-fill" style="width: 70%; background: #06B6D4;"></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ROW 3: PLACEMENT, INTERNSHIP, CERTIFICATES & LOR ANALYTICS -->
      <div class="three-col-grid">
        <!-- 1. Placement Analytics -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-briefcase card-title-icon"></i>
              <h3>Placement Analytics</h3>
            </div>
          </div>

          <div class="placement-content">
            <div class="radial-gauge-box">
              <canvas id="placementGaugeChart"></canvas>
              <div class="gauge-center-text">
                <div class="rate-num" id="gaugePlacementRate">70%</div>
                <div class="rate-lbl">Placement Rate</div>
              </div>
            </div>

            <div class="placement-stats-col">
              <div class="placement-stat-item">
                <div class="stat-circle-icon" style="background: #EFF6FF; color: #2563EB;">
                  <i class="fa-solid fa-users"></i>
                </div>
                <div class="stat-text-meta">
                  <div class="stat-val" id="placedCount">589</div>
                  <div class="stat-lbl">Placed Students</div>
                </div>
              </div>

              <div class="placement-stat-item">
                <div class="stat-circle-icon" style="background: #F5F3FF; color: #8B5CF6;">
                  <i class="fa-solid fa-building"></i>
                </div>
                <div class="stat-text-meta">
                  <div class="stat-val" id="hiringPartnersCount">250+</div>
                  <div class="stat-lbl">Hiring Partners</div>
                </div>
              </div>

              <div>
                <span class="growth-pill" id="placementGrowthBadge"><i class="fa-solid fa-arrow-up"></i> +19%</span>
                <span class="sub-period-text">vs. last period</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 2. Internship Analytics -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-graduation-cap card-title-icon" style="color: #8B5CF6;"></i>
              <h3>Internship Analytics</h3>
            </div>
          </div>

          <div class="internship-kpi-grid">
            <div class="intern-kpi-col">
              <div class="intern-kpi-val" id="internTotalCount">842</div>
              <div class="intern-kpi-lbl">Total Interns</div>
            </div>
            <div class="intern-kpi-col">
              <div class="intern-kpi-val"><span style="width: 7px; height: 7px; border-radius: 50%; background: #10B981; display: inline-block;"></span><span id="internOngoingCount">618</span></div>
              <div class="intern-kpi-lbl">Ongoing</div>
            </div>
            <div class="intern-kpi-col">
              <div class="intern-kpi-val"><span style="width: 7px; height: 7px; border-radius: 50%; background: #2563EB; display: inline-block;"></span><span id="internCompletedCount">224</span></div>
              <div class="intern-kpi-lbl">Completed</div>
            </div>
            <div class="intern-kpi-col">
              <div class="intern-kpi-val" style="color: #7C3AED;" id="internConversionRate">↗ 82%</div>
              <div class="intern-kpi-lbl">Conversion to Placement</div>
            </div>
          </div>
        </div>

        <!-- 3. Certificates & LOR Analytics -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-award card-title-icon" style="color: #8B5CF6;"></i>
              <h3>Certificates & LOR Analytics</h3>
            </div>
          </div>

          <div class="certs-lor-two-boxes">
            <!-- Box 1: Certificates -->
            <div class="cert-stat-card">
              <div class="cert-icon-top" style="color: #7C3AED;">
                <i class="fa-regular fa-file-lines"></i>
              </div>
              <div class="cert-val-row">
                <div class="cert-val-num" id="certsIssuedCount">4,721</div>
                <span class="growth-pill" id="certsGrowthBadge"><i class="fa-solid fa-arrow-up"></i> +21%</span>
              </div>
              <div class="cert-val-lbl">Certificates Issued</div>
            </div>

            <!-- Box 2: LOR -->
            <div class="cert-stat-card">
              <div class="cert-icon-top" style="color: #EC4899;">
                <i class="fa-regular fa-star"></i>
              </div>
              <div class="cert-val-row">
                <div class="cert-val-num" id="lorsIssuedCount">228</div>
                <span class="growth-pill" id="lorsGrowthBadge"><i class="fa-solid fa-arrow-up"></i> +15%</span>
              </div>
              <div class="cert-val-lbl">LORs Issued</div>
            </div>
          </div>
        </div>
      </div>

      <!-- ROW 4: TOP COURSES, KEY INSIGHTS, QUICK REPORTS -->
      <div class="three-col-grid">
        <!-- 1. Top Performing Courses -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-trophy card-title-icon" style="color: #8B5CF6;"></i>
              <h3>Top Performing Courses</h3>
            </div>
          </div>

          <div class="courses-table-wrap">
            <table class="mini-courses-table">
              <thead>
                <tr>
                  <th style="width: 30px;">#</th>
                  <th>Course</th>
                  <th>Enrollments</th>
                  <th>Completion</th>
                  <th>Placement</th>
                </tr>
              </thead>
              <tbody id="topCoursesTableBody">
                <tr>
                  <td>1</td>
                  <td><span class="course-badge badge-blue">Data Analytics</span></td>
                  <td>780</td>
                  <td>79%</td>
                  <td>72%</td>
                </tr>
                <tr>
                  <td>2</td>
                  <td><span class="course-badge badge-purple">Full Stack Developer</span></td>
                  <td>650</td>
                  <td>76%</td>
                  <td>70%</td>
                </tr>
                <tr>
                  <td>3</td>
                  <td><span class="course-badge badge-green">Data Science</span></td>
                  <td>584</td>
                  <td>75%</td>
                  <td>69%</td>
                </tr>
                <tr>
                  <td>4</td>
                  <td><span class="course-badge badge-yellow">Digital Marketing</span></td>
                  <td>552</td>
                  <td>77%</td>
                  <td>71%</td>
                </tr>
                <tr>
                  <td>5</td>
                  <td><span class="course-badge badge-pink">Python Full Stack</span></td>
                  <td>357</td>
                  <td>73%</td>
                  <td>66%</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 2. Key Insights -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-lightbulb card-title-icon" style="color: #EAB308;"></i>
              <h3>Key Insights</h3>
            </div>
          </div>

          <div class="insights-list" id="keyInsightsList">
            <div class="insight-card-item insight-green">
              <i class="fa-solid fa-arrow-trend-up"></i>
              <span>Enrollments increased by 22% in the last 6 months.</span>
            </div>
            <div class="insight-card-item insight-green">
              <i class="fa-solid fa-bullseye"></i>
              <span>Placement rate is 70%, up by 19%.</span>
            </div>
            <div class="insight-card-item insight-blue">
              <i class="fa-solid fa-graduation-cap"></i>
              <span>842 students are currently in internship.</span>
            </div>
            <div class="insight-card-item insight-blue">
              <i class="fa-regular fa-file-lines"></i>
              <span>4,721 certificates and 228 LORs issued.</span>
            </div>
            <div class="insight-card-item insight-yellow">
              <i class="fa-solid fa-triangle-exclamation"></i>
              <span>Course completion can be improved for Python Full Stack (73%).</span>
            </div>
          </div>
        </div>

        <!-- 3. Quick Reports -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-regular fa-file-lines card-title-icon"></i>
              <h3>Quick Reports</h3>
            </div>
          </div>

          <div class="quick-reports-list">
            <a href="admin-student-reports.html" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-briefcase"></i>
                <span>Student Performance Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>

            <a href="admin-course-reports.html" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-book-open"></i>
                <span>Course-wise Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>

            <a href="admin-internships.html" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-briefcase"></i>
                <span>Internship Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>

            <a href="javascript:void(0)" onclick="showToast('Placement Report PDF exported')" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-graduation-cap"></i>
                <span>Placement Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>

            <a href="admin-certificates-overview.html" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-award"></i>
                <span>Certificate & LOR Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>

            <a href="javascript:void(0)" onclick="openExportModal()" class="quick-report-link">
              <div class="quick-link-left">
                <i class="fa-solid fa-sliders"></i>
                <span>Custom Report</span>
              </div>
              <i class="fa-solid fa-chevron-right"></i>
            </a>
          </div>
        </div>
      </div>

    </div>
  </main>

  <!-- EXPORT MODAL -->
  <div class="modal-backdrop" id="exportModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3><i class="fa-solid fa-file-export" style="color: var(--primary); margin-right: 8px;"></i>Export System Report</h3>
        <button class="modal-close-btn" onclick="closeExportModal()"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div style="margin-bottom: 16px;">
          <label style="font-size: 13px; font-weight: 700; color: #334155; display: block; margin-bottom: 6px;">Report Format</label>
          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px;">
            <label style="border: 2px solid #2563EB; background: #EFF6FF; padding: 12px; border-radius: 8px; text-align: center; cursor: pointer;">
              <input type="radio" name="exportFormat" value="pdf" checked style="display: none;">
              <i class="fa-solid fa-file-pdf" style="font-size: 20px; color: #EF4444; display: block; margin-bottom: 4px;"></i>
              <span style="font-size: 12px; font-weight: 700; color: #2563EB;">PDF Document</span>
            </label>
            <label style="border: 1px solid #E2E8F0; padding: 12px; border-radius: 8px; text-align: center; cursor: pointer;">
              <input type="radio" name="exportFormat" value="xlsx" style="display: none;">
              <i class="fa-solid fa-file-excel" style="font-size: 20px; color: #10B981; display: block; margin-bottom: 4px;"></i>
              <span style="font-size: 12px; font-weight: 600; color: #334155;">Excel Spreadsheet</span>
            </label>
            <label style="border: 1px solid #E2E8F0; padding: 12px; border-radius: 8px; text-align: center; cursor: pointer;">
              <input type="radio" name="exportFormat" value="csv" style="display: none;">
              <i class="fa-solid fa-file-csv" style="font-size: 20px; color: #2563EB; display: block; margin-bottom: 4px;"></i>
              <span style="font-size: 12px; font-weight: 600; color: #334155;">CSV Dataset</span>
            </label>
          </div>
        </div>

        <div style="margin-bottom: 16px;">
          <label style="font-size: 13px; font-weight: 700; color: #334155; display: block; margin-bottom: 6px;">Select Modules to Include</label>
          <div style="display: flex; flex-direction: column; gap: 8px; font-size: 13px; color: #475569;">
            <label style="display: flex; align-items: center; gap: 8px; cursor: pointer;">
              <input type="checkbox" checked style="accent-color: #2563EB;"> Enrollments & Student Metrics
            </label>
            <label style="display: flex; align-items: center; gap: 8px; cursor: pointer;">
              <input type="checkbox" checked style="accent-color: #2563EB;"> Course-wise Performance & Completion
            </label>
            <label style="display: flex; align-items: center; gap: 8px; cursor: pointer;">
              <input type="checkbox" checked style="accent-color: #2563EB;"> Internship & Placement Analytics
            </label>
            <label style="display: flex; align-items: center; gap: 8px; cursor: pointer;">
              <input type="checkbox" checked style="accent-color: #2563EB;"> Certificates & LOR Auditing
            </label>
          </div>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeExportModal()">Cancel</button>
        <button class="btn-primary" onclick="triggerReportDownload()"><i class="fa-solid fa-download" style="margin-right: 6px;"></i>Generate & Download</button>
      </div>
    </div>
  </div>

  <!-- TOAST NOTIFICATION -->
  <div class="toast-box" id="adminToast">
    <i class="fa-solid fa-circle-check" style="color: #10B981;"></i>
    <span id="toastMsg">Action completed successfully</span>
  </div>

  <!-- SCRIPTS -->
  <script>
    // Global Charts references
    let trendChartInstance = null;
    let donutChartInstance = null;
    let gaugeChartInstance = null;

    // Toast helper
    function showToast(msg) {
      const toast = document.getElementById('adminToast');
      const text = document.getElementById('toastMsg');
      if (toast && text) {
        text.textContent = msg;
        toast.classList.add('show');
        setTimeout(() => {
          toast.classList.remove('show');
        }, 3200);
      }
    }

    // Modal helpers
    function openExportModal() {
      const modal = document.getElementById('exportModal');
      if (modal) modal.classList.add('open');
    }

    function closeExportModal() {
      const modal = document.getElementById('exportModal');
      if (modal) modal.classList.remove('open');
    }

    function triggerReportDownload() {
      closeExportModal();
      showToast('Generating comprehensive report... Download starting');
      setTimeout(() => {
        showToast('Report downloaded: Edurup_Analytics_Overview.pdf');
      }, 1500);
    }

    // Initialize Trend Line Chart
    function initTrendChart(labels, values) {
      const ctx = document.getElementById('enrollmentsTrendChart');
      if (!ctx) return;

      if (trendChartInstance) {
        trendChartInstance.destroy();
      }

      const gradient = ctx.getContext('2d').createLinearGradient(0, 0, 0, 200);
      gradient.addColorStop(0, 'rgba(37, 99, 235, 0.22)');
      gradient.addColorStop(1, 'rgba(37, 99, 235, 0.00)');

      trendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
          labels: labels || ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{
            label: 'Enrollments',
            data: values || [220, 260, 240, 320, 380, 520],
            borderColor: '#2563EB',
            borderWidth: 3,
            backgroundColor: gradient,
            fill: true,
            tension: 0.38,
            pointBackgroundColor: '#2563EB',
            pointBorderColor: '#FFFFFF',
            pointBorderWidth: 2,
            pointRadius: [4, 4, 4, 4, 4, 6],
            pointHoverRadius: 7
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: '#0F172A',
              titleFont: { size: 12, weight: 'bold' },
              bodyFont: { size: 12 },
              padding: 10,
              cornerRadius: 8,
              displayColors: false,
              callbacks: {
                label: function(context) {
                  return context.parsed.y + ' Enrollments';
                }
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              ticks: { color: '#64748B', font: { size: 11, weight: '600' } }
            },
            y: {
              min: 0,
              max: 600,
              ticks: {
                stepSize: 100,
                color: '#64748B',
                font: { size: 11, weight: '600' }
              },
              grid: {
                color: '#F1F5F9',
                borderDash: [4, 4]
              }
            }
          }
        }
      });
    }

    // Initialize Donut Chart
    function initDonutChart(items) {
      const ctx = document.getElementById('courseEnrollmentsDonutChart');
      if (!ctx) return;

      if (donutChartInstance) {
        donutChartInstance.destroy();
      }

      const labels = items ? items.map(i => i.name) : ['Data Analytics', 'Data Science', 'Full Stack Developer', 'Digital Marketing', 'Python Full Stack', 'Others'];
      const data = items ? items.map(i => i.percentage) : [24, 18, 20, 17, 11, 10];
      const colors = items ? items.map(i => i.color) : ['#2563EB', '#06B6D4', '#10B981', '#EC4899', '#8B5CF6', '#94A3B8'];

      donutChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: labels,
          datasets: [{
            data: data,
            backgroundColor: colors,
            borderWidth: 2,
            borderColor: '#FFFFFF',
            hoverOffset: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '72%',
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: '#0F172A',
              padding: 8,
              cornerRadius: 8,
              callbacks: {
                label: function(context) {
                  return context.label + ': ' + context.parsed + '%';
                }
              }
            }
          }
        }
      });
    }

    // Initialize Placement Radial Gauge
    function initPlacementGauge(rate) {
      const ctx = document.getElementById('placementGaugeChart');
      if (!ctx) return;

      if (gaugeChartInstance) {
        gaugeChartInstance.destroy();
      }

      const percentage = rate || 70;
      gaugeChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          datasets: [{
            data: [percentage, 100 - percentage],
            backgroundColor: ['#10B981', '#F1F5F9'],
            borderWidth: 0,
            circumference: 360,
            rotation: 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '76%',
          plugins: {
            legend: { display: false },
            tooltip: { enabled: false }
          }
        }
      });
    }

    // Date Range change handler
    function handleDateRangeChange(range) {
      showToast('Filtering analytics for: ' + range);
      if (range === '30days') {
        initTrendChart(['W1', 'W2', 'W3', 'W4'], [70, 95, 115, 140]);
        document.getElementById('peakBadge').textContent = '140';
      } else if (range === '3months') {
        initTrendChart(['Sep', 'Oct', 'Nov'], [320, 380, 520]);
        document.getElementById('peakBadge').textContent = '520';
      } else {
        initTrendChart(['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'], [220, 260, 240, 320, 380, 520]);
        document.getElementById('peakBadge').textContent = '520';
      }
    }

    // Fetch dynamic dataset from backend
    async function loadReportsOverviewData() {
      try {
        const res = await fetch('/api/admin/reports/overview');
        const json = await res.json();
        if (json && json.success && json.data) {
          const d = json.data;
          if (d.kpis) {
            if (d.kpis.totalStudents) {
              document.getElementById('kpiTotalStudents').textContent = Number(d.kpis.totalStudents.value).toLocaleString();
              document.getElementById('kpiTotalStudentsTrend').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.kpis.totalStudents.growth}`;
            }
            if (d.kpis.totalCourses) {
              document.getElementById('kpiTotalCourses').textContent = d.kpis.totalCourses.value;
            }
            if (d.kpis.activeLearners) {
              document.getElementById('kpiActiveLearners').textContent = Number(d.kpis.activeLearners.value).toLocaleString();
              document.getElementById('kpiActiveLearnersTrend').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.kpis.activeLearners.growth}`;
            }
            if (d.kpis.totalInterns) {
              document.getElementById('kpiInterns').textContent = Number(d.kpis.totalInterns.value).toLocaleString();
              document.getElementById('kpiInternsTrend').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.kpis.totalInterns.growth}`;
            }
            if (d.kpis.placedStudents) {
              document.getElementById('kpiPlacedStudents').textContent = Number(d.kpis.placedStudents.value).toLocaleString();
              document.getElementById('kpiPlacedStudentsTrend').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.kpis.placedStudents.growth}`;
            }
            if (d.kpis.certificatesIssued) {
              document.getElementById('kpiCertificatesIssued').textContent = Number(d.kpis.certificatesIssued.value).toLocaleString();
            }
            if (d.kpis.lorsIssued) {
              document.getElementById('kpiLorsIssued').textContent = Number(d.kpis.lorsIssued.value).toLocaleString();
            }
          }

          if (d.enrollmentsTrend) {
            initTrendChart(d.enrollmentsTrend.labels, d.enrollmentsTrend.values);
            if (d.enrollmentsTrend.peakValue) {
              document.getElementById('peakBadge').textContent = d.enrollmentsTrend.peakValue;
            }
            if (d.enrollmentsTrend.growth) {
              document.getElementById('trendGrowthBadge').textContent = d.enrollmentsTrend.growth;
            }
          } else {
            initTrendChart();
          }

          if (d.courseEnrollments) {
            initDonutChart(d.courseEnrollments.items);
            if (d.courseEnrollments.total) {
              document.getElementById('donutTotalEnrollments').textContent = Number(d.courseEnrollments.total).toLocaleString();
            }
          } else {
            initDonutChart();
          }

          if (d.placementAnalytics) {
            initPlacementGauge(d.placementAnalytics.placementRate);
            document.getElementById('gaugePlacementRate').textContent = d.placementAnalytics.placementRate + '%';
            document.getElementById('placedCount').textContent = d.placementAnalytics.placedStudents;
            document.getElementById('hiringPartnersCount').textContent = d.placementAnalytics.hiringPartners;
            if (d.placementAnalytics.growth) {
              document.getElementById('placementGrowthBadge').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.placementAnalytics.growth}`;
            }
          } else {
            initPlacementGauge(70);
          }

          if (d.internshipAnalytics) {
            document.getElementById('internTotalCount').textContent = d.internshipAnalytics.totalInterns;
            document.getElementById('internOngoingCount').textContent = d.internshipAnalytics.ongoing;
            document.getElementById('internCompletedCount').textContent = d.internshipAnalytics.completed;
            document.getElementById('internConversionRate').textContent = '↗ ' + d.internshipAnalytics.conversionToPlacement + '%';
          }

          if (d.certificatesLorAnalytics) {
            document.getElementById('certsIssuedCount').textContent = Number(d.certificatesLorAnalytics.certificatesIssued).toLocaleString();
            document.getElementById('certsGrowthBadge').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.certificatesLorAnalytics.certificatesGrowth}`;
            document.getElementById('lorsIssuedCount').textContent = Number(d.certificatesLorAnalytics.lorsIssued).toLocaleString();
            document.getElementById('lorsGrowthBadge').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${d.certificatesLorAnalytics.lorsGrowth}`;
          }
        } else {
          initTrendChart();
          initDonutChart();
          initPlacementGauge(70);
        }
      } catch (e) {
        console.warn('Using offline dataset fallback:', e);
        initTrendChart();
        initDonutChart();
        initPlacementGauge(70);
      }
    }

    // On Document Ready
    document.addEventListener('DOMContentLoaded', () => {
      loadReportsOverviewData();
    });
  </script>
</body>
</html>
"""

with open('admin-reports.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ admin-reports.html generated successfully!")
