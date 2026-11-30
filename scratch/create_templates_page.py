import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Templates | Edurup Learning</title>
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
      --pink: #EC4899;
      --pink-light: #FCE7F3;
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

    /* ---------------- MAIN CONTENT ---------------- */
    main.main-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
      background: #F8FAFC;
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
      width: 440px;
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
      background: transparent;
      border: none;
      color: #64748b;
      font-size: 17px;
      cursor: pointer;
      padding: 6px;
      border-radius: 8px;
      transition: color 0.15s;
    }

    .notification-btn:hover {
      color: var(--text-main);
    }

    .notif-badge {
      position: absolute;
      top: 4px;
      right: 4px;
      width: 8px;
      height: 8px;
      background: #ef4444;
      border-radius: 50%;
      border: 2px solid #ffffff;
    }

    .admin-profile-chip {
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 10px;
      transition: background 0.15s;
    }

    .admin-profile-chip:hover {
      background: #f1f5f9;
    }

    .admin-avatar-initials {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      background: #8b5cf6;
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      font-weight: 700;
    }

    .admin-chip-info {
      display: flex;
      flex-direction: column;
    }

    .admin-chip-name {
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.2;
    }

    .admin-chip-role {
      font-size: 11px;
      color: var(--text-muted);
    }

    /* ---------------- PAGE BODY CONTAINER ---------------- */
    .page-container {
      padding: 24px 32px 60px;
      max-width: 1440px;
      width: 100%;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }

    /* Breadcrumbs */
    .breadcrumb-nav {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .breadcrumb-nav a {
      color: var(--text-muted);
      text-decoration: none;
      transition: color 0.15s;
    }

    .breadcrumb-nav a:hover {
      color: var(--primary);
    }

    .breadcrumb-nav i {
      font-size: 10px;
      color: #cbd5e1;
    }

    .breadcrumb-nav span.current {
      color: var(--text-main);
      font-weight: 600;
    }

    /* Page Header */
    .page-header {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 20px;
      flex-wrap: wrap;
    }

    .header-titles h1 {
      font-size: 24px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      margin-bottom: 4px;
    }

    .header-titles p {
      font-size: 13.5px;
      color: var(--text-muted);
      font-weight: 400;
    }

    .btn-create-template {
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      background: var(--primary);
      border: 1px solid var(--primary);
      border-radius: 8px;
      font-size: 13.5px;
      font-weight: 700;
      color: #ffffff;
      cursor: pointer;
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
      transition: all 0.2s;
    }

    .btn-create-template:hover {
      background: var(--primary-hover);
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
    }

    /* Subnav Tabs */
    .subnav-tabs {
      display: flex;
      align-items: center;
      gap: 8px;
      border-bottom: 1px solid #e2e8f0;
      padding-bottom: 12px;
      overflow-x: auto;
    }

    .tab-pill {
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 8px 16px;
      border-radius: 20px;
      font-size: 13px;
      font-weight: 600;
      color: var(--text-muted);
      background: transparent;
      border: none;
      cursor: pointer;
      text-decoration: none;
      white-space: nowrap;
      transition: all 0.15s;
    }

    .tab-pill i {
      font-size: 12px;
    }

    .tab-pill:hover {
      color: var(--text-main);
      background: #f1f5f9;
    }

    .tab-pill.active {
      background: var(--primary);
      color: #ffffff;
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }

    /* ---------------- 5 KPI CARDS ---------------- */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 14px;
    }

    @media (max-width: 1100px) {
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
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      display: flex;
      align-items: center;
      gap: 14px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: transform 0.2s, box-shadow 0.2s;
    }

    .kpi-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }

    .kpi-icon-box {
      width: 42px;
      height: 42px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      flex-shrink: 0;
    }

    .kpi-info {
      display: flex;
      flex-direction: column;
      gap: 2px;
    }

    .kpi-val {
      font-size: 20px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1.1;
      letter-spacing: -0.02em;
    }

    .kpi-label {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
      line-height: 1.2;
    }

    /* ---------------- MAIN SPLIT 2 COLUMNS ---------------- */
    .split-layout {
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 18px;
      align-items: start;
    }

    @media (max-width: 1080px) {
      .split-layout {
        grid-template-columns: 1fr;
      }
    }

    /* Left Card: Template Library */
    .library-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .library-head {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
    }

    .library-head i {
      color: #8B5CF6;
      font-size: 16px;
    }

    .library-head h3 {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .search-filter-row {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
    }

    .search-input-wrap {
      flex: 1;
      display: flex;
      align-items: center;
      gap: 8px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 7px 12px;
    }

    .search-input-wrap i {
      color: #94a3b8;
      font-size: 12px;
    }

    .search-input-wrap input {
      border: none;
      background: transparent;
      outline: none;
      font-size: 12.5px;
      color: var(--text-main);
      width: 100%;
    }

    .type-select {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 7px 12px;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
      outline: none;
      cursor: pointer;
    }

    .table-responsive {
      overflow-x: auto;
      margin: 0 -20px;
      padding: 0 20px;
    }

    table.templates-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }

    table.templates-table th {
      padding: 10px 12px;
      font-size: 11px;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      border-bottom: 1px solid #e2e8f0;
      background: #f8fafc;
      white-space: nowrap;
    }

    table.templates-table td {
      padding: 11px 12px;
      font-size: 12.5px;
      color: var(--text-main);
      border-bottom: 1px solid #f1f5f9;
      vertical-align: middle;
      white-space: nowrap;
      cursor: pointer;
      transition: background 0.15s;
    }

    table.templates-table tr:hover td {
      background: #f8fafc;
    }

    table.templates-table tr.selected-row td {
      background: #EFF6FF !important;
    }

    .tpl-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .tpl-icon-box {
      width: 28px;
      height: 28px;
      border-radius: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      flex-shrink: 0;
    }

    .tpl-name-bold {
      font-weight: 600;
      color: var(--text-main);
      font-size: 12.5px;
    }

    .type-pill {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
    }

    .type-pill-cert {
      background: #EFF6FF;
      color: #2563EB;
    }

    .type-pill-intern {
      background: #F3E8FF;
      color: #7E22CE;
    }

    .type-pill-exp {
      background: #FEF3C7;
      color: #B45309;
    }

    .type-pill-lor {
      background: #FFFBEB;
      color: #D97706;
    }

    .status-pill-active {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 700;
      background: #DCFCE7;
      color: #16A34A;
    }

    .status-pill-draft {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 700;
      background: #FEF3C7;
      color: #D97706;
    }

    .actions-group {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .icon-action-btn {
      width: 24px;
      height: 24px;
      border-radius: 4px;
      background: transparent;
      border: none;
      color: #64748b;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11.5px;
      transition: all 0.15s;
    }

    .icon-action-btn:hover {
      background: #e2e8f0;
      color: var(--text-main);
    }

    .table-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      padding-top: 12px;
      border-top: 1px solid #f1f5f9;
      font-size: 12px;
      color: var(--text-muted);
    }

    .pag-wrap {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .pag-btn {
      width: 26px;
      height: 26px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      color: var(--text-main);
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
    }

    .pag-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #ffffff;
    }

    /* Right Column: Preview & Actions */
    .right-preview-col {
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .preview-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .preview-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
    }

    .preview-title-left {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .preview-title-left i {
      color: #8B5CF6;
      font-size: 16px;
    }

    .preview-title-left h3 {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }

    .preview-actions-right {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .btn-edit-tpl {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
      font-size: 12px;
      font-weight: 600;
      color: #2563EB;
      cursor: pointer;
      transition: all 0.15s;
    }

    .btn-edit-tpl:hover {
      background: #eff6ff;
      border-color: #bfdbfe;
    }

    /* ---------------- CERTIFICATE CANVAS ---------------- */
    .cert-frame-outer {
      position: relative;
      background: #ffffff;
      border: 8px double #1E3A8A;
      border-radius: 8px;
      padding: 24px 20px;
      text-align: center;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
      overflow: hidden;
      min-height: 380px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    /* Corner Ornate Accents */
    .cert-corner-tl, .cert-corner-tr, .cert-corner-bl, .cert-corner-br {
      position: absolute;
      width: 48px;
      height: 48px;
      border: 2px solid #D97706;
      pointer-events: none;
    }

    .cert-corner-tl {
      top: 6px;
      left: 6px;
      border-right: none;
      border-bottom: none;
      border-top-left-radius: 4px;
    }

    .cert-corner-tr {
      top: 6px;
      right: 6px;
      border-left: none;
      border-bottom: none;
      border-top-right-radius: 4px;
    }

    .cert-corner-bl {
      bottom: 6px;
      left: 6px;
      border-right: none;
      border-top: none;
      border-bottom-left-radius: 4px;
    }

    .cert-corner-br {
      bottom: 6px;
      right: 6px;
      border-left: none;
      border-top: none;
      border-bottom-right-radius: 4px;
    }

    .cert-brand {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2px;
      margin-bottom: 12px;
    }

    .cert-logo-box {
      width: 32px;
      height: 32px;
      background: linear-gradient(135deg, #2563EB, #1D4ED8);
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #ffffff;
      font-weight: 800;
      font-size: 16px;
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.3);
    }

    .cert-brand-name {
      font-size: 14px;
      font-weight: 800;
      color: #0F172A;
      margin-top: 2px;
    }

    .cert-brand-sub {
      font-size: 9.5px;
      color: #64748B;
      font-weight: 500;
      letter-spacing: 0.05em;
    }

    .cert-main-title {
      font-family: 'Playfair Display', serif;
      font-size: 24px;
      font-weight: 700;
      color: #0F172A;
      letter-spacing: 0.02em;
      margin-bottom: 8px;
    }

    .cert-subtitle {
      font-size: 12px;
      font-style: italic;
      color: #64748B;
      margin-bottom: 6px;
    }

    .cert-student-name {
      font-family: 'Playfair Display', serif;
      font-size: 26px;
      font-weight: 800;
      color: #1E3A8A;
      margin: 4px 0 6px;
      letter-spacing: 0.02em;
    }

    .cert-statement {
      font-size: 12px;
      color: #475569;
      margin-bottom: 4px;
    }

    .cert-course-name {
      font-size: 15px;
      font-weight: 800;
      color: #0F172A;
      margin-bottom: 2px;
    }

    .cert-subtext-honors {
      font-size: 11.5px;
      font-style: italic;
      color: #64748B;
      margin-bottom: 8px;
    }

    .cert-meta-info {
      font-size: 10.5px;
      color: #64748B;
      font-weight: 600;
      margin-bottom: 16px;
    }

    .cert-sign-grid {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      padding: 0 16px;
      margin-top: auto;
    }

    .cert-sign-box {
      display: flex;
      flex-direction: column;
      align-items: center;
      width: 120px;
    }

    .cert-sign-script {
      font-family: 'Great Vibes', cursive;
      font-size: 22px;
      color: #1E3A8A;
      line-height: 1;
      margin-bottom: 2px;
    }

    .cert-sign-line {
      width: 100%;
      height: 1px;
      background: #94A3B8;
      margin-bottom: 4px;
    }

    .cert-sign-name {
      font-size: 11px;
      font-weight: 700;
      color: #0F172A;
    }

    .cert-sign-title {
      font-size: 9.5px;
      color: #64748B;
    }

    /* Golden Seal in center */
    .cert-gold-seal {
      width: 54px;
      height: 54px;
      border-radius: 50%;
      background: radial-gradient(circle, #FDE68A 0%, #F59E0B 70%, #B45309 100%);
      box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      border: 2px solid #FFFBEB;
    }

    .cert-gold-seal::after {
      content: '★';
      font-size: 20px;
      color: #78350F;
    }

    .cert-ribbon-left, .cert-ribbon-right {
      position: absolute;
      top: 42px;
      width: 12px;
      height: 22px;
      background: #D97706;
      z-index: -1;
    }

    .cert-ribbon-left {
      left: 14px;
      transform: rotate(18deg);
      clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 80%, 0 100%);
    }

    .cert-ribbon-right {
      right: 14px;
      transform: rotate(-18deg);
      clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 80%, 0 100%);
    }

    /* Template Actions Card */
    .actions-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .actions-head {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
    }

    .actions-head i {
      color: #8B5CF6;
      font-size: 15px;
    }

    .actions-head h3 {
      font-size: 14px;
      font-weight: 700;
      color: var(--text-main);
    }

    .action-buttons-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .btn-act-primary {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 9px 18px;
      border-radius: 8px;
      background: #2563EB;
      color: #ffffff;
      font-size: 12.5px;
      font-weight: 700;
      border: none;
      cursor: pointer;
      box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
      transition: all 0.15s;
    }

    .btn-act-primary:hover {
      background: #1D4ED8;
    }

    .btn-act-outline {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 9px 16px;
      border-radius: 8px;
      background: #ffffff;
      color: var(--text-main);
      font-size: 12.5px;
      font-weight: 600;
      border: 1px solid #e2e8f0;
      cursor: pointer;
      transition: all 0.15s;
    }

    .btn-act-outline:hover {
      background: #f8fafc;
      border-color: #cbd5e1;
    }

    .btn-act-outline i {
      font-size: 12px;
      color: #64748b;
    }

    /* ---------------- MODALS ---------------- */
    .modal-backdrop {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(15, 23, 42, 0.6);
      backdrop-filter: blur(4px);
      z-index: 1000;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    .modal-backdrop.open {
      display: flex;
    }

    .modal-box {
      background: #ffffff;
      border-radius: 16px;
      width: 100%;
      max-width: 580px;
      max-height: 90vh;
      overflow-y: auto;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
      animation: modalFadeIn 0.2s ease-out;
    }

    @keyframes modalFadeIn {
      from { opacity: 0; transform: scale(0.97); }
      to { opacity: 1; transform: scale(1); }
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
      font-weight: 800;
      color: var(--text-main);
    }

    .modal-close-btn {
      background: transparent;
      border: none;
      color: #94a3b8;
      font-size: 18px;
      cursor: pointer;
      transition: color 0.15s;
    }

    .modal-close-btn:hover {
      color: var(--text-main);
    }

    .modal-body {
      padding: 24px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .modal-footer {
      padding: 16px 24px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 10px;
      background: #f8fafc;
      border-bottom-left-radius: 16px;
      border-bottom-right-radius: 16px;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .form-group label {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-main);
    }

    .form-group input, .form-group select, .form-group textarea {
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      color: var(--text-main);
      outline: none;
      background: #ffffff;
    }

    .form-group input:focus, .form-group select:focus, .form-group textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.12);
    }

    /* Toast Notification */
    #toastBox {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #0f172a;
      color: #ffffff;
      padding: 12px 20px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 10px;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
      z-index: 2000;
      opacity: 0;
      transform: translateY(10px);
      pointer-events: none;
      transition: all 0.25s ease;
    }

    #toastBox.show {
      opacity: 1;
      transform: translateY(0);
      pointer-events: auto;
    }

    #toastBox i {
      color: #10B981;
    }
  </style>
