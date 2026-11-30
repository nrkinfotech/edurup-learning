import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Student Reports | Reports & Analytics | Edurup Learning</title>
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

    /* ---------------- HORIZONTAL CATEGORY SUB-TABS ---------------- */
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
    .badge-amber { background: #FFFBEB; color: #F59E0B; }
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

    /* Course Progress (Avg.) Bar Chart */
    .bar-chart-box {
      position: relative;
      width: 100%;
      height: 180px;
      margin-top: 6px;
    }

    /* Student Performance Line Chart */
    .line-chart-box {
      position: relative;
      width: 100%;
      height: 180px;
      margin-top: 6px;
    }

    .peak-tag {
      position: absolute;
      top: 6px;
      right: 18px;
      background: #8B5CF6;
      color: #FFFFFF;
      font-size: 11px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 6px;
      box-shadow: 0 2px 6px rgba(139, 92, 246, 0.3);
      display: flex;
      align-items: center;
      gap: 4px;
      z-index: 5;
    }

    .peak-tag::after {
      content: '';
      position: absolute;
      bottom: -4px;
      right: 16px;
      width: 0;
      height: 0;
      border-left: 4px solid transparent;
      border-right: 4px solid transparent;
      border-top: 4px solid #8B5CF6;
    }

    /* ---------------- ROW 3: SPLIT LAYOUT (LIST & SUMMARY) ---------------- */
    .split-layout-grid {
      display: grid;
      grid-template-columns: 2.1fr 1fr;
      gap: 20px;
      align-items: start;
    }

    /* Table Card */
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

    .table-search-box {
      position: relative;
      width: 250px;
    }

    .table-search-box i {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 12px;
    }

    .table-search-box input {
      width: 100%;
      height: 34px;
      padding: 0 12px 0 32px;
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      outline: none;
      transition: all 0.2s;
    }

    .table-search-box input:focus {
      background: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 0 0 2px rgba(37,99,235,0.12);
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

    .btn-more-filters {
      height: 34px;
      padding: 0 12px;
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
      display: flex;
      align-items: center;
      gap: 6px;
      cursor: pointer;
      transition: background 0.15s;
    }

    .btn-more-filters:hover {
      background: #F8FAFC;
    }

    /* Student Table */
    .table-wrap {
      overflow-x: auto;
    }

    .students-data-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }

    .students-data-table th {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      padding: 10px 10px;
      border-bottom: 1px solid var(--border);
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }

    .students-data-table td {
      font-size: 12.5px;
      padding: 12px 10px;
      border-bottom: 1px solid var(--border-light);
      color: #334155;
      font-weight: 600;
      vertical-align: middle;
    }

    .students-data-table tr.clickable-row {
      cursor: pointer;
      transition: background 0.15s;
    }

    .students-data-table tr.clickable-row:hover {
      background: #F8FAFC;
    }

    .students-data-table tr.selected-row {
      background: #EFF6FF !important;
    }

    /* Student Name Column with Avatar */
    .student-cell {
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
      color: #FFFFFF;
      font-size: 11px;
      font-weight: 700;
      flex-shrink: 0;
    }

    .student-cell-name {
      font-weight: 700;
      color: var(--text-main);
      white-space: nowrap;
    }

    /* Course Badges */
    .course-badge {
      display: inline-block;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .badge-blue { background: #EFF6FF; color: #2563EB; }
    .badge-cyan { background: #ECFEFF; color: #0891B2; }
    .badge-purple { background: #F5F3FF; color: #7C3AED; }
    .badge-yellow { background: #FEF9C3; color: #D97706; }
    .badge-pink { background: #FDF2F8; color: #DB2777; }

    /* Progress Cell */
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

    /* Status Badges */
    .status-pill {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }

    .status-on-track { background: #ECFDF5; color: #059669; }
    .status-need-attention { background: #FFFBEB; color: #D97706; }
    .status-at-risk { background: #FEF2F2; color: #DC2626; }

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

    /* Right Student Summary Panel */
    .summary-card {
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

    .summary-title-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 18px;
    }

    .summary-title-wrap i {
      color: var(--primary);
      font-size: 16px;
    }

    .summary-title-wrap h3 {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-main);
    }

    .summary-profile-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 16px;
    }

    .summary-profile-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .summary-avatar-big {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: #2563EB;
      color: #FFFFFF;
      font-size: 16px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .summary-name-box h4 {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.2;
    }

    .summary-name-box span {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
    }

    /* Summary Meta List */
    .summary-meta-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
      margin-bottom: 22px;
    }

    .summary-meta-item {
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
      width: 140px;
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
      display: flex;
      align-items: center;
      gap: 6px;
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
        <input type="text" class="search-input" id="adminGlobalSearch" placeholder="Search students, reports, courses..." />
      </div>

      <div class="header-actions">
        <button class="icon-btn" onclick="showToast('Notification: 5 students moved to On Track status')" title="Notifications">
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
        <span class="active">Student Reports</span>
      </div>

      <!-- TITLE ROW -->
      <div class="page-title-row">
        <div class="title-left">
          <div class="page-title-icon">
            <i class="fa-solid fa-users"></i>
          </div>
          <div class="page-title-text">
            <h1>Student Reports</h1>
            <p>Comprehensive reports on student enrollments, progress, performance, attendance, internships and placements.</p>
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

      <!-- HORIZONTAL CATEGORY SUB-TABS -->
      <div class="subtabs-bar">
        <a href="javascript:void(0)" class="subtab-btn active">
          <i class="fa-solid fa-chart-simple"></i>
          <span>Overview</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Student Progress analytics view')" class="subtab-btn">
          <i class="fa-solid fa-chart-line"></i>
          <span>Progress</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Student Attendance Register')" class="subtab-btn">
          <i class="fa-regular fa-clipboard"></i>
          <span>Attendance</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Student Assessments & Quiz reports')" class="subtab-btn">
          <i class="fa-regular fa-square-check"></i>
          <span>Assessments</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Project Submissions overview')" class="subtab-btn">
          <i class="fa-regular fa-folder"></i>
          <span>Projects</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Internship Progress & Feedback')" class="subtab-btn">
          <i class="fa-solid fa-briefcase"></i>
          <span>Internship</span>
        </a>
        <a href="javascript:void(0)" onclick="showToast('Placement Readiness & Status')" class="subtab-btn">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>Placement</span>
        </a>
        <a href="javascript:void(0)" onclick="openExportModal()" class="subtab-btn">
          <i class="fa-solid fa-sliders"></i>
          <span>Custom Report</span>
        </a>
      </div>

      <!-- ROW 1: 6 KPI STATS CARDS -->
      <div class="kpi-grid-6">
        <!-- 1. Total Students -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #F5F3FF; color: #8B5CF6;">
            <i class="fa-solid fa-users"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiTotalStudents">3,248</div>
            <div class="kpi-label">Total Students</div>
            <div class="kpi-badge badge-green" id="kpiTotalStudentsGrowth"><i class="fa-solid fa-arrow-up"></i> +18%</div>
          </div>
        </div>

        <!-- 2. Active Students -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #EFF6FF; color: #2563EB;">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiActiveStudents">2,862</div>
            <div class="kpi-label">Active Students</div>
            <div class="kpi-badge badge-green" id="kpiActiveStudentsGrowth"><i class="fa-solid fa-arrow-up"></i> +20%</div>
          </div>
        </div>

        <!-- 3. On Track -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #ECFDF5; color: #10B981;">
            <i class="fa-regular fa-circle-check"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiOnTrack">2,436</div>
            <div class="kpi-label">On Track</div>
            <div class="kpi-badge badge-green" id="kpiOnTrackPct">75%</div>
          </div>
        </div>

        <!-- 4. Need Attention -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FFFBEB; color: #F59E0B;">
            <i class="fa-solid fa-triangle-exclamation"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiNeedAttention">512</div>
            <div class="kpi-label">Need Attention</div>
            <div class="kpi-badge badge-amber" id="kpiNeedAttentionPct">16%</div>
          </div>
        </div>

        <!-- 5. Completed -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #EFF6FF; color: #2563EB;">
            <i class="fa-solid fa-flag-checkered"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiCompleted">1,846</div>
            <div class="kpi-label">Completed</div>
            <div class="kpi-badge badge-blue" id="kpiCompletedPct">57%</div>
          </div>
        </div>

        <!-- 6. Placed -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FFF7ED; color: #F97316;">
            <i class="fa-solid fa-briefcase"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-value" id="kpiPlaced">589</div>
            <div class="kpi-label">Placed</div>
            <div class="kpi-badge badge-green" id="kpiPlacedPct">70%</div>
          </div>
        </div>
      </div>

      <!-- ROW 2: 3 ANALYTICS VISUAL CARDS -->
      <div class="visual-charts-row">
        <!-- 1. Student Status Distribution -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-users card-title-icon"></i>
              <h3>Student Status Distribution</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-chart-box">
              <canvas id="studentStatusDonutChart"></canvas>
              <div class="donut-center-info">
                <div class="big-num" id="donutTotalStudents">3,248</div>
                <div class="sub-txt">Students</div>
              </div>
            </div>

            <div class="donut-legend-list" id="statusLegendList">
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #10B981;"></span>On Track</div>
                <div class="legend-right">2,436 (75%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #F59E0B;"></span>Need Attention</div>
                <div class="legend-right">512 (16%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #EF4444;"></span>At Risk</div>
                <div class="legend-right">184 (6%)</div>
              </div>
              <div class="legend-item">
                <div class="legend-left"><span class="legend-dot" style="background: #94A3B8;"></span>Inactive</div>
                <div class="legend-right">116 (3%)</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 2. Course Progress (Avg.) -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-graduation-cap card-title-icon"></i>
              <h3>Course Progress (Avg.)</h3>
            </div>
          </div>

          <div class="bar-chart-box">
            <canvas id="courseProgressBarChart"></canvas>
          </div>
        </div>

        <!-- 3. Student Performance -->
        <div class="dashboard-card">
          <div class="card-header-row">
            <div class="card-title-wrap">
              <i class="fa-solid fa-chart-simple card-title-icon"></i>
              <h3>Student Performance</h3>
            </div>
          </div>

          <div class="line-chart-box">
            <div class="peak-tag" id="perfPeakTag">82%</div>
            <canvas id="studentPerformanceLineChart"></canvas>
          </div>
        </div>
      </div>

      <!-- ROW 3: SPLIT SECTION (STUDENT LIST & STUDENT SUMMARY) -->
      <div class="split-layout-grid">
        <!-- LEFT: Student List Table -->
        <div class="table-container-card">
          <div class="table-header-filter-bar">
            <div class="table-title-area">
              <i class="fa-solid fa-layer-group"></i>
              <h3>Student List (3,248)</h3>
            </div>

            <div class="table-controls">
              <div class="table-search-box">
                <i class="fa-solid fa-magnifying-glass"></i>
                <input type="text" id="studentTableSearch" placeholder="Search by name, email, course, status..." oninput="handleTableSearch(this.value)" />
              </div>

              <select class="filter-dropdown" id="courseFilter" onchange="filterStudentTable()">
                <option value="All">All Courses</option>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
              </select>

              <select class="filter-dropdown" id="statusFilter" onchange="filterStudentTable()">
                <option value="All">All Status</option>
                <option value="On Track">On Track</option>
                <option value="Need Attention">Need Attention</option>
                <option value="At Risk">At Risk</option>
              </select>

              <button class="btn-more-filters" onclick="showToast('Advanced Filters drawer opening')">
                <i class="fa-solid fa-sliders"></i>
                <span>More Filters</span>
              </button>
            </div>
          </div>

          <div class="table-wrap">
            <table class="students-data-table">
              <thead>
                <tr>
                  <th style="width: 28px;">#</th>
                  <th>Student Name</th>
                  <th>Course</th>
                  <th>Progress</th>
                  <th>Attendance</th>
                  <th>Assessment</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody id="studentsTableBody">
                <!-- Row 1: Ananya Kumar -->
                <tr class="clickable-row selected-row" onclick="selectStudent(0)">
                  <td>1</td>
                  <td>
                    <div class="student-cell">
                      <div class="student-avatar" style="background: #2563EB;">AK</div>
                      <div class="student-cell-name">Ananya Kumar</div>
                    </div>
                  </td>
                  <td><span class="course-badge badge-blue">Data Analytics</span></td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">92%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 92%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>96%</td>
                  <td>88%</td>
                  <td><span class="status-pill status-on-track">On Track</span></td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Profile" onclick="event.stopPropagation(); viewStudentProfile(0)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Student Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('Actions menu')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 2: Rahul Sharma -->
                <tr class="clickable-row" onclick="selectStudent(1)">
                  <td>2</td>
                  <td>
                    <div class="student-cell">
                      <div class="student-avatar" style="background: #8B5CF6;">RS</div>
                      <div class="student-cell-name">Rahul Sharma</div>
                    </div>
                  </td>
                  <td><span class="course-badge badge-cyan">Data Science</span></td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">78%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 78%; background: #2563EB;"></div></div>
                    </div>
                  </td>
                  <td>87%</td>
                  <td>82%</td>
                  <td><span class="status-pill status-on-track">On Track</span></td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Profile" onclick="event.stopPropagation(); viewStudentProfile(1)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Student Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('Actions menu')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 3: Priya Verma -->
                <tr class="clickable-row" onclick="selectStudent(2)">
                  <td>3</td>
                  <td>
                    <div class="student-cell">
                      <div class="student-avatar" style="background: #EC4899;">PV</div>
                      <div class="student-cell-name">Priya Verma</div>
                    </div>
                  </td>
                  <td><span class="course-badge badge-purple">Full Stack Developer</span></td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">64%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 64%; background: #F97316;"></div></div>
                    </div>
                  </td>
                  <td>76%</td>
                  <td>71%</td>
                  <td><span class="status-pill status-need-attention">Need Attention</span></td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Profile" onclick="event.stopPropagation(); viewStudentProfile(2)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Student Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('Actions menu')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 4: Vikram Kumar -->
                <tr class="clickable-row" onclick="selectStudent(3)">
                  <td>4</td>
                  <td>
                    <div class="student-cell">
                      <div class="student-avatar" style="background: #10B981;">VK</div>
                      <div class="student-cell-name">Vikram Kumar</div>
                    </div>
                  </td>
                  <td><span class="course-badge badge-yellow">Digital Marketing</span></td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">88%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 88%; background: #10B981;"></div></div>
                    </div>
                  </td>
                  <td>92%</td>
                  <td>85%</td>
                  <td><span class="status-pill status-on-track">On Track</span></td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Profile" onclick="event.stopPropagation(); viewStudentProfile(3)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Student Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('Actions menu')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>

                <!-- Row 5: Sneha Murthy -->
                <tr class="clickable-row" onclick="selectStudent(4)">
                  <td>5</td>
                  <td>
                    <div class="student-cell">
                      <div class="student-avatar" style="background: #06B6D4;">SM</div>
                      <div class="student-cell-name">Sneha Murthy</div>
                    </div>
                  </td>
                  <td><span class="course-badge badge-pink">Python Full Stack</span></td>
                  <td>
                    <div class="progress-cell">
                      <span class="progress-num">58%</span>
                      <div class="progress-track"><div class="progress-fill" style="width: 58%; background: #F97316;"></div></div>
                    </div>
                  </td>
                  <td>70%</td>
                  <td>68%</td>
                  <td><span class="status-pill status-at-risk">At Risk</span></td>
                  <td>
                    <div class="actions-cell">
                      <button class="action-icon-btn" title="View Profile" onclick="event.stopPropagation(); viewStudentProfile(4)"><i class="fa-regular fa-eye"></i></button>
                      <button class="action-icon-btn" title="Analytics" onclick="event.stopPropagation(); showToast('Student Analytics loaded')"><i class="fa-solid fa-chart-column"></i></button>
                      <button class="action-icon-btn" title="More" onclick="event.stopPropagation(); showToast('Actions menu')"><i class="fa-solid fa-ellipsis"></i></button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="pagination-bar">
            <div class="pagination-info">Showing 1 to 5 of 3,248 students</div>
            <div class="pagination-pages">
              <button class="page-btn" onclick="showToast('Previous page')"><i class="fa-solid fa-chevron-left" style="font-size: 10px;"></i></button>
              <button class="page-btn active">1</button>
              <button class="page-btn" onclick="showToast('Page 2')">2</button>
              <button class="page-btn" onclick="showToast('Page 3')">3</button>
              <button class="page-btn" onclick="showToast('Page 4')">4</button>
              <button class="page-btn" onclick="showToast('Page 5')">5</button>
              <span style="font-size: 12px; color: var(--text-muted); margin: 0 4px;">...</span>
              <button class="page-btn" onclick="showToast('Page 650')">650</button>
              <button class="page-btn" onclick="showToast('Next page')"><i class="fa-solid fa-chevron-right" style="font-size: 10px;"></i></button>
            </div>
          </div>
        </div>

        <!-- RIGHT: Student Summary Panel -->
        <div class="summary-card">
          <div class="summary-title-wrap">
            <i class="fa-regular fa-user"></i>
            <h3>Student Summary</h3>
          </div>

          <div class="summary-profile-header">
            <div class="summary-profile-left">
              <div class="summary-avatar-big" id="summaryAvatar">AK</div>
              <div class="summary-name-box">
                <h4 id="summaryName">Ananya Kumar</h4>
                <span id="summaryId">EDU-ST-1024</span>
              </div>
            </div>
            <span class="status-pill status-on-track" id="summaryStatus">On Track</span>
          </div>

          <div class="summary-meta-list">
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-graduation-cap"></i> Course :</span>
              <span class="meta-val" id="summaryCourse">Data Analytics</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-calendar"></i> Enrolled On :</span>
              <span class="meta-val" id="summaryEnrolledOn">Jun 10, 2026</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-flag"></i> Progress :</span>
              <div class="meta-val">
                <span id="summaryProgressText" style="min-width: 32px;">92%</span>
                <div class="progress-track" style="flex: 1; max-width: 90px; height: 6px;">
                  <div class="progress-fill" id="summaryProgressBar" style="width: 92%; background: #10B981;"></div>
                </div>
              </div>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-calendar-check"></i> Attendance :</span>
              <span class="meta-val" id="summaryAttendance">96%</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-file-lines"></i> Assessment Avg. :</span>
              <span class="meta-val" id="summaryAssessment">88%</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-regular fa-folder"></i> Projects :</span>
              <span class="meta-val" id="summaryProjects">2 / 2 Completed</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-briefcase"></i> Internship :</span>
              <span class="meta-val" id="summaryInternship" style="color: #2563EB;">In Progress (Day 92 / 181)</span>
            </div>
            <div class="summary-meta-item">
              <span class="meta-lbl"><i class="fa-solid fa-award"></i> Placement :</span>
              <span class="meta-val" id="summaryPlacement"><span class="status-pill status-on-track" style="padding: 2px 8px; font-size: 11px;">Eligible</span></span>
            </div>
          </div>

          <button class="btn-view-detailed" onclick="openDetailedReportModal()">
            <i class="fa-solid fa-arrow-up-right-from-square"></i>
            <span>View Detailed Report</span>
          </button>
        </div>
      </div>

    </div>
  </main>

  <!-- EXPORT MODAL -->
  <div class="modal-backdrop" id="exportModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3><i class="fa-solid fa-file-export" style="color: var(--primary); margin-right: 8px;"></i>Export Student Reports</h3>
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
          <label style="font-size: 13px; font-weight: 700; color: #334155; display: block; margin-bottom: 6px;">Filter By Status</label>
          <select class="filter-dropdown" style="width: 100%;">
            <option>All Students (3,248)</option>
            <option>On Track Only (2,436)</option>
            <option>Need Attention Only (512)</option>
            <option>At Risk Only (184)</option>
          </select>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeExportModal()">Cancel</button>
        <button class="btn-primary" onclick="triggerReportDownload()"><i class="fa-solid fa-download" style="margin-right: 6px;"></i>Download Report</button>
      </div>
    </div>
  </div>

  <!-- DETAILED STUDENT MODAL -->
  <div class="modal-backdrop" id="detailedStudentModal">
    <div class="modal-card" style="width: 620px;">
      <div class="modal-header">
        <h3 id="modalStudentTitle"><i class="fa-solid fa-user-graduate" style="color: var(--primary); margin-right: 8px;"></i>Student Performance Dossier</h3>
        <button class="modal-close-btn" onclick="closeDetailedModal()"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body" id="modalStudentBody">
        <!-- Rendered dynamically -->
      </div>
      <div class="modal-footer">
        <button class="btn-secondary" onclick="closeDetailedModal()">Close</button>
        <button class="btn-primary" onclick="showToast('Exporting student PDF profile...')"><i class="fa-solid fa-print" style="margin-right: 6px;"></i>Print Profile</button>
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
    let statusChartInstance = null;
    let progressBarChartInstance = null;
    let perfLineChartInstance = null;

    // Active student dataset
    let studentsDataset = [
      {
        order: 1,
        studentId: 'EDU-ST-1024',
        studentName: 'Ananya Kumar',
        email: 'ananya.kumar@gmail.com',
        avatarInitials: 'AK',
        avatarBg: '#2563EB',
        course: 'Data Analytics',
        courseBadge: 'badge-blue',
        progress: 92,
        progressColor: '#10B981',
        attendance: 96,
        assessment: 88,
        status: 'On Track',
        statusClass: 'status-on-track',
        enrolledOn: 'Jun 10, 2026',
        projects: '2 / 2 Completed',
        internship: 'In Progress (Day 92 / 181)',
        placement: 'Eligible'
      },
      {
        order: 2,
        studentId: 'EDU-ST-1025',
        studentName: 'Rahul Sharma',
        email: 'rahul.sharma@gmail.com',
        avatarInitials: 'RS',
        avatarBg: '#8B5CF6',
        course: 'Data Science',
        courseBadge: 'badge-cyan',
        progress: 78,
        progressColor: '#2563EB',
        attendance: 87,
        assessment: 82,
        status: 'On Track',
        statusClass: 'status-on-track',
        enrolledOn: 'Jun 14, 2026',
        projects: '2 / 2 Completed',
        internship: 'In Progress (Day 88 / 181)',
        placement: 'Eligible'
      },
      {
        order: 3,
        studentId: 'EDU-ST-1026',
        studentName: 'Priya Verma',
        email: 'priya.verma@gmail.com',
        avatarInitials: 'PV',
        avatarBg: '#EC4899',
        course: 'Full Stack Developer',
        courseBadge: 'badge-purple',
        progress: 64,
        progressColor: '#F97316',
        attendance: 76,
        assessment: 71,
        status: 'Need Attention',
        statusClass: 'status-need-attention',
        enrolledOn: 'Jun 18, 2026',
        projects: '1 / 2 Completed',
        internship: 'Review Pending (Day 84 / 181)',
        placement: 'Pending Evaluation'
      },
      {
        order: 4,
        studentId: 'EDU-ST-1027',
        studentName: 'Vikram Kumar',
        email: 'vikram.kumar@gmail.com',
        avatarInitials: 'VK',
        avatarBg: '#10B981',
        course: 'Digital Marketing',
        courseBadge: 'badge-yellow',
        progress: 88,
        progressColor: '#10B981',
        attendance: 92,
        assessment: 85,
        status: 'On Track',
        statusClass: 'status-on-track',
        enrolledOn: 'Jun 22, 2026',
        projects: '2 / 2 Completed',
        internship: 'In Progress (Day 80 / 181)',
        placement: 'Eligible'
      },
      {
        order: 5,
        studentId: 'EDU-ST-1028',
        studentName: 'Sneha Murthy',
        email: 'sneha.murthy@gmail.com',
        avatarInitials: 'SM',
        avatarBg: '#06B6D4',
        course: 'Python Full Stack',
        courseBadge: 'badge-pink',
        progress: 58,
        progressColor: '#F97316',
        attendance: 70,
        assessment: 68,
        status: 'At Risk',
        statusClass: 'status-at-risk',
        enrolledOn: 'Jun 26, 2026',
        projects: '0 / 2 Completed',
        internship: 'Action Required (Day 76 / 181)',
        placement: 'Not Ready'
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
      showToast('Compiling student reports... Download starting');
      setTimeout(() => {
        showToast('Report downloaded: Edurup_Student_Reports.pdf');
      }, 1500);
    }

    function openDetailedReportModal() {
      const student = studentsDataset[currentSelectedIndex] || studentsDataset[0];
      const title = document.getElementById('modalStudentTitle');
      const body = document.getElementById('modalStudentBody');
      if (title && body) {
        title.innerHTML = `<i class="fa-solid fa-user-graduate" style="color: var(--primary); margin-right: 8px;"></i>${student.studentName} (${student.studentId})`;
        body.innerHTML = `
          <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid var(--border-light);">
            <div style="width: 52px; height: 52px; border-radius: 50%; background: ${student.avatarBg}; color: #fff; font-size: 18px; font-weight: 800; display: flex; align-items: center; justify-content: center;">
              ${student.avatarInitials}
            </div>
            <div>
              <h4 style="font-size: 16px; font-weight: 800; color: #0F172A;">${student.studentName}</h4>
              <p style="font-size: 12px; color: #64748B;">${student.email} • Enrolled ${student.enrolledOn}</p>
            </div>
            <span class="status-pill ${student.statusClass}" style="margin-left: auto;">${student.status}</span>
          </div>

          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 20px;">
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Course Progress</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${student.progress}%</div>
            </div>
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Attendance Rate</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${student.attendance}%</div>
            </div>
            <div style="background: #F8FAFC; padding: 12px; border-radius: 8px; border: 1px solid #E2E8F0; text-align: center;">
              <div style="font-size: 11px; color: #64748B; font-weight: 600;">Assessment Avg.</div>
              <div style="font-size: 18px; font-weight: 800; color: #0F172A; margin-top: 4px;">${student.assessment}%</div>
            </div>
          </div>

          <div style="display: flex; flex-direction: column; gap: 10px; font-size: 13px;">
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Enrolled Program:</span>
              <span style="font-weight: 700; color: #0F172A;">${student.course}</span>
            </div>
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Projects Milestone:</span>
              <span style="font-weight: 700; color: #0F172A;">${student.projects}</span>
            </div>
            <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #F1F5F9; padding-bottom: 8px;">
              <span style="color: #64748B; font-weight: 600;">Internship Tracker:</span>
              <span style="font-weight: 700; color: #2563EB;">${student.internship}</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
              <span style="color: #64748B; font-weight: 600;">Placement Drive Status:</span>
              <span style="font-weight: 700; color: #10B981;">${student.placement}</span>
            </div>
          </div>
        `;
      }
      const modal = document.getElementById('detailedStudentModal');
      if (modal) modal.classList.add('open');
    }

    function closeDetailedModal() {
      const modal = document.getElementById('detailedStudentModal');
      if (modal) modal.classList.remove('open');
    }

    // Select student row & update right summary panel
    function selectStudent(index) {
      currentSelectedIndex = index;
      const rows = document.querySelectorAll('#studentsTableBody tr');
      rows.forEach((r, idx) => {
        if (idx === index) {
          r.classList.add('selected-row');
        } else {
          r.classList.remove('selected-row');
        }
      });

      const s = studentsDataset[index];
      if (!s) return;

      document.getElementById('summaryAvatar').textContent = s.avatarInitials;
      document.getElementById('summaryAvatar').style.background = s.avatarBg;
      document.getElementById('summaryName').textContent = s.studentName;
      document.getElementById('summaryId').textContent = s.studentId;
      document.getElementById('summaryStatus').textContent = s.status;
      document.getElementById('summaryStatus').className = 'status-pill ' + s.statusClass;
      document.getElementById('summaryCourse').textContent = s.course;
      document.getElementById('summaryEnrolledOn').textContent = s.enrolledOn;
      document.getElementById('summaryProgressText').textContent = s.progress + '%';
      document.getElementById('summaryProgressBar').style.width = s.progress + '%';
      document.getElementById('summaryProgressBar').style.background = s.progressColor;
      document.getElementById('summaryAttendance').textContent = s.attendance + '%';
      document.getElementById('summaryAssessment').textContent = s.assessment + '%';
      document.getElementById('summaryProjects').textContent = s.projects;
      document.getElementById('summaryInternship').textContent = s.internship;
      document.getElementById('summaryPlacement').innerHTML = `<span class="status-pill ${s.statusClass}" style="padding: 2px 8px; font-size: 11px;">${s.placement}</span>`;
    }

    function viewStudentProfile(index) {
      selectStudent(index);
      openDetailedReportModal();
    }

    // 1. Initialize Status Donut Chart
    function initStatusDonutChart(data) {
      const ctx = document.getElementById('studentStatusDonutChart');
      if (!ctx) return;
      if (statusChartInstance) statusChartInstance.destroy();

      const counts = data ? [data.onTrack.count, data.needAttention.count, data.atRisk.count, data.inactive.count] : [2436, 512, 184, 116];
      const colors = ['#10B981', '#F59E0B', '#EF4444', '#94A3B8'];

      statusChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['On Track', 'Need Attention', 'At Risk', 'Inactive'],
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

    // 2. Initialize Course Progress Bar Chart
    function initCourseProgressBarChart(courses) {
      const ctx = document.getElementById('courseProgressBarChart');
      if (!ctx) return;
      if (progressBarChartInstance) progressBarChartInstance.destroy();

      const labels = courses ? courses.map(c => c.code) : ['DA', 'DS', 'FSD', 'DM'];
      const values = courses ? courses.map(c => c.percentage) : [78, 76, 74, 77];
      const colors = courses ? courses.map(c => c.color) : ['#2563EB', '#8B5CF6', '#10B981', '#F97316'];

      // Custom plugin to draw top percentage labels
      const topLabelPlugin = {
        id: 'topLabelPlugin',
        afterDatasetsDraw(chart) {
          const { ctx, data } = chart;
          chart.getDatasetMeta(0).data.forEach((bar, index) => {
            const val = data.datasets[0].data[index];
            ctx.save();
            ctx.fillStyle = '#0F172A';
            ctx.font = 'bold 11px Plus Jakarta Sans, sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(val + '%', bar.x, bar.y - 6);
            ctx.restore();
          });
        }
      };

      progressBarChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: labels,
          datasets: [{
            data: values,
            backgroundColor: colors,
            borderRadius: 6,
            barPercentage: 0.65
          }]
        },
        plugins: [topLabelPlugin],
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: '#0F172A',
              padding: 8,
              cornerRadius: 8,
              callbacks: {
                label: function(ctx) {
                  return ctx.label + ' Average Progress: ' + ctx.parsed.y + '%';
                }
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              ticks: { color: '#64748B', font: { size: 11, weight: '700' } }
            },
            y: {
              min: 0,
              max: 100,
              ticks: {
                stepSize: 20,
                callback: function(v) { return v + '%'; },
                color: '#64748B',
                font: { size: 10, weight: '600' }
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

    // 3. Initialize Student Performance Line Chart
    function initPerformanceLineChart(perfData) {
      const ctx = document.getElementById('studentPerformanceLineChart');
      if (!ctx) return;
      if (perfLineChartInstance) perfLineChartInstance.destroy();

      const labels = perfData ? perfData.labels : ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'];
      const values = perfData ? perfData.values : [35, 55, 60, 68, 72, 82];

      const gradient = ctx.getContext('2d').createLinearGradient(0, 0, 0, 180);
      gradient.addColorStop(0, 'rgba(139, 92, 246, 0.22)');
      gradient.addColorStop(1, 'rgba(139, 92, 246, 0.00)');

      perfLineChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
          labels: labels,
          datasets: [{
            label: 'Average Score',
            data: values,
            borderColor: '#8B5CF6',
            borderWidth: 3,
            backgroundColor: gradient,
            fill: true,
            tension: 0.35,
            pointBackgroundColor: '#8B5CF6',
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
                  return 'Performance: ' + ctx.parsed.y + '%';
                }
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              ticks: { color: '#64748B', font: { size: 10, weight: '600' } }
            },
            y: {
              min: 0,
              max: 100,
              ticks: {
                stepSize: 20,
                callback: function(v) { return v + '%'; },
                color: '#64748B',
                font: { size: 10, weight: '600' }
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

    // Filter Table Search & Dropdowns
    function filterStudentTable() {
      const search = document.getElementById('studentTableSearch').value.toLowerCase();
      const course = document.getElementById('courseFilter').value;
      const status = document.getElementById('statusFilter').value;

      const rows = document.querySelectorAll('#studentsTableBody tr');
      rows.forEach((r, idx) => {
        const s = studentsDataset[idx];
        if (!s) return;
        const matchesSearch = !search || s.studentName.toLowerCase().includes(search) || s.email.toLowerCase().includes(search) || s.studentId.toLowerCase().includes(search);
        const matchesCourse = (course === 'All') || s.course.toLowerCase().includes(course.toLowerCase());
        const matchesStatus = (status === 'All') || s.status.toLowerCase() === status.toLowerCase();

        if (matchesSearch && matchesCourse && matchesStatus) {
          r.style.display = '';
        } else {
          r.style.display = 'none';
        }
      });
    }

    function handleTableSearch(val) {
      filterStudentTable();
    }

    function handleDateRangeChange(range) {
      showToast('Filtered student reports for: ' + range);
      if (range === '30days') {
        initPerformanceLineChart({ labels: ['W1', 'W2', 'W3', 'W4'], values: [72, 75, 78, 82] });
        document.getElementById('perfPeakTag').textContent = '82%';
      } else if (range === '3months') {
        initPerformanceLineChart({ labels: ['Sep', 'Oct', 'Nov'], values: [68, 72, 82] });
        document.getElementById('perfPeakTag').textContent = '82%';
      } else {
        initPerformanceLineChart();
        document.getElementById('perfPeakTag').textContent = '82%';
      }
    }

    // Fetch dynamic dataset from backend
    async function loadStudentReportsData() {
      try {
        const res = await fetch('/api/admin/reports/students');
        const json = await res.json();
        if (json && json.success) {
          if (json.kpis) {
            document.getElementById('kpiTotalStudents').textContent = Number(json.kpis.totalStudents).toLocaleString();
            document.getElementById('kpiTotalStudentsGrowth').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${json.kpis.totalGrowth}`;
            document.getElementById('kpiActiveStudents').textContent = Number(json.kpis.activeStudents).toLocaleString();
            document.getElementById('kpiActiveStudentsGrowth').innerHTML = `<i class="fa-solid fa-arrow-up"></i> ${json.kpis.activeGrowth}`;
            document.getElementById('kpiOnTrack').textContent = Number(json.kpis.onTrack).toLocaleString();
            document.getElementById('kpiOnTrackPct').textContent = json.kpis.onTrackPct;
            document.getElementById('kpiNeedAttention').textContent = Number(json.kpis.needAttention).toLocaleString();
            document.getElementById('kpiNeedAttentionPct').textContent = json.kpis.needAttentionPct;
            document.getElementById('kpiCompleted').textContent = Number(json.kpis.completed).toLocaleString();
            document.getElementById('kpiCompletedPct').textContent = json.kpis.completedPct;
            document.getElementById('kpiPlaced').textContent = Number(json.kpis.placed).toLocaleString();
            document.getElementById('kpiPlacedPct').textContent = json.kpis.placedPct;
          }

          if (json.statusDistribution) {
            initStatusDonutChart(json.statusDistribution);
            document.getElementById('donutTotalStudents').textContent = Number(json.statusDistribution.total).toLocaleString();
          } else {
            initStatusDonutChart();
          }

          if (json.courseProgress) {
            initCourseProgressBarChart(json.courseProgress);
          } else {
            initCourseProgressBarChart();
          }

          if (json.performanceTrend) {
            initPerformanceLineChart(json.performanceTrend);
            document.getElementById('perfPeakTag').textContent = json.performanceTrend.peakValue + '%';
          } else {
            initPerformanceLineChart();
          }

          if (json.students && json.students.length > 0) {
            studentsDataset = json.students;
            selectStudent(0);
          }
        } else {
          initStatusDonutChart();
          initCourseProgressBarChart();
          initPerformanceLineChart();
        }
      } catch (e) {
        console.warn('Using offline dataset fallback for student reports:', e);
        initStatusDonutChart();
        initCourseProgressBarChart();
        initPerformanceLineChart();
      }
    }

    document.addEventListener('DOMContentLoaded', () => {
      loadStudentReportsData();
    });
  </script>
</body>
</html>
"""

with open('admin-student-reports.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ admin-student-reports.html created successfully!")
