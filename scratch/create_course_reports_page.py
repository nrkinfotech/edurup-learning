import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Course Reports | Reports & Analytics | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <!-- Chart.js for smooth interactive rendering -->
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

    /* ---------------- HORIZONTAL SUB-CATEGORY TABS ---------------- */
    .subtabs-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 24px;
      overflow-x: auto;
      padding-bottom: 4px;
    }

    .subtab-btn {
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

    .subtab-btn:hover {
      background: #F8FAFC;
      border-color: #CBD5E1;
      color: var(--text-main);
    }

    .subtab-btn.active {
      background: var(--primary) !important;
      color: #FFFFFF !important;
      border-color: var(--primary) !important;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 6 KPI STATS CARDS ---------------- */
    .kpi-grid-6 {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 14px;
      margin-bottom: 24px;
    }

    .kpi-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 14px;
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
      width: 40px;
      height: 40px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }

    .kpi-info {
      flex: 1;
      min-width: 0;
      line-height: 1.15;
    }

    .kpi-value {
      font-size: 20px;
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

    .kpi-badge {
      display: inline-flex;
      align-items: center;
      gap: 2px;
      font-size: 10px;
      font-weight: 700;
      margin-top: 3px;
      padding: 2px 6px;
      border-radius: 999px;
    }

    .badge-green { background: #ECFDF5; color: #10B981; }
    .badge-blue { background: #EFF6FF; color: #2563EB; }

    /* ---------------- THREE VISUAL CHARTS ROW ---------------- */
    .visual-charts-row {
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
      margin-bottom: 12px;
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
      margin-left: 4px;
    }

    /* Trend Chart */
    .trend-chart-box {
      position: relative;
      width: 100%;
      height: 185px;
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
      z-index: 5;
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

    /* Donut Chart Layout */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 16px;
      padding-top: 8px;
    }

    .donut-chart-box {
      width: 155px;
      height: 155px;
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
      font-size: 10px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .donut-legend-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
      flex: 1;
      min-width: 0;
    }

    .legend-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11.5px;
    }

    .legend-left {
      display: flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      color: #334155;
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
    }

    /* Learning Engagement */
    .engagement-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      padding-top: 4px;
    }

    .engagement-row {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .engagement-labels {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
    }

    .engagement-val {
      font-weight: 700;
      color: var(--text-main);
    }

    .engagement-bar-track {
      width: 100%;
      height: 8px;
      background: #F1F5F9;
      border-radius: 999px;
      overflow: hidden;
    }

    .engagement-bar-fill {
      height: 100%;
      border-radius: 999px;
      transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* ---------------- ROW 3: SPLIT SECTION (TABLE & DETAILS) ---------------- */
    .split-layout-grid {
      display: grid;
      grid-template-columns: 2.1fr 1fr;
      gap: 20px;
      align-items: start;
    }

    /* Course Table Card */
    .table-container-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px 22px;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.02);
    }

    .table-header-filter-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    .table-title-area {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .table-title-area i {
      color: var(--primary);
      font-size: 16px;
    }

    .table-title-area h3 {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-main);
    }

    .table-controls {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .filter-dropdown {
      height: 34px;
      padding: 0 12px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
      cursor: pointer;
      outline: none;
    }

    /* Table Styles */
    .table-wrap {
      overflow-x: auto;
    }

    .courses-data-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }

    .courses-data-table th {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      padding: 10px 10px;
      border-bottom: 1px solid var(--border);
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }

    .courses-data-table td {
      font-size: 12.5px;
      padding: 12px 10px;
      border-bottom: 1px solid var(--border-light);
      color: #334155;
      font-weight: 600;
      vertical-align: middle;
    }

    .courses-data-table tr.clickable-row {
      cursor: pointer;
      transition: background 0.15s;
    }

    .courses-data-table tr.clickable-row:hover {
      background: #F8FAFC;
    }

    .courses-data-table tr.selected-row {
      background: #EFF6FF !important;
    }

    /* Badges */
    .course-badge {
      display: inline-block;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .badge-blue { background: #EFF6FF; color: #2563EB; }
    .badge-cyan { background: #ECFEFF; color: #0891B2; }
    .badge-green { background: #ECFDF5; color: #059669; }
    .badge-yellow { background: #FEF9C3; color: #D97706; }
    .badge-pink { background: #FEE2E2; color: #DC2626; }
    .badge-purple { background: #F5F3FF; color: #7C3AED; }
    .badge-gray { background: #F1F5F9; color: #475569; }

    /* Progress cell */
    .progress-cell {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 105px;
    }

    .progress-track {
      flex: 1;
      height: 6px;
      background: #F1F5F9;
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      border-radius: 999px;
    }

    .progress-num {
      width: 32px;
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    /* Action Icons */
    .actions-cell {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .action-icon-btn {
      width: 26px;
      height: 26px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: #64748B;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      cursor: pointer;
      transition: all 0.15s;
    }

    .action-icon-btn:hover {
      background: #EFF6FF;
      color: #2563EB;
      border-color: #BFDBFE;
    }

    /* Pagination */
    .pagination-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 18px;
      padding-top: 14px;
      border-top: 1px solid var(--border);
      flex-wrap: wrap;
      gap: 12px;
    }

    .pagination-info {
      font-size: 12px;
      color: var(--text-muted);
      font-weight: 600;
    }

    .pagination-pages {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .page-btn {
      width: 30px;
      height: 30px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: #334155;
      font-size: 12px;
      font-weight: 600;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.15s;
    }

    .page-btn:hover {
      background: #F8FAFC;
    }

    .page-btn.active {
      background: var(--primary) !important;
      color: #FFFFFF !important;
      border-color: var(--primary) !important;
    }

    /* Right Course Details Panel */
    .details-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 20px;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.02);
      display: flex;
      flex-direction: column;
      position: sticky;
      top: 90px;
    }

    .details-title-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 18px;
    }

    .details-title-wrap i {
      color: var(--primary);
      font-size: 16px;
    }

    .details-title-wrap h3 {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-main);
    }

    .course-header-box {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 16px;
    }

    .course-header-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .course-avatar-box {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: #EFF6FF;
      color: #2563EB;
      font-size: 16px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .course-name-title {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
    }

    .status-active-pill {
      background: #ECFDF5;
      color: #059669;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 999px;
    }

    /* Details Meta List */
    .details-meta-list {
      display: flex;
      flex-direction: column;
      gap: 13px;
      margin-bottom: 24px;
    }

    .details-meta-item {
      display: flex;
      align-items: center;
      font-size: 12.5px;
      justify-content: space-between;
    }

    .meta-lbl {
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--text-muted);
      font-weight: 600;
      width: 145px;
      flex-shrink: 0;
    }

    .meta-lbl i {
      font-size: 13px;
      color: var(--primary);
      width: 16px;
      text-align: center;
    }

    .meta-val {
      font-weight: 700;
      color: var(--text-main);
      flex: 1;
      text-align: left;
    }

    .btn-view-detailed {
      background: var(--primary);
      color: #FFFFFF;
      border: none;
      border-radius: 8px;
      padding: 11px 16px;
      font-size: 13px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      cursor: pointer;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
      width: 100%;
      text-decoration: none;
    }

    .btn-view-detailed:hover {
      background: var(--primary-hover);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
      transform: translateY(-1px);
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
      width: 520px;
      max-width: 90vw;
      box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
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
      .kpi-grid-6 {
        grid-template-columns: repeat(3, 1fr);
      }
      .visual-charts-row {
        grid-template-columns: 1fr;
      }
      .split-layout-grid {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 768px) {
      .kpi-grid-6 {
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
        <input type="text" class="search-input" id="adminGlobalSearch" placeholder="Search courses, students, reports..." />
      </div>

      <div class="header-actions">
        <button class="icon-btn" onclick="showToast('Notification: Monthly course completion benchmarks published')" title="Notifications">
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
        <span class="active">Course Reports</span>
      </div>

      <!-- TITLE ROW -->
      <div class="page-title-row">
        <div class="title-left">
          <div class="page-title-icon">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="page-title-text">
            <h1>Course Reports</h1>
            <p>Detailed insights on course enrollments, completion, engagement, assessments and outcomes.</p>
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

      <!-- HORIZONTAL SUB-CATEGORY TABS -->
      <div class="subtabs-bar">
        <a href="javascript:void(0)" class="subtab-btn active">
          <i class="fa-solid fa-chart-simple"></i>
          <span>Overview</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Course Enrollments analytics view')" class="subtab-btn">
          <i class="fa-solid fa-users"></i>
          <span>Enrollments</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Syllabus Completion & Progress')" class="subtab-btn">
          <i class="fa-solid fa-chart-line"></i>
          <span>Progress</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Course Assessments & Quiz performance')" class="subtab-btn">
          <i class="fa-regular fa-square-check"></i>
          <span>Assessments</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Capstone & Module Projects')" class="subtab-btn">
          <i class="fa-solid fa-layer-group"></i>
          <span>Projects</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Batch-wise distribution')" class="subtab-btn">
          <i class="fa-regular fa-calendar"></i>
          <span>Batch-wise</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Career Outcomes & Placements')" class="subtab-btn">
          <i class="fa-solid fa-trophy"></i>
          <span>Outcomes</span>
        </a>
      </div>

      <!-- ROW 1: 6 KPI STATS CARDS -->
      <div class="kpi-grid-6">
        <!-- 1. Total Courses -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #F5F3FF; color: #8B5CF6;">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiTotalCourses">12</div>
            <div class="kpi-label">Total Courses</div>
          </div>
        </div>

        <!-- 2. Total Enrollments -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #ECFDF5; color: #10B981;">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiTotalEnrollments">3,248</div>
            <div class="kpi-label">Total Enrollments</div>
            <div class="kpi-badge badge-green" id="kpiEnrollmentsGrowth"><i class="fa-solid fa-arrow-up"></i> +22%</div>
          </div>
        </div>

        <!-- 3. Active Learners -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #EFF6FF; color: #2563EB;">
            <i class="fa-regular fa-circle-play"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiActiveLearners">2,436</div>
            <div class="kpi-label">Active Learners</div>
            <div class="kpi-badge badge-green" id="kpiActivePct">75%</div>
          </div>
        </div>

        <!-- 4. Course Completed -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #F5F3FF; color: #8B5CF6;">
            <i class="fa-regular fa-circle-check"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiCourseCompleted">1,846</div>
            <div class="kpi-label">Course Completed</div>
            <div class="kpi-badge badge-blue" id="kpiCompletedPct">57%</div>
          </div>
        </div>

        <!-- 5. Avg. Assessment Score -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FFF7ED; color: #F97316;">
            <i class="fa-solid fa-briefcase"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiAvgAssessment">82%</div>
            <div class="kpi-label">Avg. Assessment Score</div>
          </div>
        </div>

        <!-- 6. Avg. Placement Rate -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FDF2F8; color: #EC4899;">
            <i class="fa-solid fa-trophy"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiPlacementRate">70%</div>
            <div class="kpi-label">Avg. Placement Rate</div>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 ANALYTICS VISUAL CARDS -->
      <div class="visual-charts-row">
        <!-- 1. Enrollments Trend -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-arrow-trend-up card-title-icon"></i>
              <h3>Enrollments Trend</h3>
            </div>
            <div>
              <span class="growth-pill" id="trendGrowthBadge"><i class="fa-solid fa-arrow-up"></i> +22%</span>
              <span class="sub-period-text">vs. previous period</span>
            </div>
          </div>

          <div class="trend-chart-box">
            <div class="peak-tag" id="peakBadge">520</div>
            <canvas id="enrollmentsTrendChart"></canvas>
          </div>
        </div>

        <!-- 2. Course Completion Status -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-regular fa-circle-check card-title-icon"></i>
              <h3>Course Completion Status</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-chart-box">
              <canvas id="completionDonutChart"></canvas>
              <div class="donut-center-info">
                <div class="big-num" id="donutTotalCompleted">1,846</div>
                <div class="sub-txt">Completed (57%)</div>
              </div>
            </div>

            <div class="donut-legend-list" id="completionLegendList">
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #10B981;"></span>Completed</div>
                <div class="legend-right">1,846 (57%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #2563EB;"></span>In Progress</div>
                <div class="legend-right">836 (26%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #F59E0B;"></span>Not Started</div>
                <div class="legend-right">372 (11%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #EF4444;"></span>Dropped</div>
                <div class="legend-right">194 (6%)</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 3. Learning Engagement -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-chart-simple card-title-icon"></i>
              <h3>Learning Engagement</h3>
            </div>
          </div>

          <div class="engagement-list" id="engagementList">
            <div class="engagement-row">
              <div class="engagement-labels">
                <span>Avg. Attendance</span>
                <span class="engagement-val" id="valAttendance">86%</span>
              </div>
              <div class="engagement-bar-track">
                <div class="engagement-bar-fill" id="barAttendance" style="width: 86%; background: #10B981;"></div>
              </div>
            </div>

            <div class="engagement-row">
              <div class="engagement-labels">
                <span>Avg. Assessment</span>
                <span class="engagement-val" id="valAssessment">82%</span>
              </div>
              <div class="engagement-bar-track">
                <div class="engagement-bar-fill" id="barAssessment" style="width: 82%; background: #2563EB;"></div>
              </div>
            </div>

            <div class="engagement-row">
              <div class="engagement-labels">
                <span>Project Completion</span>
                <span class="engagement-val" id="valProjects">76%</span>
              </div>
              <div class="engagement-bar-track">
                <div class="engagement-bar-fill" id="barProjects" style="width: 76%; background: #8B5CF6;"></div>
              </div>
            </div>

            <div class="engagement-row">
              <div class="engagement-labels">
                <span>Course Rating</span>
                <span class="engagement-val" id="valRating" style="color: #F59E0B;"><i class="fa-solid fa-star" style="font-size: 11px; margin-right: 2px;"></i> 4.6 / 5</span>
              </div>
              <div class="engagement-bar-track">
                <div class="engagement-bar-fill" id="barRating" style="width: 92%; background: #F59E0B;"></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ROW 3: SPLIT SECTION (COURSE-WISE PERFORMANCE & DETAILS) -->
      <div class="split-layout-grid">
        <!-- LEFT: Course-wise Performance Table -->
        <div class="table-container-card">
          <div class="table-header-filter-bar">
            <div class="table-title-area">
              <i class="fa-solid fa-layer-group"></i>
              <h3>Course-wise Performance</h3>
            </div>

            <div class="table-controls">
              <select class="filter-dropdown" id="courseFilter" onchange="filterCourseTable()">
                <option value="All">All Courses</option>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
                <option value="Java Full Stack">Java Full Stack</option>
                <option value="AI & ML">AI & ML</option>
                <option value="Cloud (AWS & Azure)">Cloud (AWS & Azure)</option>
              </select>

              <select class="filter-dropdown" id="batchFilter" onchange="filterCourseTable()">
                <option value="All">All Batches</option>
                <option value="Batch A">Batch A</option>
                <option value="Batch B">Batch B</option>
                <option value="Batch C">Batch C</option>
              </select>

              <select class="filter-dropdown" id="statusFilter" onchange="filterCourseTable()">
                <option value="All">All Status</option>
                <option value="Active">Active</option>
                <option value="Completed">Completed</option>
              </select>
            </div>
          </div>

          <div class="table-wrap">
            <table class="courses-data-table">
              <thead>
                <tr>
                  <th style="width: 28px;">#</th>
                  <th>Course</th>
                  <th>Enrollments</th>
                  <th>Active</th>
                  <th>Completion</th>
                  <th>Assessment Avg.</th>
                  <th>Placement Rate</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="coursesTableBody">
                <!-- Row 1: Data Analytics -->
                <tr class="clickable-row selected-row" onclick="selectCourse(0)">
                  <td>1</td>
                  <td><span class="course-badge badge-blue">Data Analytics</span></td>
                  <td>780</td>
                  <td>618</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">63%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 63%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>84%</td>
                  <td>72%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(0)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 2: Data Science -->
                <tr class="clickable-row" onclick="selectCourse(1)">
                  <td>2</td>
                  <td><span class="course-badge badge-cyan">Data Science</span></td>
                  <td>584</td>
                  <td>460</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">58%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 58%; background: #2563EB;"></div></div>
                    </div>
                  </td>
                  <td>82%</td>
                  <td>69%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(1)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 3: Full Stack Developer -->
                <tr class="clickable-row" onclick="selectCourse(2)">
                  <td>3</td>
                  <td><span class="course-badge badge-green">Full Stack Developer</span></td>
                  <td>650</td>
                  <td>520</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">62%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 62%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>80%</td>
                  <td>70%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(2)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 4: Digital Marketing -->
                <tr class="clickable-row" onclick="selectCourse(3)">
                  <td>4</td>
                  <td><span class="course-badge badge-yellow">Digital Marketing</span></td>
                  <td>552</td>
                  <td>438</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">61%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 61%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>79%</td>
                  <td>71%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(3)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 5: Python Full Stack -->
                <tr class="clickable-row" onclick="selectCourse(4)">
                  <td>5</td>
                  <td><span class="course-badge badge-pink">Python Full Stack</span></td>
                  <td>357</td>
                  <td>286</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">55%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 55%; background: #F97316;"></div></div>
                    </div>
                  </td>
                  <td>77%</td>
                  <td>66%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(4)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 6: Java Full Stack -->
                <tr class="clickable-row" onclick="selectCourse(5)">
                  <td>6</td>
                  <td><span class="course-badge badge-purple">Java Full Stack</span></td>
                  <td>198</td>
                  <td>156</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">52%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 52%; background: #F97316;"></div></div>
                    </div>
                  </td>
                  <td>76%</td>
                  <td>65%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(5)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 7: AI & ML -->
                <tr class="clickable-row" onclick="selectCourse(6)">
                  <td>7</td>
                  <td><span class="course-badge badge-gray">AI & ML</span></td>
                  <td>112</td>
                  <td>94</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">49%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 49%; background: #F97316;"></div></div>
                    </div>
                  </td>
                  <td>74%</td>
                  <td>62%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(6)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 8: Cloud (AWS & Azure) -->
                <tr class="clickable-row" onclick="selectCourse(7)">
                  <td>8</td>
                  <td><span class="course-badge badge-cyan">Cloud (AWS & Azure)</span></td>
                  <td>115</td>
                  <td>92</td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">57%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 57%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>80%</td>
                  <td>68%</td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Course Details" onclick="event.stopPropagation(); viewCourseDossier(7)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Course Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('More actions')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div class="pagination-info">Showing 1 to 8 of 12 courses</div>
            <div class="pagination-pages">
              <button class="page-btn" onclick="showToast('Previous page')"><i class="fa-solid fa-chevron-left" style="font-size: 10px;"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2')">2</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right" style="font-size: 10px;"></i></button>
            </div>
          </div>
        </div>

        <!-- RIGHT: Course Details Panel -->
        <div class="details-card">
          <div class="details-title-wrap">
            <i class="fa-solid fa-graduation-cap"></i>
            <h3>Course Details</h3>
          </div>

          <div class="course-header-box">
            <div class="course-header-left">
              <div class="course-avatar-box">
                <i class="fa-solid fa-chart-simple"></i>
              </div>
              <div class="course-name-title" id="detailsCourseName">Data Analytics</div>
            </div>
            <span class="status-active-pill" id="detailsCourseStatus">Active</span>
          </div>

          <div class="details-meta-list">
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-folder-open"></i> Total Enrollments :</span>
              <span class="meta-val" id="detailsEnrollments">780</span>
            </div>
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-users"></i> Active Learners :</span>
              <span class="meta-val" id="detailsActive">618</span>
            </div>
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-circle-check"></i> Completed :</span>
              <span class="meta-val" id="detailsCompleted">491 (63%)</span>
            </div>
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-chart-column"></i> Avg. Assessment :</span>
              <span class="meta-val" id="detailsAssessment">84%</span>
            </div>
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-trophy"></i> Placement Rate :</span>
              <span class="meta-val" id="detailsPlacement">72%</span>
            </div>
            <div class="details-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-star" style="color: #EAB308;"></i> Avg. Rating :</span>
              <span class="meta-val" id="detailsRating" style="color: #EAB308;"><i class="fa-solid fa-star" style="font-size: 11px;"></i> 4.6 / 5</span>
            </div>
          </div>

          <button class="btn-view-detailed" onclick="openDetailedModal()">
            <i class="fa-solid fa-arrow-up-right-from-square"></i>
            <span>View Detailed Course Report</span>
          </button>
        </div>
      </div>

    </div>
  </main>

  <!-- EXPORT MODAL -->
  <div class="modal-backdrop" id="exportModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3><i class="fa-solid fa-file-export" style="color: var(--primary); margin-right: 8px;"></i>Export Course Reports</h3>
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
          <label style="font-size: 13px; font-weight: 700; color: #334155; display: block; margin-bottom: 6px;">Filter By Program</label>
          <select class="filter-dropdown" style="width: 100%;">
            <option>All Courses (12 Programs)</option>
            <option>Top Enrolled Programs</option>
            <option>Active Batches Only</option>
          </select>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeExportModal()">Cancel</button>
        <button class="btn-primary" onclick="triggerReportDownload()"><i class="fa-solid fa-download" style="margin-right: 6px;"></i>Download Report</button>
      </div>
    </div>
  </div>

  <!-- DETAILED COURSE MODAL -->
  <div class="modal-backdrop" id="detailedCourseModal">
    <div class="modal-card" style="width: 600px;">
      <div class="modal-header">
        <h3 id="modalCourseTitle"><i class="fa-solid fa-graduation-cap" style="color: var(--primary); margin-right: 8px;"></i>Course Comprehensive Dossier</h3>
        <button class="modal-close-btn" onclick="closeDetailedModal()"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body" id="modalCourseBody">
        <!-- Rendered dynamically -->
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeDetailedModal()">Close</button>
        <button class="btn-primary" onclick="showToast('Exporting course dossier PDF...')"><i class="fa-solid fa-print" style="margin-right: 6px;"></i>Print Dossier</button>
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
    // Global chart instances
    let trendChartInstance = null;
    let completionChartInstance = null;

    // Course dataset
    let coursesDataset = [
      {
        order: 1,
        courseName: 'Data Analytics',
        badgeClass: 'badge-blue',
        enrollments: 780,
        active: 618,
        completion: 63,
        completedCount: 491,
        progressColor: '#10B981',
        assessment: 84,
        placement: 72,
        rating: 4.6,
        status: 'Active'
      },
      {
        order: 2,
        courseName: 'Data Science',
        badgeClass: 'badge-cyan',
        enrollments: 584,
        active: 460,
        completion: 58,
        completedCount: 339,
        progressColor: '#2563EB',
        assessment: 82,
        placement: 69,
        rating: 4.5,
        status: 'Active'
      },
      {
        order: 3,
        courseName: 'Full Stack Developer',
        badgeClass: 'badge-green',
        enrollments: 650,
        active: 520,
        completion: 62,
        completedCount: 403,
        progressColor: '#10B981',
        assessment: 80,
        placement: 70,
        rating: 4.7,
        status: 'Active'
      },
      {
        order: 4,
        courseName: 'Digital Marketing',
        badgeClass: 'badge-yellow',
        enrollments: 552,
        active: 438,
        completion: 61,
        completedCount: 337,
        progressColor: '#10B981',
        assessment: 79,
        placement: 71,
        rating: 4.6,
        status: 'Active'
      },
      {
        order: 5,
        courseName: 'Python Full Stack',
        badgeClass: 'badge-pink',
        enrollments: 357,
        active: 286,
        completion: 55,
        completedCount: 196,
        progressColor: '#F97316',
        assessment: 77,
        placement: 66,
        rating: 4.4,
        status: 'Active'
      },
      {
        order: 6,
        courseName: 'Java Full Stack',
        badgeClass: 'badge-purple',
        enrollments: 198,
        active: 156,
        completion: 52,
        completedCount: 103,
        progressColor: '#F97316',
        assessment: 76,
        placement: 65,
        rating: 4.3,
        status: 'Active'
      },
      {
        order: 7,
        courseName: 'AI & ML',
        badgeClass: 'badge-gray',
        enrollments: 112,
        active: 94,
        completion: 49,
        completedCount: 55,
        progressColor: '#F97316',
        assessment: 74,
        placement: 62,
        rating: 4.5,
        status: 'Active'
      },
      {
        order: 8,
        courseName: 'Cloud (AWS & Azure)',
        badgeClass: 'badge-cyan',
        enrollments: 115,
        active: 92,
        completion: 57,
        completedCount: 66,
        progressColor: '#10B981',
        assessment: 80,
        placement: 68,
        rating: 4.7,
        status: 'Active'
      }
    ];

    let currentSelectedIndex = 0;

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
      showToast('Compiling course performance reports... Download starting');
      setTimeout(() => {
        showToast('Report downloaded: Edurup_Course_Reports.pdf');
      }, 1500);
    }

    function openDetailedModal() {
      const c = coursesDataset[currentSelectedIndex] || coursesDataset[0];
      const title = document.getElementById('modalCourseTitle');
      const body = document.getElementById('modalCourseBody');
      if (title && body) {
        title.innerHTML = `<i class="fa-solid fa-graduation-cap" style="color: var(--primary); margin-right: 8px;"></i>${c.courseName} Dossier`;
        body.innerHTML = `
          <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid var(--border-light);">
            <div style="display: flex; align-items: center; gap: 12px;">
              <div style="width: 44px; height: 44px; border-radius: 10px; background: #EFF6FF; color: #2563EB; display: flex; align-items: center; justify-content: center; font-size: 18px;">
                <i class="fa-solid fa-chart-simple"></i>
              </div>
              <div>
                <h4 style="font-size: 16px; font-weight: 800; color: #0F172A;">${c.courseName}</h4>
                <p style="font-size: 12px; color: #64748B;">Accredited Industry Curriculum</p>
              </div>
            </div>
            <span class="status-active-pill">${c.status}</span>
          </div>

          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 20px;">
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Total Students</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${c.enrollments}</div>
            </div>
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Completion Rate</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${c.completion}%</div>
            </div>
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Placement Success</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${c.placement}%</div>
            </div>
          </div>

          <div style="display: flex; flex-direction: column; gap: 10px; font-size: 13px;">
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Active Learners:</span>
              <span style="font-weight: 700; color: #0F172A;">${c.active} Students</span>
            </div>
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Graduated Students:</span>
              <span style="font-weight: 700; color: #0F172A;">${c.completedCount} (${c.completion}%)</span>
            </div>
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Assessment Benchmark:</span>
              <span style="font-weight: 700; color: #2563EB;">${c.assessment}% Average Score</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
              <span style="color: #64748B; font-weight: 600;">Student Satisfaction:</span>
              <span style="font-weight: 700; color: #EAB308;">★ ${c.rating} / 5</span>
            </div>
          </div>
        `;
      }
      const modal = document.getElementById('detailedCourseModal');
      if (modal) modal.classList.add('open');
    }

    function closeDetailedModal() {
      const modal = document.getElementById('detailedCourseModal');
      if (modal) modal.classList.remove('open');
    }

    // Select course row & update right panel
    function selectCourse(index) {
      currentSelectedIndex = index;
      const rows = document.querySelectorAll('#coursesTableBody tr');
      rows.forEach((r, idx) => {
        if (idx === index) {
          r.classList.add('selected-row');
        } else {
          r.classList.remove('selected-row');
        }
      });

      const c = coursesDataset[index];
      if (!c) return;

      document.getElementById('detailsCourseName').textContent = c.courseName;
      document.getElementById('detailsCourseStatus').textContent = c.status;
      document.getElementById('detailsEnrollments').textContent = c.enrollments;
      document.getElementById('detailsActive').textContent = c.active;
      document.getElementById('detailsCompleted').textContent = `${c.completedCount} (${c.completion}%)`;
      document.getElementById('detailsAssessment').textContent = c.assessment + '%';
      document.getElementById('detailsPlacement').textContent = c.placement + '%';
      document.getElementById('detailsRating').innerHTML = `<i class="fa-solid fa-star" style="font-size: 11px;"></i> ${c.rating} / 5`;
    }

    function viewCourseDossier(index) {
      selectCourse(index);
      openDetailedModal();
    }

    // 1. Initialize Trend Line Chart
    function initTrendChart(trend) {
      const ctx = document.getElementById('enrollmentsTrendChart');
      if (!ctx) return;
      if (trendChartInstance) trendChartInstance.destroy();

      const labels = trend ? trend.labels : ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'];
      const values = trend ? trend.values : [220, 260, 240, 320, 380, 520];

      const gradient = ctx.getContext('2d').createLinearGradient(0, 0, 0, 185);
      gradient.addColorStop(0, 'rgba(37, 99, 235, 0.22)');
      gradient.addColorStop(1, 'rgba(37, 99, 235, 0.00)');

      trendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
          labels: labels,
          datasets: [{
            label: 'Enrollments',
            data: values,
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
              padding: 8,
              cornerRadius: 8,
              displayColors: false,
              callbacks: {
                label: function(ctx) {
                  return ctx.parsed.y + ' Enrollments';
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

    // 2. Initialize Completion Donut Chart
    function initCompletionDonutChart(data) {
      const ctx = document.getElementById('completionDonutChart');
      if (!ctx) return;
      if (completionChartInstance) completionChartInstance.destroy();

      const counts = data ? [data.completed.count, data.inProgress.count, data.notStarted.count, data.dropped.count] : [1846, 836, 372, 194];
      const colors = ['#10B981', '#2563EB', '#F59E0B', '#EF4444'];

      completionChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Completed', 'In Progress', 'Not Started', 'Dropped'],
          datasets: [{
            data: counts,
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
                label: function(ctx) {
                  return ctx.label + ': ' + ctx.parsed.toLocaleString() + ' students';
                }
              }
            }
          }
        }
      });
    }

    // Filter Table
    function filterCourseTable() {
      const course = document.getElementById('courseFilter').value;
      const status = document.getElementById('statusFilter').value;

      const rows = document.querySelectorAll('#coursesTableBody tr');
      rows.forEach((r, idx) => {
        const c = coursesDataset[idx];
        if (!c) return;
        const matchesCourse = (course === 'All') || c.courseName.toLowerCase().includes(course.toLowerCase());
        const matchesStatus = (status === 'All') || c.status.toLowerCase() === status.toLowerCase();

        if (matchesCourse && matchesStatus) {
          r.style.display = '';
        } else {
          r.style.display = 'none';
        }
      });
    }

    function handleDateRangeChange(range) {
      showToast('Filtered course reports for: ' + range);
      if (range === '30days') {
        initTrendChart({ labels: ['W1', 'W2', 'W3', 'W4'], values: [90, 110, 130, 160] });
        document.getElementById('peakBadge').textContent = '160';
      } else if (range === '3months') {
        initTrendChart({ labels: ['Sep', 'Oct', 'Nov'], values: [320, 380, 520] });
        document.getElementById('peakBadge').textContent = '520';
      } else {
        initTrendChart();
        document.getElementById('peakBadge').textContent = '520';
      }
    }

    // Fetch dynamic dataset from backend
    async function loadCourseReportsData() {
      try {
        const res = await fetch('/api/admin/reports/courses');
        const json = await res.json();
        if (json && json.success) {
          if (json.kpis) {
            document.getElementById('kpiTotalCourses').textContent = json.kpis.totalCourses;
            document.getElementById('kpiTotalEnrollments').textContent = Number(json.kpis.totalEnrollments).toLocaleString();
            document.getElementById('kpiEnrollmentsGrowth').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${json.kpis.enrollmentsGrowth}`;
            document.getElementById('kpiActiveLearners').textContent = Number(json.kpis.activeLearners).toLocaleString();
            document.getElementById('kpiActivePct').textContent = json.kpis.activeLearnersPercentage;
            document.getElementById('kpiCourseCompleted').textContent = Number(json.kpis.courseCompleted).toLocaleString();
            document.getElementById('kpiCompletedPct').textContent = json.kpis.courseCompletedPercentage;
            document.getElementById('kpiAvgAssessment').textContent = json.kpis.avgAssessmentScore;
            document.getElementById('kpiPlacementRate').textContent = json.kpis.avgPlacementRate;
          }

          if (json.enrollmentTrend) {
            initTrendChart(json.enrollmentTrend);
            document.getElementById('peakBadge').textContent = json.enrollmentTrend.peakValue;
          } else {
            initTrendChart();
          }

          if (json.completionStatus) {
            initCompletionDonutChart(json.completionStatus);
            document.getElementById('donutTotalCompleted').textContent = Number(json.completionStatus.totalCompleted).toLocaleString();
          } else {
            initCompletionDonutChart();
          }

          if (json.courses && json.courses.length > 0) {
            coursesDataset = json.courses;
            selectCourse(0);
          }
        } else {
          initTrendChart();
          initCompletionDonutChart();
        }
      } catch (e) {
        console.warn('Using offline dataset fallback for course reports:', e);
        initTrendChart();
        initCompletionDonutChart();
      }
    }

    document.addEventListener('DOMContentLoaded', () => {
      loadCourseReportsData();
    });
  </script>
</body>
</html>
"""

with open('admin-course-reports.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ admin-course-reports.html created successfully!")
