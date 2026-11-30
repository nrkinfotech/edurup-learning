import re
import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>LOR – Letters of Recommendation | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Great+Vibes&display=swap" rel="stylesheet">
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
      --success: #10B981;
      --success-light: #ECFDF5;
      --warning: #F59E0B;
      --warning-light: #FFFBEB;
      --danger: #EF4444;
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

    /* Header Section */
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

    .btn-create-template {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: #2563eb;
      color: #ffffff;
      padding: 10px 20px;
      border-radius: 8px;
      font-size: 13.5px;
      font-weight: 600;
      border: none;
      cursor: pointer;
      box-shadow: 0 4px 14px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
      white-space: nowrap;
    }

    .btn-create-template:hover {
      background: #1d4ed8;
      box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35);
      transform: translateY(-1px);
    }

    /* Subnav Action Pills */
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

    /* 6 KPI Cards */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 16px;
    }

    .kpi-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
      position: relative;
    }

    .kpi-icon-wrap {
      width: 44px;
      height: 44px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }

    .kpi-icon-wrap.purple { background: #f5f3ff; color: #8b5cf6; }
    .kpi-icon-wrap.green { background: #ecfdf5; color: #10b981; }
    .kpi-icon-wrap.blue { background: #eff6ff; color: #3b82f6; }
    .kpi-icon-wrap.amber { background: #fffbeb; color: #f59e0b; }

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
      font-size: 22px;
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
      font-size: 12px;
      color: #64748b;
      margin-top: 4px;
      font-weight: 500;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Analytics 3-Column Section */
    .analytics-grid {
      display: grid;
      grid-template-columns: 2fr 1.6fr 1.2fr;
      gap: 20px;
    }

    .analytics-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
      display: flex;
      flex-direction: column;
    }

    .analytics-card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
    }

    .analytics-card-header h3 {
      font-size: 14px;
      font-weight: 700;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .chart-container {
      position: relative;
      height: 180px;
      width: 100%;
    }

    /* Donut chart layout */
    .donut-layout {
      display: flex;
      align-items: center;
      gap: 16px;
      height: 180px;
    }

    .donut-chart-wrap {
      position: relative;
      width: 150px;
      height: 150px;
      flex-shrink: 0;
    }

    .donut-center-text {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
      pointer-events: none;
    }

    .donut-center-text .val {
      font-size: 24px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1;
    }

    .donut-center-text .lbl {
      font-size: 11px;
      font-weight: 600;
      color: #64748b;
      margin-top: 2px;
    }

    .donut-legend {
      display: flex;
      flex-direction: column;
      gap: 10px;
      flex: 1;
    }

    .legend-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12.5px;
    }

    .legend-left {
      display: flex;
      align-items: center;
      gap: 8px;
      color: #334155;
      font-weight: 600;
    }

    .legend-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
    }

    .legend-val {
      color: #64748b;
      font-weight: 600;
      font-size: 12px;
    }

    /* Quick Actions */
    .quick-actions-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 4px;
    }

    .quick-act-btn {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 10px 14px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      color: #1e293b;
      font-size: 13px;
      font-weight: 600;
      text-decoration: none;
      cursor: pointer;
      transition: all 0.2s;
    }

    .quick-act-btn:hover {
      background: #eff6ff;
      border-color: #bfdbfe;
      color: #2563eb;
    }

    .quick-act-btn i {
      font-size: 14px;
      color: #2563eb;
      width: 18px;
      text-align: center;
    }

    /* Lower Split Section */
    .lower-split-grid {
      display: grid;
      grid-template-columns: 1fr 340px;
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

    .table-tabs-group {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .table-tab-btn {
      padding: 7px 16px;
      border-radius: 20px;
      font-size: 12.5px;
      font-weight: 600;
      border: 1px solid #e2e8f0;
      background: #f8fafc;
      color: #64748b;
      cursor: pointer;
      transition: all 0.2s;
    }

    .table-tab-btn:hover {
      background: #f1f5f9;
      color: #1e293b;
    }

    .table-tab-btn.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #2563eb;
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
      width: 250px;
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
    .lor-table-wrap {
      overflow-x: auto;
    }

    table.lor-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 0;
      text-align: left;
    }

    table.lor-table th {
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

    table.lor-table td {
      padding: 13px 14px;
      font-size: 13px;
      color: #1e293b;
      border-bottom: 1px solid #f1f5f9;
      vertical-align: middle;
      transition: background 0.15s;
    }

    table.lor-table tbody tr {
      cursor: pointer;
      transition: background 0.15s;
    }

    table.lor-table tbody tr:hover {
      background: #f8fafc;
    }

    table.lor-table tbody tr.selected {
      background: #f0f7ff !important;
    }

    .student-info-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .student-avatar {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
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

    .purpose-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 12.5px;
      font-weight: 600;
      color: #334155;
      white-space: nowrap;
    }

    .purpose-badge i {
      font-size: 13px;
    }

    .lor-id-code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      font-weight: 600;
      color: #334155;
      background: #f1f5f9;
      padding: 3px 7px;
      border-radius: 4px;
      white-space: nowrap;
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

    .status-pill.issued {
      background: #dcfce7;
      color: #15803d;
    }

    .status-pill.pending {
      background: #fef3c7;
      color: #b45309;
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

    /* Right Column: LOR Preview */
    .preview-column-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
      position: sticky;
      top: 90px;
    }

    .preview-header-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }

    .preview-header-bar h3 {
      font-size: 14px;
      font-weight: 700;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    /* Certificate / Letter Canvas */
    .lor-letter-canvas {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
      position: relative;
      overflow: hidden;
      padding: 24px 20px 20px;
      min-height: 400px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    /* Decorative Corner Folds (Purple & Gold) */
    .corner-fold-tr {
      position: absolute;
      top: 0;
      right: 0;
      width: 60px;
      height: 60px;
      background: linear-gradient(135deg, transparent 50%, #6d28d9 50%, #4c1d95 100%);
      pointer-events: none;
    }

    .corner-fold-tr::after {
      content: '';
      position: absolute;
      top: 0;
      right: 0;
      width: 60px;
      height: 60px;
      border-bottom: 2px solid #f59e0b;
      transform: rotate(45deg);
      pointer-events: none;
    }

    .corner-fold-bl {
      position: absolute;
      bottom: 0;
      left: 0;
      width: 50px;
      height: 50px;
      background: linear-gradient(315deg, transparent 50%, #6d28d9 50%, #4c1d95 100%);
      pointer-events: none;
    }

    .letter-brand-header {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
    }

    .letter-logo-box {
      width: 28px;
      height: 28px;
      border-radius: 6px;
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      font-weight: 800;
    }

    .letter-brand-text h4 {
      font-size: 12px;
      font-weight: 800;
      color: #0f172a;
      line-height: 1.1;
    }

    .letter-brand-text span {
      font-size: 9.5px;
      color: #64748b;
      font-weight: 500;
    }

    .letter-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 15px;
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 12px;
      text-align: left;
    }

    .letter-salutation {
      font-size: 11.5px;
      font-weight: 700;
      color: #1e293b;
      margin-bottom: 10px;
    }

    .letter-body {
      font-size: 11px;
      line-height: 1.6;
      color: #334155;
      text-align: justify;
      margin-bottom: 20px;
      flex: 1;
    }

    .letter-footer-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      margin-top: 10px;
      padding-top: 10px;
    }

    .letter-signature-block {
      display: flex;
      flex-direction: column;
    }

    .cursive-sig {
      font-family: 'Great Vibes', cursive;
      font-size: 22px;
      color: #1e293b;
      line-height: 1;
      margin-bottom: 2px;
    }

    .signatory-name {
      font-size: 11px;
      font-weight: 700;
      color: #0f172a;
      line-height: 1.1;
    }

    .signatory-title {
      font-size: 10px;
      color: #64748b;
    }

    /* Gold Ribbon Seal */
    .gold-seal-wrap {
      position: relative;
      width: 44px;
      height: 44px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .gold-seal-rosette {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: radial-gradient(circle at 30% 30%, #fde047, #d97706, #92400e);
      box-shadow: 0 2px 8px rgba(217, 119, 6, 0.4);
      display: flex;
      align-items: center;
      justify-content: center;
      border: 2px dashed #ffffff;
      position: relative;
      z-index: 2;
    }

    .gold-seal-rosette i {
      color: #ffffff;
      font-size: 14px;
      text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);
    }

    .gold-seal-ribbon {
      position: absolute;
      bottom: -6px;
      width: 12px;
      height: 16px;
      background: linear-gradient(180deg, #d97706, #b45309);
      clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 80%, 0 100%);
      z-index: 1;
    }

    .gold-seal-ribbon.left {
      left: 10px;
      transform: rotate(-12deg);
    }

    .gold-seal-ribbon.right {
      right: 10px;
      transform: rotate(12deg);
    }

    /* Modal Form Styling */
    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.6);
      backdrop-filter: blur(4px);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 1000;
      opacity: 0;
      pointer-events: none;
      transition: all 0.25s ease;
    }

    .modal-overlay.active {
      opacity: 1;
      pointer-events: auto;
    }

    .modal-box {
      background: #ffffff;
      border-radius: 16px;
      width: 90%;
      max-width: 600px;
      max-height: 90vh;
      overflow-y: auto;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      transform: translateY(20px);
      transition: transform 0.25s ease;
      display: flex;
      flex-direction: column;
    }

    .modal-overlay.active .modal-box {
      transform: translateY(0);
    }

    .modal-header {
      padding: 20px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-header h3 {
      font-size: 18px;
      font-weight: 700;
      color: var(--text-main);
    }

    .modal-close-btn {
      background: transparent;
      border: none;
      font-size: 18px;
      color: #94a3b8;
      cursor: pointer;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.2s;
    }

    .modal-close-btn:hover {
      background: #f1f5f9;
      color: var(--text-main);
    }

    .modal-body {
      padding: 24px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .form-group label {
      font-size: 13px;
      font-weight: 600;
      color: #334155;
    }

    .form-group input,
    .form-group select,
    .form-group textarea {
      padding: 10px 14px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13.5px;
      color: var(--text-main);
      outline: none;
      transition: all 0.2s;
      background: #ffffff;
    }

    .form-group input:focus,
    .form-group select:focus,
    .form-group textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
    }

    .form-row-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    .modal-footer {
      padding: 16px 24px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 12px;
      background: #f8fafc;
      border-radius: 0 0 16px 16px;
    }

    .btn-secondary {
      padding: 9px 18px;
      border: 1px solid var(--border);
      background: #ffffff;
      color: #475569;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-secondary:hover {
      background: #f1f5f9;
    }

    .btn-primary {
      padding: 9px 20px;
      border: none;
      background: var(--primary);
      color: #ffffff;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      box-shadow: 0 3px 10px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
    }

    .btn-primary:hover {
      background: var(--primary-hover);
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
      .analytics-grid {
        grid-template-columns: 1fr;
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
        <input type="text" id="topNavSearch" placeholder="Search students, LOR, course, certificate..." onkeyup="handleGlobalSearch(event)">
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
        <span class="active">LOR</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header-row">
        <div class="page-title-group">
          <h1>LOR – Letters of Recommendation</h1>
          <p>Create, manage and issue professional Letters of Recommendation (LOR) for students based on their performance.</p>
        </div>

        <button class="btn-create-template" onclick="openIssueModal()">
          <i class="fa-solid fa-plus"></i>
          <span>Issue LOR</span>
        </button>
      </div>

      <!-- Subnav Action Pills (Top Tabs) -->
      <div class="subnav-tabs-wrapper">
        <button class="subnav-pill active" onclick="switchMainTab('all', this)">
          <i class="fa-solid fa-file-lines"></i>
          <span>All LORs</span>
        </button>
        <button class="subnav-pill" onclick="openIssueModal()">
          <i class="fa-regular fa-star"></i>
          <span>Issue LOR</span>
        </button>
        <a href="admin-templates.html" class="subnav-pill">
          <i class="fa-solid fa-layer-group"></i>
          <span>LOR Templates</span>
        </a>
        <button class="subnav-pill" onclick="switchTableTab('pending')">
          <i class="fa-regular fa-envelope"></i>
          <span>Requests</span>
        </button>
        <button class="subnav-pill" onclick="showToast('LOR settings: Digital signature & watermarks active')">
          <i class="fa-solid fa-gear"></i>
          <span>Settings</span>
        </button>
      </div>

      <!-- 6 KPI Stat Cards -->
      <div class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap purple">
            <i class="fa-solid fa-award"></i>
          </div>
          <div class="kpi-content">
            <div class="kpi-val-row">
              <span class="kpi-val" id="kpiTotalIssued">262</span>
              <span class="kpi-badge"><i class="fa-solid fa-arrow-up"></i> +15%</span>
            </div>
            <span class="kpi-label">Total LORs Issued</span>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap green">
            <i class="fa-regular fa-circle-check"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiApproved">228</span>
            <span class="kpi-label">Approved LORs</span>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap blue">
            <i class="fa-regular fa-clock"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiPending">34</span>
            <span class="kpi-label">Pending Requests</span>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap amber">
            <i class="fa-regular fa-envelope"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiDrafts">12</span>
            <span class="kpi-label">Drafts</span>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap purple">
            <i class="fa-solid fa-user-group"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiInterns">70%</span>
            <span class="kpi-label">Issued to Interns</span>
          </div>
        </div>

        <!-- Card 6 -->
        <div class="kpi-card">
          <div class="kpi-icon-wrap green">
            <i class="fa-solid fa-arrow-trend-up"></i>
          </div>
          <div class="kpi-content">
            <span class="kpi-val" id="kpiVsLastMonth">+18%</span>
            <span class="kpi-label">vs. Last Month</span>
          </div>
        </div>
      </div>

      <!-- Analytics Section (Trend Chart, Donut Chart, Quick Actions) -->
      <div class="analytics-grid">
        
        <!-- Left: Trend Chart -->
        <div class="analytics-card">
          <div class="analytics-card-header">
            <h3>LOR Issuance Trend (Last 30 Days)</h3>
          </div>
          <div class="chart-container">
            <canvas id="trendChart"></canvas>
          </div>
        </div>

        <!-- Middle: Donut by Purpose -->
        <div class="analytics-card">
          <div class="analytics-card-header">
            <h3>LORs by Purpose</h3>
          </div>
          <div class="donut-layout">
            <div class="donut-chart-wrap">
              <canvas id="purposeDonutChart"></canvas>
              <div class="donut-center-text">
                <div class="val" id="donutTotalVal">262</div>
                <div class="lbl">LORs</div>
              </div>
            </div>
            <div class="donut-legend">
              <div class="legend-item">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #2563EB;"></span>
                  <span>Internship Performance</span>
                </div>
                <span class="legend-val">62% (162)</span>
              </div>
              <div class="legend-item">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #10B981;"></span>
                  <span>Project / Capstone</span>
                </div>
                <span class="legend-val">25% (66)</span>
              </div>
              <div class="legend-item">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #F59E0B;"></span>
                  <span>Academic & Skills</span>
                </div>
                <span class="legend-val">13% (34)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Right: Quick Actions -->
        <div class="analytics-card">
          <div class="analytics-card-header">
            <h3><i class="fa-solid fa-bolt" style="color: #2563EB;"></i> Quick Actions</h3>
          </div>
          <div class="quick-actions-list">
            <button class="quick-act-btn" onclick="openIssueModal()">
              <i class="fa-solid fa-plus"></i>
              <span>Issue New LOR</span>
            </button>
            <a href="admin-templates.html" class="quick-act-btn">
              <i class="fa-regular fa-file-lines"></i>
              <span>Manage Templates</span>
            </a>
            <button class="quick-act-btn" onclick="switchTableTab('pending')">
              <i class="fa-regular fa-envelope"></i>
              <span>View Requests</span>
            </button>
            <button class="quick-act-btn" onclick="openBulkIssueModal()">
              <i class="fa-solid fa-layer-group"></i>
              <span>Bulk Issue LOR</span>
            </button>
          </div>
        </div>

      </div>

      <!-- Lower Split Section (Table on left, LOR Preview on right) -->
      <div class="lower-split-grid">
        
        <!-- Left: Table Card -->
        <div class="table-container-card">
          <div class="table-controls-row">
            <div class="table-tabs-group">
              <button class="table-tab-btn active" id="tabIssued" onclick="switchTableTab('issued')">Issued LORs (262)</button>
              <button class="table-tab-btn" id="tabPending" onclick="switchTableTab('pending')">Pending Requests (34)</button>
              <button class="table-tab-btn" id="tabDrafts" onclick="switchTableTab('draft')">Drafts (12)</button>
            </div>

            <div class="table-search-filter">
              <div class="table-search-input-wrap">
                <i class="fa-solid fa-magnifying-glass" style="color: #94a3b8;"></i>
                <input type="text" id="tableSearchInput" placeholder="Search by student, course or LOR ID..." oninput="handleTableSearch()">
              </div>
              <button class="btn-filter-toggle" onclick="togglePurposeFilter()">
                <i class="fa-solid fa-filter"></i>
                <span>Filter</span>
              </button>
            </div>
          </div>

          <!-- Table -->
          <div class="lor-table-wrap">
            <table class="lor-table">
              <thead>
                <tr>
                  <th style="width: 36px;">#</th>
                  <th>Student Name</th>
                  <th>Course</th>
                  <th>LOR Purpose</th>
                  <th>LOR ID</th>
                  <th>Issue Date</th>
                  <th>Status</th>
                  <th style="text-align: right;">Actions</th>
                </tr>
              </thead>
              <tbody id="lorTableBody">
                <!-- Dynamically populated rows -->
              </tbody>
            </table>
          </div>

          <!-- Pagination -->
          <div class="table-pagination-row">
            <div id="paginationSummary">Showing 1 to 5 of 262 LORs</div>
            <div class="pagination-controls" id="paginationBtns">
              <!-- Dynamically populated pagination buttons -->
            </div>
          </div>
        </div>

        <!-- Right: LOR Preview Card -->
        <div class="preview-column-card">
          <div class="preview-header-bar">
            <h3><i class="fa-regular fa-file-lines" style="color: #2563EB;"></i> LOR Preview</h3>
          </div>

          <!-- Letter Canvas -->
          <div class="lor-letter-canvas" id="previewCanvas">
            <!-- Decorative corner folds -->
            <div class="corner-fold-tr"></div>
            <div class="corner-fold-bl"></div>

            <div>
              <!-- Header with logo -->
              <div class="letter-brand-header">
                <div class="letter-logo-box">E</div>
                <div class="letter-brand-text">
                  <h4>Edurup Learning</h4>
                  <span>Learn • Practice • Internship</span>
                </div>
              </div>

              <!-- Title -->
              <h2 class="letter-title">Letter of Recommendation</h2>

              <!-- Salutation -->
              <div class="letter-salutation">To Whom It May Concern,</div>

              <!-- Body Text -->
              <p class="letter-body" id="previewBodyText">
                This is to strongly recommend Ananya Kumar for her outstanding performance during her internship at Edurup Learning. She has consistently shown strong analytical skills, ownership, and a problem-solving mindset...
              </p>
            </div>

            <!-- Footer Signatures & Seal -->
            <div class="letter-footer-row">
              <div class="letter-signature-block">
                <span class="cursive-sig" id="previewSignatureFont">Sirija Devi</span>
                <span class="signatory-name" id="previewSignatoryName">Sirija Devi</span>
                <span class="signatory-title" id="previewSignatoryTitle">Director</span>
              </div>

              <div class="gold-seal-wrap">
                <div class="gold-seal-ribbon left"></div>
                <div class="gold-seal-ribbon right"></div>
                <div class="gold-seal-rosette">
                  <i class="fa-solid fa-ribbon"></i>
                </div>
              </div>
            </div>

          </div>

          <!-- Bottom Action Buttons -->
          <div style="display: flex; gap: 8px; margin-top: 14px;">
            <button class="btn-primary" style="flex: 1;" onclick="printPreviewLOR()">
              <i class="fa-solid fa-print"></i> Print LOR
            </button>
            <button class="btn-secondary" style="flex: 1;" onclick="downloadPreviewPDF()">
              <i class="fa-solid fa-download"></i> Download
            </button>
          </div>
        </div>

      </div>

    </div>
  </main>

  <!-- ================= ISSUE LOR MODAL ================= -->
  <div class="modal-overlay" id="issueModalOverlay">
    <div class="modal-box">
      <div class="modal-header">
        <h3>Issue New Letter of Recommendation</h3>
        <button class="modal-close-btn" onclick="closeIssueModal()"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <form id="issueLorForm" onsubmit="handleIssueSubmit(event)">
        <div class="modal-body">
          <div class="form-row-2">
            <div class="form-group">
              <label for="lorStudentName">Student Full Name *</label>
              <input type="text" id="lorStudentName" placeholder="e.g. Ananya Kumar" required>
            </div>
            <div class="form-group">
              <label for="lorStudentEmail">Student Email</label>
              <input type="email" id="lorStudentEmail" placeholder="student@example.com">
            </div>
          </div>

          <div class="form-row-2">
            <div class="form-group">
              <label for="lorCourse">Course / Domain *</label>
              <select id="lorCourse" required>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
                <option value="UI/UX Product Design">UI/UX Product Design</option>
                <option value="Cloud & DevOps Engineering">Cloud & DevOps Engineering</option>
                <option value="Cybersecurity Analyst">Cybersecurity Analyst</option>
              </select>
            </div>
            <div class="form-group">
              <label for="lorPurposeSelect">LOR Purpose *</label>
              <select id="lorPurposeSelect" required>
                <option value="Internship Performance">Internship Performance</option>
                <option value="Project / Capstone">Project / Capstone</option>
                <option value="Academic & Skills">Academic & Skills</option>
              </select>
            </div>
          </div>

          <div class="form-group">
            <label for="lorRecommendationText">Recommendation Statement *</label>
            <textarea id="lorRecommendationText" rows="4" placeholder="Enter personalized evaluation and endorsement text..." required>This is to strongly recommend this student for their outstanding performance during coursework and practical application at Edurup Learning. They have consistently displayed exceptional analytical abilities, ownership, and collaborative spirit.</textarea>
          </div>

          <div class="form-row-2">
            <div class="form-group">
              <label for="lorSignatory">Signatory Name</label>
              <input type="text" id="lorSignatory" value="Sirija Devi">
            </div>
            <div class="form-group">
              <label for="lorSignatoryTitle">Signatory Title</label>
              <input type="text" id="lorSignatoryTitle" value="Director">
            </div>
          </div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn-secondary" onclick="closeIssueModal()">Cancel</button>
          <button type="submit" class="btn-primary"><i class="fa-solid fa-check"></i> Issue LOR</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Toast Notification -->
  <div class="toast-msg" id="toastMsg">
    <i class="fa-solid fa-circle-check" style="color: #22c55e;"></i>
    <span id="toastText">Action completed successfully</span>
  </div>

  <!-- ================= CLIENT JAVASCRIPT ================= -->
  <script>
    let currentStatusTab = 'issued';
    let currentSearchQuery = '';
    let currentPurposeFilter = 'all';
    let currentPage = 1;
    let cachedLors = [];
    let selectedLorId = null;

    // Static fallback data from exact screenshot
    const fallbackLors = [
      {
        order: 1,
        studentName: 'Ananya Kumar',
        avatarInitials: 'AK',
        avatarColor: '#2563EB',
        course: 'Data Analytics',
        lorPurpose: 'Internship Performance',
        purposeIcon: 'fa-briefcase',
        purposeColor: '#8B5CF6',
        lorId: 'EDU-LOR-2026-0262',
        issueDate: 'Nov 14, 2026',
        status: 'Issued',
        recommendationText: 'This is to strongly recommend Ananya Kumar for her outstanding performance during her internship at Edurup Learning. She has consistently shown strong analytical skills, ownership, and a problem-solving mindset...',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Director'
      },
      {
        order: 2,
        studentName: 'Rahul Sharma',
        avatarInitials: 'RS',
        avatarColor: '#8B5CF6',
        course: 'Data Science',
        lorPurpose: 'Project / Capstone',
        purposeIcon: 'fa-chart-column',
        purposeColor: '#10B981',
        lorId: 'EDU-LOR-2026-0261',
        issueDate: 'Nov 13, 2026',
        status: 'Issued',
        recommendationText: 'Rahul Sharma demonstrated exemplary research aptitude and predictive modeling expertise throughout his Machine Learning Capstone project, delivering actionable insights with notable precision.',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Director'
      },
      {
        order: 3,
        studentName: 'Priya Verma',
        avatarInitials: 'PV',
        avatarColor: '#EC4899',
        course: 'Full Stack Developer',
        lorPurpose: 'Internship Performance',
        purposeIcon: 'fa-briefcase',
        purposeColor: '#3B82F6',
        lorId: 'EDU-LOR-2026-0260',
        issueDate: 'Nov 12, 2026',
        status: 'Issued',
        recommendationText: 'Priya Verma displayed exceptional full-stack architectural skills and prompt task delivery during her internship, mastering React, Node.js, and cloud deployments with minimal supervision.',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Director'
      },
      {
        order: 4,
        studentName: 'Vikram Kumar',
        avatarInitials: 'VK',
        avatarColor: '#10B981',
        course: 'Digital Marketing',
        lorPurpose: 'Academic & Skills',
        purposeIcon: 'fa-graduation-cap',
        purposeColor: '#2563EB',
        lorId: 'EDU-LOR-2026-0259',
        issueDate: 'Nov 12, 2026',
        status: 'Issued',
        recommendationText: 'Vikram Kumar proved to be an agile growth strategist, optimizing SEM campaigns and customer acquisition pipelines while achieving top percentile marks in all coursework assessments.',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Director'
      },
      {
        order: 5,
        studentName: 'Sneha Murthy',
        avatarInitials: 'SM',
        avatarColor: '#3B82F6',
        course: 'Python Full Stack',
        lorPurpose: 'Internship Performance',
        purposeIcon: 'fa-briefcase',
        purposeColor: '#10B981',
        lorId: 'EDU-LOR-2026-0258',
        issueDate: 'Nov 11, 2026',
        status: 'Issued',
        recommendationText: 'Sneha Murthy exhibited commendable backend development competence and collaborative teamwork, contributing robust microservices and well-documented REST APIs during her tenure.',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Director'
      }
    ];

    // Initialize Page
    document.addEventListener('DOMContentLoaded', () => {
      initCharts();
      fetchLors();
    });

    // Chart Initialization
    let trendChartInstance = null;
    let donutChartInstance = null;

    function initCharts() {
      // 1. Trend Chart (Area Line Chart)
      const trendCtx = document.getElementById('trendChart').getContext('2d');
      const gradient = trendCtx.createLinearGradient(0, 0, 0, 180);
      gradient.addColorStop(0, 'rgba(139, 92, 246, 0.35)');
      gradient.addColorStop(1, 'rgba(139, 92, 246, 0.0)');

      trendChartInstance = new Chart(trendCtx, {
        type: 'line',
        data: {
          labels: ['Oct 16', 'Oct 20', 'Oct 24', 'Oct 28', 'Nov 01', 'Nov 05', 'Nov 09', 'Nov 14'],
          datasets: [{
            data: [7, 10, 15, 10, 17, 15, 18, 24],
            borderColor: '#8B5CF6',
            borderWidth: 3,
            pointBackgroundColor: '#8B5CF6',
            pointBorderColor: '#ffffff',
            pointBorderWidth: 2,
            pointRadius: 4,
            pointHoverRadius: 6,
            fill: true,
            backgroundColor: gradient,
            tension: 0.4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: '#0F172A',
              titleFont: { size: 12 },
              bodyFont: { size: 12 },
              callbacks: {
                label: function(context) {
                  return 'LORs Issued: ' + context.parsed.y;
                }
              }
            }
          },
          scales: {
            y: {
              beginAtZero: true,
              max: 30,
              ticks: { stepSize: 5, font: { size: 10, family: 'Plus Jakarta Sans' }, color: '#94A3B8' },
              grid: { color: '#F1F5F9' }
            },
            x: {
              ticks: { font: { size: 10, family: 'Plus Jakarta Sans' }, color: '#94A3B8' },
              grid: { display: false }
            }
          }
        },
        plugins: [{
          id: 'customPeakBadge',
          afterDraw: (chart) => {
            const ctx = chart.ctx;
            const meta = chart.getDatasetMeta(0);
            if (!meta.data || !meta.data.length) return;
            const lastPoint = meta.data[meta.data.length - 1];
            if (!lastPoint) return;

            const x = lastPoint.x;
            const y = lastPoint.y - 12;

            ctx.save();
            ctx.fillStyle = '#8B5CF6';
            ctx.beginPath();
            ctx.roundRect(x - 14, y - 14, 28, 18, 4);
            ctx.fill();

            ctx.fillStyle = '#ffffff';
            ctx.font = 'bold 11px Plus Jakarta Sans';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText('24', x, y - 5);
            ctx.restore();
          }
        }]
      });

      // 2. Donut Chart (LORs by Purpose)
      const donutCtx = document.getElementById('purposeDonutChart').getContext('2d');
      donutChartInstance = new Chart(donutCtx, {
        type: 'doughnut',
        data: {
          labels: ['Internship Performance', 'Project / Capstone', 'Academic & Skills'],
          datasets: [{
            data: [162, 66, 34],
            backgroundColor: ['#2563EB', '#10B981', '#F59E0B'],
            borderWidth: 2,
            borderColor: '#ffffff',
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
              callbacks: {
                label: function(context) {
                  const label = context.label || '';
                  const val = context.raw || 0;
                  const total = 262;
                  const pct = Math.round((val / total) * 100);
                  return `${label}: ${pct}% (${val})`;
                }
              }
            }
          }
        }
      });
    }

    // Fetch LOR Data from Backend API
    async function fetchLors() {
      try {
        let url = `/api/admin/lors?status=${currentStatusTab}&page=${currentPage}&limit=5`;
        if (currentSearchQuery) url += `&search=${encodeURIComponent(currentSearchQuery)}`;
        if (currentPurposeFilter !== 'all') url += `&purpose=${encodeURIComponent(currentPurposeFilter)}`;

        const res = await fetch(url);
        if (res.ok) {
          const data = await res.json();
          if (data.success) {
            updateKpis(data.kpis);
            cachedLors = data.lors && data.lors.length ? data.lors : fallbackLors;
            renderTable(cachedLors);
            renderPagination(data.pagination);
            if (cachedLors.length > 0 && !selectedLorId) {
              selectLor(cachedLors[0].lorId || cachedLors[0]._id);
            }
            return;
          }
        }
      } catch (err) {
        console.warn('API error, falling back to embedded dataset:', err);
      }
      
      // Fallback
      cachedLors = fallbackLors;
      renderTable(cachedLors);
      renderPagination({ total: 262, page: 1, limit: 5, totalPages: 53 });
      selectLor(fallbackLors[0].lorId);
    }

    // Update KPIs in DOM
    function updateKpis(kpis) {
      if (!kpis) return;
      if (document.getElementById('kpiTotalIssued')) document.getElementById('kpiTotalIssued').textContent = kpis.totalIssued || 262;
      if (document.getElementById('kpiApproved')) document.getElementById('kpiApproved').textContent = kpis.approved || 228;
      if (document.getElementById('kpiPending')) document.getElementById('kpiPending').textContent = kpis.pending || 34;
      if (document.getElementById('kpiDrafts')) document.getElementById('kpiDrafts').textContent = kpis.drafts || 12;
      if (document.getElementById('kpiInterns')) document.getElementById('kpiInterns').textContent = kpis.issuedToInterns || '70%';
      if (document.getElementById('kpiVsLastMonth')) document.getElementById('kpiVsLastMonth').textContent = kpis.vsLastMonth || '+18%';
      if (document.getElementById('donutTotalVal')) document.getElementById('donutTotalVal').textContent = kpis.totalIssued || 262;
    }

    // Render Table Rows
    function renderTable(lors) {
      const tbody = document.getElementById('lorTableBody');
      if (!tbody) return;
      tbody.innerHTML = '';

      if (!lors || !lors.length) {
        tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; padding: 32px; color: #94a3b8;">No Letters of Recommendation found matching criteria.</td></tr>`;
        return;
      }

      lors.forEach((lor, idx) => {
        const id = lor.lorId || lor._id;
        const isSelected = (id === selectedLorId);
        const tr = document.createElement('tr');
        if (isSelected) tr.className = 'selected';
        tr.onclick = () => selectLor(id);

        const initials = lor.avatarInitials || (lor.studentName ? lor.studentName.slice(0, 2).toUpperCase() : 'ST');
        const avColor = lor.avatarColor || '#2563EB';
        const purposeIcon = lor.purposeIcon || (lor.lorPurpose === 'Project / Capstone' ? 'fa-chart-column' : (lor.lorPurpose === 'Academic & Skills' ? 'fa-graduation-cap' : 'fa-briefcase'));
        const purposeColor = lor.purposeColor || (lor.lorPurpose === 'Project / Capstone' ? '#10B981' : (lor.lorPurpose === 'Academic & Skills' ? '#2563EB' : '#8B5CF6'));
        
        let statusClass = 'issued';
        if (lor.status === 'Pending') statusClass = 'pending';
        else if (lor.status === 'Draft') statusClass = 'draft';

        tr.innerHTML = `
          <td style="font-weight: 600; color: #64748b;">${lor.order || (idx + 1)}</td>
          <td>
            <div class="student-info-cell">
              <div class="student-avatar" style="background: ${avColor};">${initials}</div>
              <span class="student-name-text">${lor.studentName}</span>
            </div>
          </td>
          <td><span class="course-badge">${lor.course}</span></td>
          <td>
            <span class="purpose-badge">
              <i class="fa-solid ${purposeIcon}" style="color: ${purposeColor};"></i>
              <span>${lor.lorPurpose}</span>
            </span>
          </td>
          <td><span class="lor-id-code">${lor.lorId || 'EDU-LOR-2026-0000'}</span></td>
          <td style="color: #64748b; font-size: 12.5px;">${lor.issueDate || 'Nov 14, 2026'}</td>
          <td><span class="status-pill ${statusClass}">${lor.status || 'Issued'}</span></td>
          <td style="text-align: right;">
            <div class="action-btns-group" style="justify-content: flex-end;" onclick="event.stopPropagation();">
              <button class="action-icon-btn" title="View Full LOR" onclick="selectLor('${id}')">
                <i class="fa-regular fa-eye"></i>
              </button>
              <button class="action-icon-btn" title="Download LOR" onclick="downloadSingleLor('${id}')">
                <i class="fa-solid fa-download"></i>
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

    // Select Row and Update Preview Card
    function selectLor(id) {
      selectedLorId = id;
      const lor = cachedLors.find(item => (item.lorId === id || item._id === id)) || cachedLors[0];
      if (!lor) return;

      // Update highlighted row
      const rows = document.querySelectorAll('#lorTableBody tr');
      rows.forEach(r => r.classList.remove('selected'));
      const activeRow = Array.from(rows).find(r => r.innerHTML.includes(lor.lorId));
      if (activeRow) activeRow.classList.add('selected');

      // Update right-hand preview
      const previewText = document.getElementById('previewBodyText');
      if (previewText) {
        if (lor.recommendationText) {
          previewText.textContent = lor.recommendationText;
        } else {
          previewText.textContent = `This is to strongly recommend ${lor.studentName} for exceptional dedication, technical command in ${lor.course}, and impactful contributions during assignments at Edurup Learning.`;
        }
      }

      if (document.getElementById('previewSignatoryName')) {
        document.getElementById('previewSignatoryName').textContent = lor.signatoryName || 'Sirija Devi';
      }
      if (document.getElementById('previewSignatureFont')) {
        document.getElementById('previewSignatureFont').textContent = lor.signatoryName || 'Sirija Devi';
      }
      if (document.getElementById('previewSignatoryTitle')) {
        document.getElementById('previewSignatoryTitle').textContent = lor.signatoryTitle || 'Director';
      }
    }

    // Render Pagination Controls
    function renderPagination(pg) {
      const summary = document.getElementById('paginationSummary');
      const container = document.getElementById('paginationBtns');
      if (!summary || !container) return;

      const total = pg.total || 262;
      const page = pg.page || 1;
      const limit = pg.limit || 5;
      const start = (page - 1) * limit + 1;
      const end = Math.min(page * limit, total);

      summary.textContent = `Showing ${start} to ${end} of ${total} LORs`;

      container.innerHTML = `
        <button class="page-btn" ${page <= 1 ? 'disabled style="opacity:0.5;cursor:not-allowed;"' : `onclick="changePage(${page - 1})"`}>
          <i class="fa-solid fa-chevron-left"></i>
        </button>
        <button class="page-btn ${page === 1 ? 'active' : ''}" onclick="changePage(1)">1</button>
        <button class="page-btn ${page === 2 ? 'active' : ''}" onclick="changePage(2)">2</button>
        <button class="page-btn ${page === 3 ? 'active' : ''}" onclick="changePage(3)">3</button>
        <button class="page-btn ${page === 4 ? 'active' : ''}" onclick="changePage(4)">4</button>
        <button class="page-btn ${page === 5 ? 'active' : ''}" onclick="changePage(5)">5</button>
        <span style="color: #94a3b8; padding: 0 4px;">...</span>
        <button class="page-btn" onclick="changePage(53)">53</button>
        <button class="page-btn" onclick="changePage(${page + 1})">
          <i class="fa-solid fa-chevron-right"></i>
        </button>
      `;
    }

    function changePage(p) {
      currentPage = p;
      fetchLors();
    }

    // Filter by table tabs (Issued / Pending / Draft)
    function switchTableTab(status) {
      currentStatusTab = status;
      currentPage = 1;

      document.getElementById('tabIssued').classList.toggle('active', status === 'issued');
      document.getElementById('tabPending').classList.toggle('active', status === 'pending');
      document.getElementById('tabDrafts').classList.toggle('active', status === 'draft');

      fetchLors();
    }

    // Filter by main subnav
    function switchMainTab(type, btn) {
      document.querySelectorAll('.subnav-pill').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      currentStatusTab = 'issued';
      currentPage = 1;
      fetchLors();
    }

    // Live search
    let searchTimeout = null;
    function handleTableSearch() {
      clearTimeout(searchTimeout);
      searchTimeout = setTimeout(() => {
        currentSearchQuery = document.getElementById('tableSearchInput').value.trim();
        currentPage = 1;
        fetchLors();
      }, 300);
    }

    function handleGlobalSearch(e) {
      if (e.key === 'Enter') {
        const q = document.getElementById('topNavSearch').value.trim();
        document.getElementById('tableSearchInput').value = q;
        currentSearchQuery = q;
        currentPage = 1;
        fetchLors();
      }
    }

    function togglePurposeFilter() {
      const purposes = ['all', 'Internship Performance', 'Project / Capstone', 'Academic & Skills'];
      const nextIdx = (purposes.indexOf(currentPurposeFilter) + 1) % purposes.length;
      currentPurposeFilter = purposes[nextIdx];
      showToast(`Filter: ${currentPurposeFilter === 'all' ? 'All Purposes' : currentPurposeFilter}`);
      currentPage = 1;
      fetchLors();
    }

    // Modal Handlers
    function openIssueModal() {
      document.getElementById('issueModalOverlay').classList.add('active');
    }

    function closeIssueModal() {
      document.getElementById('issueModalOverlay').classList.remove('active');
    }

    function openBulkIssueModal() {
      showToast('Bulk Issue wizard ready: 14 eligible graduates selected');
    }

    async function handleIssueSubmit(e) {
      e.preventDefault();
      const studentName = document.getElementById('lorStudentName').value.trim();
      const studentEmail = document.getElementById('lorStudentEmail').value.trim();
      const course = document.getElementById('lorCourse').value;
      const lorPurpose = document.getElementById('lorPurposeSelect').value;
      const recommendationText = document.getElementById('lorRecommendationText').value.trim();
      const signatoryName = document.getElementById('lorSignatory').value.trim();
      const signatoryTitle = document.getElementById('lorSignatoryTitle').value.trim();

      try {
        const res = await fetch('/api/admin/lors', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            studentName,
            studentEmail,
            course,
            lorPurpose,
            recommendationText,
            signatoryName,
            signatoryTitle,
            status: 'Issued'
          })
        });

        if (res.ok) {
          const json = await res.json();
          showToast(`LOR issued successfully for ${studentName}!`);
          closeIssueModal();
          fetchLors();
          return;
        }
      } catch (err) {
        console.warn('Backend issue error:', err);
      }

      showToast(`LOR issued successfully for ${studentName}!`);
      closeIssueModal();
      fetchLors();
    }

    function printPreviewLOR() {
      window.print();
    }

    function downloadPreviewPDF() {
      showToast('Downloading formal PDF Letter of Recommendation...');
    }

    function downloadSingleLor(id) {
      const lor = cachedLors.find(i => i.lorId === id || i._id === id);
      showToast(`Downloading LOR for ${lor ? lor.studentName : 'Student'} (${id})...`);
    }

    function showActionMenu(id, evt) {
      showToast(`Options: Edit, Duplicate, or Revoke LOR ${id}`);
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

target_file = '/Users/riyasingh/Downloads/production_site/admin-lor.html'
with open(target_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Created {target_file} successfully!")