</head>
<body>

  <!-- ================= SIDEBAR ================= -->
  <!-- Unified automatically by unify_admin_sidebar.py -->
  <aside class="sidebar" id="adminSidebar"></aside>

  <!-- ================= MAIN CONTENT ================= -->
  <main class="main-content">
    <!-- Topbar -->
    <header class="topbar">
      <div class="top-search-wrap">
        <i class="fa-solid fa-magnifying-glass"></i>
        <input type="text" id="globalReportSearch" placeholder="Search students, templates, certificates, LOR..." oninput="onGlobalSearch(this.value)">
      </div>

      <div class="top-right-actions">
        <button class="notification-btn" title="Notifications" onclick="showToast('No new notifications')">
          <i class="fa-regular fa-bell"></i>
          <span class="notif-badge"></span>
        </button>

        <div class="admin-profile-chip" onclick="showToast('Logged in as Super Admin')">
          <div class="admin-avatar-initials">AD</div>
          <div class="admin-chip-info">
            <span class="admin-chip-name">Admin</span>
            <span class="admin-chip-role">Super Admin</span>
          </div>
          <i class="fa-solid fa-chevron-down" style="font-size: 11px; color: #94a3b8; margin-left: 4px;"></i>
        </div>
      </div>
    </header>

    <!-- Page Body -->
    <div class="page-container">
      <!-- Breadcrumbs -->
      <nav class="breadcrumb-nav">
        <a href="admin-dashboard.html">Dashboard</a>
        <i class="fa-solid fa-chevron-right"></i>
        <span>Certificates & LOR</span>
        <i class="fa-solid fa-chevron-right"></i>
        <span class="current">Templates</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header">
        <div class="header-titles">
          <h1>Templates</h1>
          <p>Create and manage customizable templates for certificates, LORs, internship and experience letters.</p>
        </div>

        <button class="btn-create-template" onclick="openCreateModal()">
          <i class="fa-solid fa-plus"></i>
          <span>Create Template</span>
        </button>
      </div>

      <!-- Subnav Tabs -->
      <div class="subnav-tabs">
        <button class="tab-pill active" onclick="switchFilterTab('All', this)">
          <i class="fa-solid fa-star"></i>
          <span>All Templates (8)</span>
        </button>
        <button class="tab-pill" onclick="switchFilterTab('Certificate', this)">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>Certificate Templates (3)</span>
        </button>
        <button class="tab-pill" onclick="switchFilterTab('LOR', this)">
          <i class="fa-solid fa-star"></i>
          <span>LOR Templates (2)</span>
        </button>
        <button class="tab-pill" onclick="switchFilterTab('Internship', this)">
          <i class="fa-solid fa-briefcase"></i>
          <span>Internship Templates (2)</span>
        </button>
        <button class="tab-pill" onclick="switchFilterTab('Experience', this)">
          <i class="fa-solid fa-file-lines"></i>
          <span>Experience Letter (1)</span>
        </button>
      </div>

      <!-- 5 KPI Cards -->
      <div class="kpi-grid">
        <!-- Card 1: Total Templates -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #F3E8FF; color: #7E22CE;">
            <i class="fa-solid fa-layer-group"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-val" id="kpiTotalTemplates">8</div>
            <div class="kpi-label">Total Templates</div>
          </div>
        </div>

        <!-- Card 2: Certificate Templates -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #DCFCE7; color: #16A34A;">
            <i class="fa-solid fa-circle-check"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-val" id="kpiCertTemplates">3</div>
            <div class="kpi-label">Certificate Templates</div>
          </div>
        </div>

        <!-- Card 3: LOR Templates -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FEF3C7; color: #D97706;">
            <i class="fa-solid fa-star"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-val" id="kpiLORTemplates">2</div>
            <div class="kpi-label">LOR Templates</div>
          </div>
        </div>

        <!-- Card 4: Internship Templates -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #DBEAFE; color: #2563EB;">
            <i class="fa-solid fa-briefcase"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-val" id="kpiInternTemplates">2</div>
            <div class="kpi-label">Internship Templates</div>
          </div>
        </div>

        <!-- Card 5: Experience Letter Template -->
        <div class="kpi-card">
          <div class="kpi-icon-box" style="background: #FCE7F3; color: #DB2777;">
            <i class="fa-solid fa-file-lines"></i>
          </div>
          <div class="kpi-info">
            <div class="kpi-val" id="kpiExpTemplates">1</div>
            <div class="kpi-label">Experience Letter Template</div>
          </div>
        </div>
      </div>

      <!-- Main Split Layout -->
      <div class="split-layout">
        <!-- Left: Template Library Table -->
        <div class="library-card">
          <div class="library-head">
            <i class="fa-solid fa-layer-group"></i>
            <h3>Template Library</h3>
          </div>

          <div class="search-filter-row">
            <div class="search-input-wrap">
              <i class="fa-solid fa-magnifying-glass"></i>
              <input type="text" id="tableSearchInput" placeholder="Search templates..." oninput="onSearchInput(this.value)">
            </div>
            <select id="typeFilterSelect" class="type-select" onchange="onTypeSelectChange(this.value)">
              <option value="All">All Types</option>
              <option value="Certificate">Certificate</option>
              <option value="Internship">Internship</option>
              <option value="Experience">Experience</option>
              <option value="LOR">LOR</option>
            </select>
          </div>

          <div class="table-responsive">
            <table class="templates-table">
              <thead>
                <tr>
                  <th style="width: 28px;">#</th>
                  <th>Template Name</th>
                  <th>Type</th>
                  <th>Last Updated</th>
                  <th>Status</th>
                  <th style="text-align: center;">Actions</th>
                </tr>
              </thead>
              <tbody id="templatesTableBody">
                <!-- Dynamically populated rows -->
              </tbody>
            </table>
          </div>

          <div class="table-footer">
            <div id="tableCountLabel">Showing 1 to 8 of 8 templates</div>
            <div class="pag-wrap">
              <button class="pag-btn" disabled><i class="fa-solid fa-chevron-left"></i></button>
              <button class="pag-btn active">1</button>
              <button class="pag-btn" disabled><i class="fa-solid fa-chevron-right"></i></button>
            </div>
          </div>
        </div>

        <!-- Right: Template Preview & Actions -->
        <div class="right-preview-col">
          <!-- Template Preview Card -->
          <div class="preview-card">
            <div class="preview-head">
              <div class="preview-title-left">
                <i class="fa-solid fa-eye"></i>
                <h3>Template Preview</h3>
              </div>
              <div class="preview-actions-right">
                <button class="btn-edit-tpl" onclick="openEditModal()">
                  <i class="fa-solid fa-pen"></i>
                  <span>Edit Template</span>
                </button>
                <button class="icon-action-btn" title="More options" onclick="showToast('Template options')">
                  <i class="fa-solid fa-ellipsis-vertical"></i>
                </button>
              </div>
            </div>

            <!-- Certificate Canvas -->
            <div class="cert-frame-outer" id="certCanvas">
              <!-- Corner Ornate Accents -->
              <div class="cert-corner-tl"></div>
              <div class="cert-corner-tr"></div>
              <div class="cert-corner-bl"></div>
              <div class="cert-corner-br"></div>

              <div>
                <!-- Brand Header -->
                <div class="cert-brand">
                  <div class="cert-logo-box">E</div>
                  <div class="cert-brand-name">Edurup Learning</div>
                  <div class="cert-brand-sub">Learn • Practice • Internship</div>
                </div>

                <!-- Titles -->
                <div class="cert-main-title" id="previewTitle">Certificate of Completion</div>
                <div class="cert-subtitle">This is to certify that</div>

                <!-- Student Name -->
                <div class="cert-student-name" id="previewStudent">Ananya Kumar</div>

                <!-- Text & Course -->
                <div class="cert-statement" id="previewStatement">has successfully completed the</div>
                <div class="cert-course-name" id="previewCourse">Data Analytics Course</div>
                <div class="cert-subtext-honors" id="previewSubtext">with distinction.</div>

                <div class="cert-meta-info" id="previewDuration">Duration: 4 Months | Completed on: Nov 14, 2026</div>
              </div>

              <!-- Signatories Row -->
              <div class="cert-sign-grid">
                <!-- Left Signatory -->
                <div class="cert-sign-box">
                  <div class="cert-sign-script" id="previewDirectorScript">Rupesh Kumar</div>
                  <div class="cert-sign-line"></div>
                  <div class="cert-sign-name" id="previewDirectorName">Rupesh Kumar</div>
                  <div class="cert-sign-title" id="previewDirectorTitle">Director</div>
                </div>

                <!-- Golden Center Seal -->
                <div class="cert-gold-seal">
                  <div class="cert-ribbon-left"></div>
                  <div class="cert-ribbon-right"></div>
                </div>

                <!-- Right Signatory -->
                <div class="cert-sign-box">
                  <div class="cert-sign-script" id="previewSignatoryScript">Sirija Devi</div>
                  <div class="cert-sign-line"></div>
                  <div class="cert-sign-name" id="previewSignatoryName">Sirija Devi</div>
                  <div class="cert-sign-title" id="previewSignatoryTitle">Authorized Signatory</div>
                </div>
              </div>
            </div>
          </div>

          <!-- Template Actions Card -->
          <div class="actions-card">
            <div class="actions-head">
              <i class="fa-solid fa-gear"></i>
              <h3>Template Actions</h3>
            </div>
            <div class="action-buttons-row">
              <button class="btn-act-primary" onclick="useActiveTemplate()">
                <i class="fa-solid fa-check"></i>
                <span>Use Template</span>
              </button>
              <button class="btn-act-outline" onclick="duplicateActiveTemplate()">
                <i class="fa-solid fa-copy"></i>
                <span>Duplicate</span>
              </button>
              <button class="btn-act-outline" onclick="openEditModal()">
                <i class="fa-solid fa-pen-to-square"></i>
                <span>Edit Design</span>
              </button>
              <button class="btn-act-outline" onclick="downloadTemplatePDF()">
                <i class="fa-solid fa-download"></i>
                <span>Download</span>
              </button>
            </div>
          </div>
        </div>
      </div>

    </div>
  </main>

  <!-- ================= MODALS ================= -->
  <!-- Create Template Modal -->
  <div class="modal-backdrop" id="createModal">
    <div class="modal-box">
      <div class="modal-header">
        <h3>Create New Template</h3>
        <button class="modal-close-btn" onclick="closeModal('createModal')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Template Name *</label>
          <input type="text" id="newTplName" placeholder="e.g. Masterclass Distinction Certificate">
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Template Type *</label>
            <select id="newTplType">
              <option value="Certificate">Certificate</option>
              <option value="Internship">Internship</option>
              <option value="Experience">Experience</option>
              <option value="LOR">LOR</option>
            </select>
          </div>
          <div class="form-group">
            <label>Theme Style</label>
            <select id="newTplTheme">
              <option value="Classic Gold">Classic Gold</option>
              <option value="Modern Minimal">Modern Minimal</option>
              <option value="Corporate Blue">Corporate Blue</option>
              <option value="Academic Seal">Academic Seal</option>
            </select>
          </div>
        </div>
        <div class="form-group">
          <label>Certificate Heading</label>
          <input type="text" id="newTplTitle" value="Certificate of Completion">
        </div>
        <div class="form-group">
          <label>Sample Program / Course</label>
          <input type="text" id="newTplCourse" value="Full Stack Cloud Architect Track">
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>First Signatory</label>
            <input type="text" id="newTplDirector" value="Rupesh Kumar (Director)">
          </div>
          <div class="form-group">
            <label>Second Signatory</label>
            <input type="text" id="newTplSignatory" value="Sirija Devi (Authorized Signatory)">
          </div>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-act-outline" onclick="closeModal('createModal')">Cancel</button>
        <button class="btn-act-primary" onclick="submitCreateTemplate()"><i class="fa-solid fa-plus"></i> Save & Publish</button>
      </div>
    </div>
  </div>

  <!-- Edit Template Modal -->
  <div class="modal-backdrop" id="editModal">
    <div class="modal-box">
      <div class="modal-header">
        <h3>Edit Template Configuration</h3>
        <button class="modal-close-btn" onclick="closeModal('editModal')"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Template Title</label>
          <input type="text" id="editTplTitle">
        </div>
        <div class="form-group">
          <label>Sample Course Name</label>
          <input type="text" id="editTplCourse">
        </div>
        <div class="form-group">
          <label>Completion Note / Subtext</label>
          <input type="text" id="editTplSubtext">
        </div>
        <div class="form-group">
          <label>Duration Statement</label>
          <input type="text" id="editTplDuration">
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Director Name</label>
            <input type="text" id="editTplDirector">
          </div>
          <div class="form-group">
            <label>Signatory Name</label>
            <input type="text" id="editTplSignatory">
          </div>
        </div>
      </div>
      <div class="modal-footer">
        <button class="btn-act-outline" onclick="closeModal('editModal')">Cancel</button>
        <button class="btn-act-primary" onclick="submitEditTemplate()"><i class="fa-solid fa-check"></i> Apply Changes</button>
      </div>
    </div>
  </div>

  <!-- Toast Notification -->
  <div id="toastBox">
    <i class="fa-solid fa-circle-check"></i>
    <span id="toastMessage">Action completed successfully</span>
  </div>

  <script>
    // State
    let templatesData = [];
    let filteredTemplates = [];
    let selectedTemplate = null;

    // Fallback Data matching screenshot
    const defaultTemplates = [
      {
        order: 1,
        templateName: 'Course Completion Certificate',
        templateType: 'Certificate',
        lastUpdated: 'Nov 14, 2026',
        status: 'Active',
        icon: 'fa-graduation-cap',
        iconColor: '#2563EB',
        theme: 'Classic Gold',
        title: 'Certificate of Completion',
        sampleStudent: 'Ananya Kumar',
        sampleCourse: 'Data Analytics Course',
        sampleText: 'has successfully completed the',
        sampleSubtext: 'with distinction.',
        sampleDuration: 'Duration: 4 Months | Completed on: Nov 14, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Authorized Signatory'
      },
      {
        order: 2,
        templateName: 'Advanced Course Certificate',
        templateType: 'Certificate',
        lastUpdated: 'Nov 10, 2026',
        status: 'Active',
        icon: 'fa-graduation-cap',
        iconColor: '#2563EB',
        theme: 'Modern Minimal',
        title: 'Advanced Certificate of Mastery',
        sampleStudent: 'Rahul Sharma',
        sampleCourse: 'Full Stack Engineering Track',
        sampleText: 'has demonstrated exemplary mastery in',
        sampleSubtext: 'and achieved Grade A+.',
        sampleDuration: 'Duration: 6 Months | Completed on: Nov 10, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Academic Head'
      },
      {
        order: 3,
        templateName: 'Internship Completion Certificate',
        templateType: 'Internship',
        lastUpdated: 'Nov 08, 2026',
        status: 'Active',
        icon: 'fa-certificate',
        iconColor: '#8B5CF6',
        theme: 'Corporate Blue',
        title: 'Certificate of Internship',
        sampleStudent: 'Priya Verma',
        sampleCourse: 'Software Development Internship',
        sampleText: 'has satisfactorily completed an intensive internship program in',
        sampleSubtext: 'delivering impactful real-world client modules.',
        sampleDuration: 'Duration: 3 Months | Completed on: Nov 08, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Industry Mentor'
      },
      {
        order: 4,
        templateName: 'Internship Experience Letter',
        templateType: 'Experience',
        lastUpdated: 'Nov 08, 2026',
        status: 'Active',
        icon: 'fa-file-lines',
        iconColor: '#F59E0B',
        theme: 'Executive Letterhead',
        title: 'Internship Experience Letter',
        sampleStudent: 'Vikram Kumar',
        sampleCourse: 'Digital Marketing & Growth Associate',
        sampleText: 'has successfully served with our corporate technology division as an',
        sampleSubtext: 'demonstrating remarkable professional acumen and work ethics.',
        sampleDuration: 'Period: Aug 01, 2026 to Nov 08, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Managing Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Human Resources'
      },
      {
        order: 5,
        templateName: 'Letter of Recommendation (LOR)',
        templateType: 'LOR',
        lastUpdated: 'Nov 05, 2026',
        status: 'Active',
        icon: 'fa-star',
        iconColor: '#F59E0B',
        theme: 'Academic Seal',
        title: 'Letter of Recommendation',
        sampleStudent: 'Sneha Murthy',
        sampleCourse: 'Advanced Python & Data Architecture',
        sampleText: 'is hereby formally recommended for advanced academic and career pursuits in',
        sampleSubtext: 'ranking among the top 5% of student cohorts.',
        sampleDuration: 'Academic Cohort: Nov 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Academic Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Lead Research Faculty'
      },
      {
        order: 6,
        templateName: 'Project / Capstone LOR',
        templateType: 'LOR',
        lastUpdated: 'Nov 05, 2026',
        status: 'Active',
        icon: 'fa-star',
        iconColor: '#F59E0B',
        theme: 'Capstone Distinction',
        title: 'Capstone Project Recommendation',
        sampleStudent: 'Arjun Das',
        sampleCourse: 'Enterprise AI & Machine Learning Pipeline',
        sampleText: 'has architected and executed the end-to-end Capstone Project in',
        sampleSubtext: 'exhibiting senior-grade system design capabilities.',
        sampleDuration: 'Delivered on: Nov 05, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director of Technology',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Chief Project Evaluator'
      },
      {
        order: 7,
        templateName: 'Data Science Certificate (Branded)',
        templateType: 'Certificate',
        lastUpdated: 'Nov 01, 2026',
        status: 'Active',
        icon: 'fa-graduation-cap',
        iconColor: '#2563EB',
        theme: 'Data Prestige',
        title: 'Specialized Certificate in Data Science',
        sampleStudent: 'Neha Kulkarni',
        sampleCourse: 'Data Science & Predictive Modeling',
        sampleText: 'has fulfilled all theoretical and practicum credentials in',
        sampleSubtext: 'with highest distinction and honors.',
        sampleDuration: 'Duration: 5 Months | Completed on: Nov 01, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Chief Data Mentor'
      },
      {
        order: 8,
        templateName: 'Digital Marketing Certificate',
        templateType: 'Certificate',
        lastUpdated: 'Oct 28, 2026',
        status: 'Draft',
        icon: 'fa-graduation-cap',
        iconColor: '#2563EB',
        theme: 'Creative Modern',
        title: 'Certificate of Digital Marketing Mastery',
        sampleStudent: 'Rohit Singh',
        sampleCourse: 'Digital Marketing & Growth Strategies',
        sampleText: 'has completed the foundational and advanced curriculum for',
        sampleSubtext: 'pending final capstone audit.',
        sampleDuration: 'Draft Edition | Oct 28, 2026',
        directorName: 'Rupesh Kumar',
        directorTitle: 'Director',
        signatoryName: 'Sirija Devi',
        signatoryTitle: 'Creative Director'
      }
    ];

    document.addEventListener('DOMContentLoaded', () => {
      fetchTemplates();
    });

    // Fetch from backend API or fallback
    async function fetchTemplates() {
      try {
        const res = await fetch('/api/admin/templates');
        const json = await res.json();
        if (json.success && json.templates && json.templates.length > 0) {
          templatesData = json.templates;
          updateKPIs(json.kpis);
        } else {
          templatesData = defaultTemplates;
        }
      } catch (err) {
        console.warn('Using default templates data:', err);
        templatesData = defaultTemplates;
      }
      filteredTemplates = [...templatesData];
      selectedTemplate = filteredTemplates[0];
      renderTemplatesTable();
      renderPreview();
    }

    function updateKPIs(kpis) {
      if (!kpis) return;
      document.getElementById('kpiTotalTemplates').textContent = kpis.totalTemplates || 8;
      document.getElementById('kpiCertTemplates').textContent = kpis.certificateTemplates || 3;
      document.getElementById('kpiLORTemplates').textContent = kpis.lorTemplates || 2;
      document.getElementById('kpiInternTemplates').textContent = kpis.internshipTemplates || 2;
      document.getElementById('kpiExpTemplates').textContent = kpis.experienceTemplates || 1;
    }

    // Render Table
    function renderTemplatesTable() {
      const tbody = document.getElementById('templatesTableBody');
      tbody.innerHTML = '';

      if (filteredTemplates.length === 0) {
        tbody.innerHTML = `<tr><td colspan="6" style="text-align: center; padding: 24px; color: #94a3b8;">No matching templates found.</td></tr>`;
        document.getElementById('tableCountLabel').textContent = 'Showing 0 of 0 templates';
        return;
      }

      document.getElementById('tableCountLabel').textContent = `Showing 1 to ${filteredTemplates.length} of ${templatesData.length} templates`;

      filteredTemplates.forEach((t, idx) => {
        let typePill = '';
        if (t.templateType === 'Certificate') {
          typePill = `<span class="type-pill type-pill-cert">Certificate</span>`;
        } else if (t.templateType === 'Internship') {
          typePill = `<span class="type-pill type-pill-intern">Internship</span>`;
        } else if (t.templateType === 'Experience') {
          typePill = `<span class="type-pill type-pill-exp">Experience</span>`;
        } else {
          typePill = `<span class="type-pill type-pill-lor">LOR</span>`;
        }

        let statusPill = t.status === 'Active' 
          ? `<span class="status-pill-active">Active</span>` 
          : `<span class="status-pill-draft">Draft</span>`;

        const isSelected = selectedTemplate && (selectedTemplate.order === t.order || selectedTemplate._id === t._id);

        const tr = document.createElement('tr');
        if (isSelected) tr.classList.add('selected-row');

        tr.onclick = (e) => {
          if (e.target.closest('.icon-action-btn')) return;
          selectTemplate(t);
        };

        tr.innerHTML = `
          <td style="font-weight: 600; color: #64748b;">${t.order || (idx + 1)}</td>
          <td>
            <div class="tpl-cell">
              <div class="tpl-icon-box" style="color: ${t.iconColor || '#2563EB'};">
                <i class="fa-solid ${t.icon || 'fa-graduation-cap'}"></i>
              </div>
              <span class="tpl-name-bold">${t.templateName}</span>
            </div>
          </td>
          <td>${typePill}</td>
          <td style="color: #64748b;">${t.lastUpdated}</td>
          <td>${statusPill}</td>
          <td style="text-align: center;">
            <div class="actions-group" style="justify-content: center;">
              <button class="icon-action-btn" title="Edit Template" onclick="openEditModalFor('${t._id || t.order}')">
                <i class="fa-solid fa-pen" style="color: #2563EB;"></i>
              </button>
              <button class="icon-action-btn" title="Duplicate Template" onclick="duplicateTemplate('${t._id || t.order}')">
                <i class="fa-solid fa-copy" style="color: #64748b;"></i>
              </button>
              <button class="icon-action-btn" title="More Options" onclick="openTemplateOptions('${t._id || t.order}')">
                <i class="fa-solid fa-ellipsis-vertical"></i>
              </button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    // Select Template to Preview
    function selectTemplate(t) {
      selectedTemplate = t;
      renderTemplatesTable();
      renderPreview();
    }

    // Render Preview
    function renderPreview() {
      if (!selectedTemplate) return;
      const t = selectedTemplate;

      document.getElementById('previewTitle').textContent = t.title || 'Certificate of Completion';
      document.getElementById('previewStudent').textContent = t.sampleStudent || 'Ananya Kumar';
      document.getElementById('previewStatement').textContent = t.sampleText || 'has successfully completed the';
      document.getElementById('previewCourse').textContent = t.sampleCourse || 'Data Analytics Course';
      document.getElementById('previewSubtext').textContent = t.sampleSubtext || 'with distinction.';
      document.getElementById('previewDuration').textContent = t.sampleDuration || 'Duration: 4 Months | Completed on: Nov 14, 2026';
      
      document.getElementById('previewDirectorName').textContent = t.directorName || 'Rupesh Kumar';
      document.getElementById('previewDirectorScript').textContent = t.directorName || 'Rupesh Kumar';
      document.getElementById('previewDirectorTitle').textContent = t.directorTitle || 'Director';

      document.getElementById('previewSignatoryName').textContent = t.signatoryName || 'Sirija Devi';
      document.getElementById('previewSignatoryScript').textContent = t.signatoryName || 'Sirija Devi';
      document.getElementById('previewSignatoryTitle').textContent = t.signatoryTitle || 'Authorized Signatory';
    }

    // Tab Filter
    function switchFilterTab(typeKey, btnElement) {
      document.querySelectorAll('.tab-pill').forEach(b => b.classList.remove('active'));
      btnElement.classList.add('active');

      if (typeKey === 'All') {
        filteredTemplates = [...templatesData];
      } else if (typeKey === 'Internship') {
        filteredTemplates = templatesData.filter(t => t.templateType === 'Internship' || t.templateName.toLowerCase().includes('internship'));
      } else {
        filteredTemplates = templatesData.filter(t => t.templateType === typeKey);
      }

      if (filteredTemplates.length > 0) {
        selectedTemplate = filteredTemplates[0];
      }
      renderTemplatesTable();
      renderPreview();
      showToast(`Showing ${filteredTemplates.length} templates for ${typeKey}`);
    }

    // Search and Select Filter
    function onSearchInput(val) {
      const q = val.toLowerCase().trim();
      const typeVal = document.getElementById('typeFilterSelect').value;

      filteredTemplates = templatesData.filter(t => {
        const matchesQuery = t.templateName.toLowerCase().includes(q) || t.templateType.toLowerCase().includes(q);
        const matchesType = (typeVal === 'All' || t.templateType === typeVal);
        return matchesQuery && matchesType;
      });

      if (filteredTemplates.length > 0 && !filteredTemplates.includes(selectedTemplate)) {
        selectedTemplate = filteredTemplates[0];
      }
      renderTemplatesTable();
      renderPreview();
    }

    function onTypeSelectChange(val) {
      const q = document.getElementById('tableSearchInput').value.toLowerCase().trim();
      filteredTemplates = templatesData.filter(t => {
        const matchesType = (val === 'All' || t.templateType === val);
        const matchesQuery = !q || t.templateName.toLowerCase().includes(q);
        return matchesType && matchesQuery;
      });

      if (filteredTemplates.length > 0) {
        selectedTemplate = filteredTemplates[0];
      }
      renderTemplatesTable();
      renderPreview();
    }

    function onGlobalSearch(query) {
      document.getElementById('tableSearchInput').value = query;
      onSearchInput(query);
    }

    // Modal Actions
    function openModal(id) {
      document.getElementById(id).classList.add('open');
    }

    function closeModal(id) {
      document.getElementById(id).classList.remove('open');
    }

    function openCreateModal() {
      openModal('createModal');
    }

    function openEditModal() {
      if (!selectedTemplate) return;
      document.getElementById('editTplTitle').value = selectedTemplate.title;
      document.getElementById('editTplCourse').value = selectedTemplate.sampleCourse;
      document.getElementById('editTplSubtext').value = selectedTemplate.sampleSubtext;
      document.getElementById('editTplDuration').value = selectedTemplate.sampleDuration;
      document.getElementById('editTplDirector').value = selectedTemplate.directorName;
      document.getElementById('editTplSignatory').value = selectedTemplate.signatoryName;
      openModal('editModal');
    }

    function openEditModalFor(id) {
      const t = templatesData.find(item => item._id === id || String(item.order) === String(id));
      if (t) {
        selectedTemplate = t;
        renderPreview();
        renderTemplatesTable();
        openEditModal();
      }
    }

    function openTemplateOptions(id) {
      openEditModalFor(id);
    }

    async function submitCreateTemplate() {
      const name = document.getElementById('newTplName').value.trim();
      const type = document.getElementById('newTplType').value;
      const theme = document.getElementById('newTplTheme').value;
      const title = document.getElementById('newTplTitle').value.trim();
      const course = document.getElementById('newTplCourse').value.trim();

      if (!name) {
        showToast('Please enter a template name');
        return;
      }

      const newTpl = {
        order: templatesData.length + 1,
        templateName: name,
        templateType: type,
        theme: theme,
        title: title || 'Certificate of Completion',
        sampleCourse: course || 'Executive Program',
        lastUpdated: 'Today',
        status: 'Active',
        icon: type === 'Certificate' ? 'fa-graduation-cap' : (type === 'LOR' ? 'fa-star' : 'fa-certificate'),
        iconColor: type === 'Certificate' ? '#2563EB' : (type === 'LOR' ? '#F59E0B' : '#8B5CF6')
      };

      try {
        const res = await fetch('/api/admin/templates', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(newTpl)
        });
        const json = await res.json();
        if (json.success && json.template) {
          templatesData.push(json.template);
          selectedTemplate = json.template;
        } else {
          templatesData.push(newTpl);
          selectedTemplate = newTpl;
        }
      } catch (e) {
        templatesData.push(newTpl);
        selectedTemplate = newTpl;
      }

      closeModal('createModal');
      filteredTemplates = [...templatesData];
      renderTemplatesTable();
      renderPreview();
      showToast('Template created and activated successfully!');
    }

    async function submitEditTemplate() {
      if (!selectedTemplate) return;
      selectedTemplate.title = document.getElementById('editTplTitle').value;
      selectedTemplate.sampleCourse = document.getElementById('editTplCourse').value;
      selectedTemplate.sampleSubtext = document.getElementById('editTplSubtext').value;
      selectedTemplate.sampleDuration = document.getElementById('editTplDuration').value;
      selectedTemplate.directorName = document.getElementById('editTplDirector').value;
      selectedTemplate.signatoryName = document.getElementById('editTplSignatory').value;
      selectedTemplate.lastUpdated = 'Today';

      if (selectedTemplate._id) {
        try {
          await fetch(`/api/admin/templates/${selectedTemplate._id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(selectedTemplate)
          });
        } catch (e) {}
      }

      closeModal('editModal');
      renderPreview();
      renderTemplatesTable();
      showToast('Template changes saved successfully!');
    }

    async function duplicateActiveTemplate() {
      if (!selectedTemplate) return;
      const dup = {
        ...selectedTemplate,
        _id: undefined,
        order: templatesData.length + 1,
        templateName: `${selectedTemplate.templateName} (Copy)`,
        status: 'Draft',
        lastUpdated: 'Today'
      };

      if (selectedTemplate._id) {
        try {
          const res = await fetch(`/api/admin/templates/${selectedTemplate._id}/duplicate`, { method: 'POST' });
          const json = await res.json();
          if (json.success && json.template) {
            templatesData.push(json.template);
            selectedTemplate = json.template;
          } else {
            templatesData.push(dup);
            selectedTemplate = dup;
          }
        } catch (e) {
          templatesData.push(dup);
          selectedTemplate = dup;
        }
      } else {
        templatesData.push(dup);
        selectedTemplate = dup;
      }

      filteredTemplates = [...templatesData];
      renderTemplatesTable();
      renderPreview();
      showToast('Template duplicated as Draft');
    }

    function duplicateTemplate(id) {
      const t = templatesData.find(item => item._id === id || String(item.order) === String(id));
      if (t) {
        selectedTemplate = t;
        duplicateActiveTemplate();
      }
    }

    function useActiveTemplate() {
      if (!selectedTemplate) return;
      showToast(`Selected "${selectedTemplate.templateName}" for issuance`);
      setTimeout(() => {
        window.location.href = `admin-certificates.html?template=${encodeURIComponent(selectedTemplate.templateName)}`;
      }, 900);
    }

    function downloadTemplatePDF() {
      if (!selectedTemplate) return;
      showToast(`Generating high-res printable PDF for ${selectedTemplate.templateName}...`);
    }

    // Toast
    function showToast(msg) {
      const toast = document.getElementById('toastBox');
      const msgSpan = document.getElementById('toastMessage');
      msgSpan.textContent = msg;
      toast.classList.add('show');
      setTimeout(() => {
        toast.classList.remove('show');
      }, 3000);
    }
  </script>
</body>
</html>
"""

with open('/Users/riyasingh/Downloads/production_site/admin-templates.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Created admin-templates.html successfully!")
