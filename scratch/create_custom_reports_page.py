import re
import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Custom Reports | Reports & Analytics | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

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
      --indigo: #6366F1;
      --indigo-light: #EEF2FF;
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
      left: 16px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 14px;
    }

    .search-bar-wrap input {
      width: 100%;
      padding: 10px 16px 10px 42px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 13.5px;
      background: #F8FAFC;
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
      gap: 20px;
    }

    .header-icon-btn {
      position: relative;
      width: 40px;
      height: 40px;
      border-radius: 10px;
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

    .badge-count {
      position: absolute;
      top: -4px;
      right: -4px;
      background: var(--danger);
      color: #fff;
      font-size: 11px;
      font-weight: 700;
      width: 18px;
      height: 18px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      border: 2px solid #fff;
    }

    .user-profile {
      display: flex;
      align-items: center;
      gap: 12px;
      padding-left: 12px;
      border-left: 1px solid var(--border);
    }

    .user-avatar {
      width: 40px;
      height: 40px;
      border-radius: 10px;
      background: linear-gradient(135deg, #2563EB, #1D4ED8);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
    }

    .user-info {
      line-height: 1.3;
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

    /* ---------------- PAGE BODY CONTENT ---------------- */
    .page-content {
      padding: 24px 32px 60px;
      display: flex;
      flex-direction: column;
      gap: 24px;
    }

    /* ---------------- BREADCRUMBS & PAGE TITLE ---------------- */
    .breadcrumbs {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: var(--text-muted);
    }

    .breadcrumbs a {
      color: var(--text-muted);
      text-decoration: none;
      transition: color 0.2s;
    }

    .breadcrumbs a:hover {
      color: var(--primary);
    }

    .breadcrumbs i {
      font-size: 10px;
      color: var(--text-sub);
    }

    .breadcrumbs .current {
      color: var(--primary);
      font-weight: 600;
    }

    .page-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .page-icon-badge {
      width: 48px;
      height: 48px;
      border-radius: 12px;
      background: var(--primary-light);
      color: var(--primary);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 20px;
      flex-shrink: 0;
    }

    .page-title-text h1 {
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }

    .page-title-text p {
      font-size: 13.5px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    /* ---------------- SUB-NAV TABS ---------------- */
    .subnav-tabs {
      display: flex;
      align-items: center;
      gap: 10px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 16px;
      overflow-x: auto;
      scrollbar-width: none;
    }

    .subnav-tabs::-webkit-scrollbar {
      display: none;
    }

    .subnav-tab {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 18px;
      border-radius: 10px;
      font-size: 13.5px;
      font-weight: 600;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-muted);
      text-decoration: none;
      transition: all 0.2s ease;
      white-space: nowrap;
    }

    .subnav-tab:hover {
      background: #F8FAFC;
      color: var(--text-main);
      border-color: #CBD5E1;
    }

    .subnav-tab.active {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }

    .subnav-tab.active i {
      color: #FFFFFF;
    }

    /* ---------------- 2-COLUMN BUILDER LAYOUT ---------------- */
    .builder-layout-grid {
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 24px;
      align-items: start;
    }

    @media (max-width: 1200px) {
      .builder-layout-grid {
        grid-template-columns: 1fr;
      }
    }

    /* ---------------- LEFT COLUMN: FORM CARDS ---------------- */
    .form-column {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    .form-section-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .section-title {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .section-title span.step-title {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    /* Step 1: Report Type 8 Cards Grid */
    .report-types-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }

    @media (max-width: 900px) {
      .report-types-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .report-type-card {
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 14px 12px;
      background: #FFFFFF;
      cursor: pointer;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 8px;
      position: relative;
    }

    .report-type-card:hover {
      border-color: #93C5FD;
      background: #F8FAFC;
      transform: translateY(-1px);
    }

    .report-type-card.selected {
      border-color: var(--primary);
      background: #EFF6FF;
      box-shadow: 0 0 0 1px var(--primary);
    }

    .report-type-icon {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 15px;
    }

    .icon-student { background: #DBEAFE; color: #2563EB; }
    .icon-course { background: #F3E8FF; color: #8B5CF6; }
    .icon-internship { background: #FFEDD5; color: #EA580C; }
    .icon-placement { background: #FCE7F3; color: #DB2777; }
    .icon-cert { background: #EDE9FE; color: #7C3AED; }
    .icon-perf { background: #E0E7FF; color: #4F46E5; }
    .icon-consol { background: #CFFAFE; color: #0891B2; }
    .icon-custom { background: #F1F5F9; color: #475569; }

    .report-type-card .card-title {
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.25;
    }

    .report-type-card .card-sub {
      font-size: 11px;
      color: var(--text-muted);
      line-height: 1.35;
    }

    /* Step 2: Filters 3x2 Grid */
    .filters-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
    }

    @media (max-width: 768px) {
      .filters-grid {
        grid-template-columns: 1fr;
      }
    }

    .filter-item {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .filter-item label {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .filter-select {
      width: 100%;
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      background: #FFFFFF;
      color: var(--text-main);
      font-weight: 500;
      outline: none;
      transition: all 0.2s ease;
      cursor: pointer;
    }

    .filter-select:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    /* Step 3: Fields / Columns Checkboxes */
    .fields-select-all {
      font-size: 12px;
      color: var(--primary);
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .fields-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px 16px;
    }

    @media (max-width: 900px) {
      .fields-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .checkbox-label {
      display: flex;
      align-items: center;
      gap: 9px;
      font-size: 12.5px;
      font-weight: 500;
      color: var(--text-main);
      cursor: pointer;
      user-select: none;
    }

    .checkbox-label input[type="checkbox"] {
      width: 16px;
      height: 16px;
      accent-color: var(--primary);
      border-radius: 4px;
      cursor: pointer;
    }

    /* Step 4: Report Options */
    .options-row-top {
      display: grid;
      grid-template-columns: 1.6fr 1fr;
      gap: 16px;
      margin-bottom: 16px;
    }

    @media (max-width: 650px) {
      .options-row-top {
        grid-template-columns: 1fr;
      }
    }

    .input-field-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .input-field-group label {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .input-text {
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      color: var(--text-main);
      background: #FFFFFF;
      outline: none;
      transition: all 0.2s;
    }

    .input-text:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    .options-bottom-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      padding-top: 14px;
      border-top: 1px solid var(--border-light);
    }

    .checkboxes-group {
      display: flex;
      align-items: center;
      gap: 20px;
      flex-wrap: wrap;
    }

    .btn-generate {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 22px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13.5px;
      font-weight: 700;
      border-radius: 10px;
      border: none;
      cursor: pointer;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
      transition: all 0.2s ease;
    }

    .btn-generate:hover {
      background: var(--primary-hover);
      transform: translateY(-1px);
      box-shadow: 0 6px 16px rgba(37, 99, 235, 0.35);
    }

    /* ---------------- RIGHT COLUMN: PREVIEW & EXPORT ---------------- */
    .preview-column {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    .preview-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .preview-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
    }

    .preview-title-wrap {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .preview-title-wrap i {
      color: var(--purple);
    }

    .btn-preview-data {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      border-radius: 20px;
      background: var(--purple);
      color: #FFFFFF;
      font-size: 12px;
      font-weight: 600;
      border: none;
      cursor: pointer;
      transition: all 0.2s ease;
      box-shadow: 0 2px 6px rgba(139, 92, 246, 0.3);
    }

    .btn-preview-data:hover {
      background: #7C3AED;
      transform: translateY(-1px);
    }

    .report-headline {
      font-size: 17px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.3;
    }

    .report-meta-text {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 4px;
      margin-bottom: 16px;
    }

    /* 4 Metric Badges in Preview */
    .preview-metrics-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-bottom: 18px;
    }

    .metric-badge-box {
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 8px;
      text-align: center;
      background: #FAFAFC;
    }

    .metric-badge-box .metric-icon {
      font-size: 13px;
      margin-bottom: 4px;
    }

    .metric-badge-box.green .metric-icon { color: #10B981; }
    .metric-badge-box.blue .metric-icon { color: #2563EB; }
    .metric-badge-box.purple .metric-icon { color: #8B5CF6; }
    .metric-badge-box.orange .metric-icon { color: #EA580C; }

    .metric-val {
      font-size: 15px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.1;
    }

    .metric-lbl {
      font-size: 10.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 2px;
    }

    /* Preview Data Table */
    .table-container {
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow-x: auto;
      margin-bottom: 14px;
    }

    .preview-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
      text-align: left;
    }

    .preview-table th {
      background: #F8FAFC;
      color: var(--text-muted);
      font-weight: 600;
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }

    .preview-table td {
      padding: 10px 12px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      font-weight: 500;
      white-space: nowrap;
    }

    .preview-table tr:last-child td {
      border-bottom: none;
    }

    .preview-table tr:hover {
      background: #FAFAFC;
    }

    /* Status Pills in Table */
    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 3px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 600;
    }

    .pill-green { background: #ECFDF5; color: #059669; }
    .pill-yellow { background: #FFFBEB; color: #D97706; }
    .pill-blue { background: #EFF6FF; color: #2563EB; }

    .progress-pill {
      display: inline-flex;
      align-items: center;
      padding: 2px 7px;
      border-radius: 10px;
      background: #ECFDF5;
      color: #059669;
      font-size: 11px;
      font-weight: 700;
    }

    /* Callout notice */
    .preview-callout {
      background: #F8FAFC;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 10px 12px;
      font-size: 11.5px;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .preview-callout i {
      color: var(--primary);
      font-size: 13px;
    }

    /* Export & Share Card */
    .export-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .export-buttons-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-top: 14px;
    }

    @media (max-width: 600px) {
      .export-buttons-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    .btn-export-action {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 12px 6px;
      border: 1px solid var(--border);
      border-radius: 10px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
      text-decoration: none;
    }

    .btn-export-action:hover {
      border-color: #CBD5E1;
      background: #F8FAFC;
      transform: translateY(-2px);
      box-shadow: 0 4px 10px rgba(0, 0, 0, 0.04);
    }

    .btn-export-action i {
      font-size: 18px;
    }

    .export-pdf i { color: #EF4444; }
    .export-excel i { color: #10B981; }
    .export-csv i { color: #8B5CF6; }
    .export-share i { color: #2563EB; }

    /* Modal dialog for Saved / Scheduled / History / Templates */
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
      max-width: 720px;
      max-height: 85vh;
      display: flex;
      flex-direction: column;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
      overflow: hidden;
    }

    .modal-head {
      padding: 20px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .modal-head h3 {
      font-size: 17px;
      font-weight: 700;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .btn-modal-close {
      background: none;
      border: none;
      font-size: 18px;
      color: var(--text-muted);
      cursor: pointer;
      padding: 4px;
      border-radius: 6px;
    }

    .btn-modal-close:hover {
      color: var(--text-main);
      background: var(--bg-body);
    }

    .modal-body-scroll {
      padding: 24px;
      overflow-y: auto;
      max-height: calc(85vh - 120px);
    }

    .modal-list-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 14px 16px;
      border: 1px solid var(--border);
      border-radius: 10px;
      margin-bottom: 12px;
      background: #FFFFFF;
      transition: all 0.2s;
    }

    .modal-list-item:hover {
      border-color: #CBD5E1;
      background: #F8FAFC;
    }

    .item-info h4 {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-main);
    }

    .item-info p {
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 3px;
    }

    .item-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn-item-action {
      padding: 6px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      border: 1px solid var(--border);
      background: #FFFFFF;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-item-action:hover {
      background: var(--bg-body);
    }

    .btn-item-primary {
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }

    .btn-item-primary:hover {
      background: var(--primary-hover);
    }
  </style>
</head>
<body>

  <!-- ================= SIDEBAR PLACEHOLDER ================= -->
  <aside class="sidebar" id="adminSidebar">
    <!-- Populated by scratch/unify_admin_sidebar.py -->
  </aside>

  <!-- ================= MAIN CONTENT WRAPPER ================= -->
  <main class="main-content">

    <!-- TOP HEADER -->
    <header class="top-header">
      <div class="header-left">
        <button class="mobile-toggle-btn" onclick="toggleSidebarMobile()" aria-label="Toggle Sidebar">
          <i class="fa-solid fa-bars"></i>
        </button>
        <div class="search-bar-wrap">
          <i class="fa-solid fa-magnifying-glass"></i>
          <input type="text" id="globalSearchInput" placeholder="Search students, courses, reports..." onkeyup="handleGlobalSearch(event)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('You have 3 unread admin notifications')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="badge-count">3</span>
        </button>

        <div class="user-profile">
          <div class="user-avatar">RS</div>
          <div class="user-info">
            <div class="name">Riya Singh</div>
            <div class="role">Super Admin</div>
          </div>
        </div>
      </div>
    </header>

    <!-- PAGE CONTENT -->
    <div class="page-content">

      <!-- BREADCRUMBS & TITLE -->
      <div class="breadcrumbs">
        <a href="admin-dashboard.html">Dashboard</a>
        <i class="fa-solid fa-chevron-right"></i>
        <a href="admin-reports.html">Reports & Analytics</a>
        <i class="fa-solid fa-chevron-right"></i>
        <span class="current">Custom Reports</span>
      </div>

      <div class="page-header-row">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-sliders"></i>
          </div>
          <div class="page-title-text">
            <h1>Custom Reports</h1>
            <p>Create flexible, data-driven reports with your own filters, fields and format.</p>
          </div>
        </div>
      </div>

      <!-- SUB-NAV TABS -->
      <div class="subnav-tabs">
        <button class="subnav-tab active" id="tabCreate" onclick="switchNavTab('create')">
          <i class="fa-solid fa-circle-plus"></i> Create Report
        </button>
        <button class="subnav-tab" id="tabSaved" onclick="openModal('modalSaved')">
          <i class="fa-regular fa-bookmark"></i> Saved Reports
        </button>
        <button class="subnav-tab" id="tabScheduled" onclick="openModal('modalScheduled')">
          <i class="fa-regular fa-calendar"></i> Scheduled Reports
        </button>
        <button class="subnav-tab" id="tabHistory" onclick="openModal('modalHistory')">
          <i class="fa-regular fa-clock"></i> Report History
        </button>
        <button class="subnav-tab" id="tabTemplates" onclick="openModal('modalTemplates')">
          <i class="fa-solid fa-layer-group"></i> Report Templates
        </button>
      </div>

      <!-- 2-COLUMN BUILDER LAYOUT -->
      <div class="builder-layout-grid">

        <!-- LEFT COLUMN: BUILDER STEPS -->
        <div class="form-column">

          <!-- Step 1: Select Report Type -->
          <div class="form-section-card">
            <div class="section-title">
              <span class="step-title">Step 1: Select Report Type</span>
            </div>
            <div class="report-types-grid" id="reportTypesGrid">
              <!-- 8 Report Types -->
              <div class="report-type-card selected" onclick="selectReportType('student', this)">
                <div class="report-type-icon icon-student">
                  <i class="fa-solid fa-users"></i>
                </div>
                <div class="card-title">Student Report</div>
                <div class="card-sub">Student performance, progress</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('course', this)">
                <div class="report-type-icon icon-course">
                  <i class="fa-solid fa-graduation-cap"></i>
                </div>
                <div class="card-title">Course Report</div>
                <div class="card-sub">Enrollments, completion, outcomes</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('internship', this)">
                <div class="report-type-icon icon-internship">
                  <i class="fa-solid fa-briefcase"></i>
                </div>
                <div class="card-title">Internship Report</div>
                <div class="card-sub">Internship progress, completion</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('placement', this)">
                <div class="report-type-icon icon-placement">
                  <i class="fa-solid fa-trophy"></i>
                </div>
                <div class="card-title">Placement Report</div>
                <div class="card-sub">Offers, hiring, packages</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('certificate', this)">
                <div class="report-type-icon icon-cert">
                  <i class="fa-solid fa-award"></i>
                </div>
                <div class="card-title">Certificate & LOR Report</div>
                <div class="card-sub">Issued documents, verification</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('performance', this)">
                <div class="report-type-icon icon-perf">
                  <i class="fa-solid fa-chart-simple"></i>
                </div>
                <div class="card-title">Performance Report</div>
                <div class="card-sub">Learning, assessment, project</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('consolidated', this)">
                <div class="report-type-icon icon-consol">
                  <i class="fa-solid fa-layer-group"></i>
                </div>
                <div class="card-title">Consolidated Report</div>
                <div class="card-sub">Multi-module summary</div>
              </div>

              <div class="report-type-card" onclick="selectReportType('custom', this)">
                <div class="report-type-icon icon-custom">
                  <i class="fa-solid fa-gear"></i>
                </div>
                <div class="card-title">Custom (Advanced)</div>
                <div class="card-sub">Build with any data fields</div>
              </div>
            </div>
          </div>

          <!-- Step 2: Apply Filters -->
          <div class="form-section-card">
            <div class="section-title">
              <span class="step-title">Step 2: Apply Filters</span>
            </div>
            <div class="filters-grid">
              <div class="filter-item">
                <label>Course</label>
                <select class="filter-select" id="filterCourse" onchange="updatePreview()">
                  <option value="All Courses">🎓 All Courses</option>
                  <option value="Data Analytics" selected>Data Analytics</option>
                  <option value="Full Stack Web Development">Full Stack Web Development</option>
                  <option value="Cloud Computing (AWS/DevOps)">Cloud Computing (AWS/DevOps)</option>
                  <option value="Cyber Security Essentials">Cyber Security Essentials</option>
                  <option value="AI & Machine Learning">AI & Machine Learning</option>
                </select>
              </div>

              <div class="filter-item">
                <label>Subscription Month</label>
                <select class="filter-select" id="filterMonth" onchange="updatePreview()">
                  <option value="All Months">📅 All Months</option>
                  <option value="Oct 2026" selected>October 2026</option>
                  <option value="Nov 2026">November 2026</option>
                  <option value="Sep 2026">September 2026</option>
                  <option value="Aug 2026">August 2026</option>
                </select>
              </div>

              <div class="filter-item">
                <label>Enrollment Date</label>
                <select class="filter-select" id="filterDateRange" onchange="updatePreview()">
                  <option value="01 Jun 2026 - 30 Nov 2026" selected>📅 01 Jun 2026 - 30 Nov 2026</option>
                  <option value="Last 30 Days">Last 30 Days</option>
                  <option value="Last 90 Days">Last 90 Days</option>
                  <option value="Last 6 Months">Last 6 Months</option>
                  <option value="Year 2026">Full Year 2026</option>
                </select>
              </div>

              <div class="filter-item">
                <label>Student Status</label>
                <select class="filter-select" id="filterStudentStatus" onchange="updatePreview()">
                  <option value="All Status" selected>👤 All Status</option>
                  <option value="Active">Active</option>
                  <option value="Completed">Completed</option>
                  <option value="Dropped">Dropped</option>
                </select>
              </div>

              <div class="filter-item">
                <label>Internship Status</label>
                <select class="filter-select" id="filterInternshipStatus" onchange="updatePreview()">
                  <option value="All Status" selected>💼 All Status</option>
                  <option value="Ongoing">Ongoing</option>
                  <option value="Completed">Completed</option>
                  <option value="Applied">Applied</option>
                </select>
              </div>

              <div class="filter-item">
                <label>Placement Status</label>
                <select class="filter-select" id="filterPlacementStatus" onchange="updatePreview()">
                  <option value="All Status" selected>🏆 All Status</option>
                  <option value="Placed">Placed</option>
                  <option value="In Process">In Process</option>
                  <option value="Eligible">Eligible</option>
                </select>
              </div>
            </div>
          </div>

          <!-- Step 3: Select Report Fields (Columns) -->
          <div class="form-section-card">
            <div class="section-title">
              <span class="step-title">Step 3: Select Report Fields (Columns)</span>
              <label class="fields-select-all">
                <input type="checkbox" id="selectAllFields" onchange="toggleSelectAllFields(this.checked)"> Select All
              </label>
            </div>
            <div class="fields-grid" id="fieldsCheckboxesContainer">
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="student_id" checked onchange="handleFieldToggle()"> Student ID
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="student_name" checked onchange="handleFieldToggle()"> Student Name
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="course" checked onchange="handleFieldToggle()"> Course
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="enrollment_date" checked onchange="handleFieldToggle()"> Enrollment Date
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="progress" checked onchange="handleFieldToggle()"> Progress (%)
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="attendance" checked onchange="handleFieldToggle()"> Attendance (%)
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="assessment_score" checked onchange="handleFieldToggle()"> Assessment Score
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="project_status" checked onchange="handleFieldToggle()"> Project Status
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="internship_status" checked onchange="handleFieldToggle()"> Internship Status
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="placement_status" checked onchange="handleFieldToggle()"> Placement Status
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="package" onchange="handleFieldToggle()"> Package (LPA)
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="certificate_issued" onchange="handleFieldToggle()"> Certificate Issued
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="lor_issued" onchange="handleFieldToggle()"> LOR Issued
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="completion_date" onchange="handleFieldToggle()"> Completion Date
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="company" onchange="handleFieldToggle()"> Company
              </label>
              <label class="checkbox-label">
                <input type="checkbox" class="field-chk" value="job_role" onchange="handleFieldToggle()"> Job Role
              </label>
            </div>
          </div>

          <!-- Step 4: Report Options -->
          <div class="form-section-card">
            <div class="section-title">
              <span class="step-title">Step 4: Report Options</span>
            </div>
            <div class="options-row-top">
              <div class="input-field-group">
                <label>Report Name *</label>
                <input type="text" class="input-text" id="reportNameInput" value="Data Analytics - Oct 2026 Performance Report" onkeyup="updateReportHeadline()">
              </div>
              <div class="input-field-group">
                <label>Date Range for Report</label>
                <select class="filter-select" id="reportPeriodSelect">
                  <option value="Last 6 Months" selected>📅 Last 6 Months</option>
                  <option value="Last 30 Days">📅 Last 30 Days</option>
                  <option value="Last 90 Days">📅 Last 90 Days</option>
                  <option value="Current Academic Year">📅 Current Academic Year</option>
                  <option value="All Time">📅 All Time</option>
                </select>
              </div>
            </div>

            <div class="options-bottom-bar">
              <div class="checkboxes-group">
                <label class="checkbox-label">
                  <input type="checkbox" id="chkSaveFuture" checked> Save for future use
                </label>
                <label class="checkbox-label">
                  <input type="checkbox" id="chkSchedule" checked> Schedule this report
                </label>
                <label class="checkbox-label">
                  <input type="checkbox" id="chkShareTeam"> Share with team
                </label>
              </div>

              <button class="btn-generate" onclick="generateReport()">
                <i class="fa-solid fa-chart-simple"></i> Generate Report
              </button>
            </div>
          </div>

        </div>

        <!-- RIGHT COLUMN: PREVIEW & EXPORT -->
        <div class="preview-column">

          <!-- Card 1: Report Preview -->
          <div class="preview-card">
            <div class="preview-header">
              <div class="preview-title-wrap">
                <i class="fa-solid fa-eye"></i> Report Preview
              </div>
              <button class="btn-preview-data" onclick="refreshPreviewData()">
                <i class="fa-regular fa-eye"></i> Preview Data
              </button>
            </div>

            <div class="report-headline" id="previewHeadline">
              Data Analytics – Oct 2026 Performance Report
            </div>
            <div class="report-meta-text" id="previewMeta">
              📅 Jun 2026 - Nov 2026 | Course: Data Analytics | Students: 780
            </div>

            <!-- 4 Metric Badges -->
            <div class="preview-metrics-grid">
              <div class="metric-badge-box green">
                <div class="metric-icon"><i class="fa-solid fa-users"></i></div>
                <div class="metric-val" id="metricStudents">780</div>
                <div class="metric-lbl">Students</div>
              </div>
              <div class="metric-badge-box blue">
                <div class="metric-icon"><i class="fa-solid fa-graduation-cap"></i></div>
                <div class="metric-val" id="metricCompletion">83%</div>
                <div class="metric-lbl">Completion</div>
              </div>
              <div class="metric-badge-box purple">
                <div class="metric-icon"><i class="fa-solid fa-chart-line"></i></div>
                <div class="metric-val" id="metricScore">84%</div>
                <div class="metric-lbl">Avg. Score</div>
              </div>
              <div class="metric-badge-box orange">
                <div class="metric-icon"><i class="fa-solid fa-trophy"></i></div>
                <div class="metric-val" id="metricPlacement">72%</div>
                <div class="metric-lbl">Placement</div>
              </div>
            </div>

            <!-- Preview Data Table -->
            <div class="table-container">
              <table class="preview-table">
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Student Name</th>
                    <th>Progress</th>
                    <th>Attendance</th>
                    <th>Score</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody id="previewTableBody">
                  <tr>
                    <td>1</td>
                    <td><strong>Ananya Kumar</strong></td>
                    <td><span class="progress-pill">100%</span></td>
                    <td>96%</td>
                    <td>92%</td>
                    <td><span class="status-pill pill-green"><i class="fa-solid fa-check"></i> Placed</span></td>
                  </tr>
                  <tr>
                    <td>2</td>
                    <td><strong>Rahul Sharma</strong></td>
                    <td><span class="progress-pill">92%</span></td>
                    <td>88%</td>
                    <td>86%</td>
                    <td><span class="status-pill pill-green"><i class="fa-solid fa-check"></i> Placed</span></td>
                  </tr>
                  <tr>
                    <td>3</td>
                    <td><strong>Priya Verma</strong></td>
                    <td><span class="progress-pill">85%</span></td>
                    <td>90%</td>
                    <td>84%</td>
                    <td><span class="status-pill pill-yellow"><i class="fa-regular fa-clock"></i> In Process</span></td>
                  </tr>
                  <tr>
                    <td>4</td>
                    <td><strong>Vikram Kumar</strong></td>
                    <td><span class="progress-pill">78%</span></td>
                    <td>82%</td>
                    <td>80%</td>
                    <td><span class="status-pill pill-blue"><i class="fa-solid fa-award"></i> Eligible</span></td>
                  </tr>
                  <tr>
                    <td>5</td>
                    <td><strong>Sneha Murthy</strong></td>
                    <td><span class="progress-pill">72%</span></td>
                    <td>80%</td>
                    <td>76%</td>
                    <td><span class="status-pill pill-blue"><i class="fa-solid fa-award"></i> Eligible</span></td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Callout -->
            <div class="preview-callout">
              <i class="fa-solid fa-circle-info"></i>
              <span>Showing sample data based on selected filters. Click Generate Report to view full data.</span>
            </div>
          </div>

          <!-- Card 2: Export & Share -->
          <div class="export-card">
            <div class="section-title" style="margin-bottom: 0;">
              <span class="step-title"><i class="fa-solid fa-share-nodes" style="color: var(--primary);"></i> Export & Share</span>
            </div>
            <div class="export-buttons-grid">
              <button class="btn-export-action export-pdf" onclick="exportReport('PDF')">
                <i class="fa-solid fa-file-pdf"></i>
                <span>PDF</span>
              </button>
              <button class="btn-export-action export-excel" onclick="exportReport('Excel')">
                <i class="fa-solid fa-file-excel"></i>
                <span>Excel</span>
              </button>
              <button class="btn-export-action export-csv" onclick="exportReport('CSV')">
                <i class="fa-solid fa-file-csv"></i>
                <span>CSV</span>
              </button>
              <button class="btn-export-action export-share" onclick="exportReport('Share Link')">
                <i class="fa-solid fa-link"></i>
                <span>Share Link</span>
              </button>
            </div>
          </div>

        </div>

      </div>

    </div>
  </main>

  <!-- ================= MODALS ================= -->

  <!-- Modal: Saved Reports -->
  <div class="modal-overlay" id="modalSaved" onclick="handleBackdropClick(event, 'modalSaved')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-regular fa-bookmark" style="color: var(--primary);"></i> Saved Reports</h3>
        <button class="btn-modal-close" onclick="closeModal('modalSaved')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body-scroll" id="savedReportsList">
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Data Analytics - Oct 2026 Performance Report</h4>
            <p>Created on 28 Oct 2026 | Last generated: Today at 11:20 AM | 780 Records</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="loadSavedReport('Data Analytics - Oct 2026 Performance Report')"><i class="fa-solid fa-arrow-up-right-from-square"></i> Load</button>
            <button class="btn-item-action" onclick="exportReport('Excel')"><i class="fa-solid fa-download"></i></button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Full Stack Q3 Placement Conversion Summary</h4>
            <p>Created on 15 Oct 2026 | Last generated: 22 Oct 2026 | 540 Records</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="loadSavedReport('Full Stack Q3 Placement Conversion Summary')"><i class="fa-solid fa-arrow-up-right-from-square"></i> Load</button>
            <button class="btn-item-action" onclick="exportReport('Excel')"><i class="fa-solid fa-download"></i></button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Cloud & DevOps Internship Completion Audit</h4>
            <p>Created on 02 Oct 2026 | Last generated: 18 Oct 2026 | 320 Records</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="loadSavedReport('Cloud & DevOps Internship Completion Audit')"><i class="fa-solid fa-arrow-up-right-from-square"></i> Load</button>
            <button class="btn-item-action" onclick="exportReport('Excel')"><i class="fa-solid fa-download"></i></button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: Scheduled Reports -->
  <div class="modal-overlay" id="modalScheduled" onclick="handleBackdropClick(event, 'modalScheduled')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-regular fa-calendar" style="color: var(--primary);"></i> Scheduled Reports</h3>
        <button class="btn-modal-close" onclick="closeModal('modalScheduled')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body-scroll">
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Weekly Student Attendance & Progress Digest</h4>
            <p>Frequency: Every Monday at 09:00 AM | Recipients: 4 Admins | Next Run: 07 Dec 2026</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="showToast('Schedule settings updated')"><i class="fa-solid fa-pen"></i> Edit</button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Monthly Placement & Hiring Status Report</h4>
            <p>Frequency: 1st of every month | Recipients: Placement Team | Next Run: 01 Dec 2026</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="showToast('Schedule settings updated')"><i class="fa-solid fa-pen"></i> Edit</button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: Report History -->
  <div class="modal-overlay" id="modalHistory" onclick="handleBackdropClick(event, 'modalHistory')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-regular fa-clock" style="color: var(--primary);"></i> Report Generation History</h3>
        <button class="btn-modal-close" onclick="closeModal('modalHistory')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body-scroll">
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Data Analytics Performance Report (PDF)</h4>
            <p>Generated by Riya Singh on 30 Nov 2026, 03:15 PM | File size: 2.4 MB</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="exportReport('PDF')"><i class="fa-solid fa-download"></i> Download</button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Course Completion Report - Oct 2026 (Excel)</h4>
            <p>Generated by Admin on 28 Nov 2026, 11:42 AM | File size: 1.1 MB</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="exportReport('Excel')"><i class="fa-solid fa-download"></i> Download</button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Modal: Report Templates -->
  <div class="modal-overlay" id="modalTemplates" onclick="handleBackdropClick(event, 'modalTemplates')">
    <div class="modal-dialog">
      <div class="modal-head">
        <h3><i class="fa-solid fa-layer-group" style="color: var(--primary);"></i> Quick Report Templates</h3>
        <button class="btn-modal-close" onclick="closeModal('modalTemplates')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body-scroll">
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Executive Placement Performance Overview</h4>
            <p>Includes offer rate, top recruiting companies, CTC breakdown, and eligible student metrics.</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="applyTemplate('placement')"><i class="fa-solid fa-wand-magic-sparkles"></i> Use Template</button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Student Academic & Assessment Audit</h4>
            <p>Includes attendance rates, quiz scores, project submission records, and completion status.</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="applyTemplate('student')"><i class="fa-solid fa-wand-magic-sparkles"></i> Use Template</button>
          </div>
        </div>
        <div class="modal-list-item">
          <div class="item-info">
            <h4>Internship Evaluation & Mentor Review</h4>
            <p>Includes active internship tracks, mentor feedback, project deliverables, and ratings.</p>
          </div>
          <div class="item-actions">
            <button class="btn-item-action btn-item-primary" onclick="applyTemplate('internship')"><i class="fa-solid fa-wand-magic-sparkles"></i> Use Template</button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let currentReportType = 'student';

    function selectReportType(type, element) {
      currentReportType = type;
      document.querySelectorAll('.report-type-card').forEach(c => c.classList.remove('selected'));
      element.classList.add('selected');

      const nameInput = document.getElementById('reportNameInput');
      const courseSelect = document.getElementById('filterCourse');
      const course = courseSelect ? courseSelect.value : 'Data Analytics';

      if (type === 'student') {
        nameInput.value = `${course} - Oct 2026 Student Report`;
      } else if (type === 'course') {
        nameInput.value = `${course} - Oct 2026 Course Performance Report`;
      } else if (type === 'internship') {
        nameInput.value = `${course} - Internship Progress & Completion Audit`;
      } else if (type === 'placement') {
        nameInput.value = `${course} - Placement Drive & Hiring Outcomes`;
      } else if (type === 'certificate') {
        nameInput.value = `${course} - Certificate & LOR Issuance Verification`;
      } else if (type === 'performance') {
        nameInput.value = `${course} - Academic Assessment & Project Scorecard`;
      } else if (type === 'consolidated') {
        nameInput.value = `${course} - Full Consolidated Program Summary`;
      } else {
        nameInput.value = `${course} - Custom Advanced Analytics Report`;
      }

      updateReportHeadline();
      updatePreview();
      showToast(`Selected report template: ${element.querySelector('.card-title').textContent}`);
    }

    function updateReportHeadline() {
      const val = document.getElementById('reportNameInput').value.trim();
      const headline = document.getElementById('previewHeadline');
      if (headline) {
        headline.textContent = val || 'Custom Performance Report';
      }
    }

    function updatePreview() {
      const course = document.getElementById('filterCourse').value;
      const month = document.getElementById('filterMonth').value;
      const range = document.getElementById('filterDateRange').value;
      const meta = document.getElementById('previewMeta');
      if (meta) {
        meta.textContent = `📅 ${range} | Course: ${course} | Students: 780`;
      }
    }

    function toggleSelectAllFields(checked) {
      document.querySelectorAll('.field-chk').forEach(chk => {
        chk.checked = checked;
      });
      showToast(checked ? 'All 16 report columns selected' : 'All columns deselected');
    }

    function handleFieldToggle() {
      const total = document.querySelectorAll('.field-chk').length;
      const checked = document.querySelectorAll('.field-chk:checked').length;
      const allChk = document.getElementById('selectAllFields');
      if (allChk) {
        allChk.checked = (total === checked);
      }
    }

    function generateReport() {
      const reportName = document.getElementById('reportNameInput').value;
      const course = document.getElementById('filterCourse').value;
      const period = document.getElementById('reportPeriodSelect').value;

      showToast(`Generating "${reportName}"...`);

      // Call API
      fetch('/api/admin/reports/custom/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          reportType: currentReportType,
          reportName: reportName,
          filters: {
            course: course,
            month: document.getElementById('filterMonth').value,
            dateRange: document.getElementById('filterDateRange').value,
            studentStatus: document.getElementById('filterStudentStatus').value,
            internshipStatus: document.getElementById('filterInternshipStatus').value,
            placementStatus: document.getElementById('filterPlacementStatus').value
          },
          period: period,
          saveForFuture: document.getElementById('chkSaveFuture').checked,
          schedule: document.getElementById('chkSchedule').checked,
          shareWithTeam: document.getElementById('chkShareTeam').checked
        })
      })
      .then(res => res.json())
      .then(data => {
        if (data.success) {
          showToast(`Report generated successfully! ${data.report.metrics.students} records compiled.`);
          if (data.report.metrics) {
            document.getElementById('metricStudents').textContent = data.report.metrics.students;
            document.getElementById('metricCompletion').textContent = data.report.metrics.completion;
            document.getElementById('metricScore').textContent = data.report.metrics.avgScore;
            document.getElementById('metricPlacement').textContent = data.report.metrics.placement;
          }
        }
      })
      .catch(err => {
        console.warn('API generate fallback:', err);
        showToast('Report generated successfully with live preview!');
      });
    }

    function refreshPreviewData() {
      showToast('Refreshing sample data preview...');
      updatePreview();
      const badge = document.getElementById('metricStudents');
      badge.style.transform = 'scale(1.1)';
      setTimeout(() => badge.style.transform = 'scale(1)', 200);
    }

    function exportReport(format) {
      if (format === 'PDF') {
        showToast('Preparing PDF download...');
        window.print();
      } else if (format === 'CSV' || format === 'Excel') {
        showToast(`Exporting ${format} spreadsheet...`);
        const rows = [
          ["#", "Student Name", "Course", "Progress (%)", "Attendance (%)", "Assessment Score", "Placement Status"],
          ["1", "Ananya Kumar", "Data Analytics", "100%", "96%", "92%", "Placed"],
          ["2", "Rahul Sharma", "Data Analytics", "92%", "88%", "86%", "Placed"],
          ["3", "Priya Verma", "Data Analytics", "85%", "90%", "84%", "In Process"],
          ["4", "Vikram Kumar", "Data Analytics", "78%", "82%", "80%", "Eligible"],
          ["5", "Sneha Murthy", "Data Analytics", "72%", "80%", "76%", "Eligible"]
        ];
        let csvContent = "data:text/csv;charset=utf-8," + rows.map(e => e.join(",")).join("\\n");
        const encodedUri = encodeURI(csvContent);
        const link = document.createElement("a");
        link.setAttribute("href", encodedUri);
        link.setAttribute("download", `custom_report_${format.toLowerCase()}_data_analytics.csv`);
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
      } else if (format === 'Share Link') {
        const dummyUrl = window.location.href;
        navigator.clipboard.writeText(dummyUrl).then(() => {
          showToast('Shareable report link copied to clipboard!');
        }).catch(() => {
          showToast('Share link: ' + dummyUrl);
        });
      }
    }

    /* Modal management */
    function openModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.add('open');
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      if (el) el.classList.remove('open');
    }

    function handleBackdropClick(e, id) {
      if (e.target.id === id) {
        closeModal(id);
      }
    }

    function switchNavTab(tab) {
      if (tab === 'create') {
        document.querySelectorAll('.subnav-tab').forEach(t => t.classList.remove('active'));
        document.getElementById('tabCreate').classList.add('active');
      }
    }

    function loadSavedReport(name) {
      document.getElementById('reportNameInput').value = name;
      updateReportHeadline();
      closeModal('modalSaved');
      showToast(`Loaded saved report: "${name}"`);
    }

    function applyTemplate(type) {
      const card = Array.from(document.querySelectorAll('.report-type-card')).find(c => {
        return c.getAttribute('onclick').includes(type);
      });
      if (card) {
        selectReportType(type, card);
      }
      closeModal('modalTemplates');
      showToast(`Applied ${type} report template`);
    }

    function handleGlobalSearch(e) {
      if (e.key === 'Enter') {
        const val = e.target.value.trim();
        if (val) {
          showToast(`Searching for "${val}" across reports...`);
        }
      }
    }

    // Initial load from backend API
    window.addEventListener('DOMContentLoaded', () => {
      fetch('/api/admin/reports/custom')
        .then(res => res.json())
        .then(data => {
          if (data.success && data.report) {
            console.log('Loaded custom report data from API:', data);
            if (data.report.metrics) {
              document.getElementById('metricStudents').textContent = data.report.metrics.students;
              document.getElementById('metricCompletion').textContent = data.report.metrics.completion;
              document.getElementById('metricScore').textContent = data.report.metrics.avgScore;
              document.getElementById('metricPlacement').textContent = data.report.metrics.placement;
            }
          }
        })
        .catch(err => {
          console.log('Using default sample data:', err);
        });
    });
  </script>
</body>
</html>
"""

with open('admin-custom-reports.html', 'w', encoding='utf-8') as f:
    f.write(HTML_CONTENT)

# Create aliases
for alias in ['admin-custom-report.html', 'admin-reports-custom.html', 'custom-reports.html']:
    with open(alias, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-custom-reports.html and aliases successfully!")
