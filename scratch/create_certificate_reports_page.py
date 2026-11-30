import os
import shutil
import json

from unify_admin_sidebar import build_sidebar_html, SIDEBAR_CSS, HELPER_JS

def generate_certificate_reports_html():
    sidebar_markup = build_sidebar_html('reports-certificates')

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Certificate & LOR Reports | Reports & Analytics | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <!-- Chart.js for smooth interactive rendering -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <style>
    :root {{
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
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    body {{
      background: var(--bg-body);
      color: var(--text-main);
      display: flex;
      min-height: 100vh;
      overflow-x: hidden;
    }}

    /* ---------------- MAIN WRAPPER ---------------- */
    main.main-content {{
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
      background: var(--bg-body);
    }}

    /* ---------------- TOP NAVBAR ---------------- */
    .top-header {{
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
    }}

    .header-left {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}

    .mobile-toggle-btn {{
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
    }}

    .search-bar-wrap {{
      position: relative;
      width: 440px;
      max-width: 100%;
    }}

    .search-bar-wrap i {{
      position: absolute;
      left: 16px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      font-size: 14px;
    }}

    .search-input {{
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
    }}

    .search-input:focus {{
      background: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }}

    .header-actions {{
      display: flex;
      align-items: center;
      gap: 14px;
    }}

    .header-icon-btn {{
      width: 40px;
      height: 40px;
      border-radius: 50%;
      background: #F8FAFC;
      border: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-muted);
      cursor: pointer;
      position: relative;
      transition: all 0.2s;
    }}

    .header-icon-btn:hover {{
      background: #F1F5F9;
      color: var(--text-main);
    }}

    .badge-dot {{
      position: absolute;
      top: 8px;
      right: 9px;
      width: 8px;
      height: 8px;
      background: var(--danger);
      border: 2px solid #FFFFFF;
      border-radius: 50%;
    }}

    .user-profile {{
      display: flex;
      align-items: center;
      gap: 12px;
      padding-left: 8px;
      border-left: 1px solid var(--border);
      cursor: pointer;
    }}

    .user-avatar {{
      width: 40px;
      height: 40px;
      border-radius: 50%;
      background: #8B5CF6;
      color: #FFFFFF;
      font-weight: 700;
      font-size: 15px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .user-info {{
      display: flex;
      flex-direction: column;
    }}

    .user-name {{
      font-size: 13px;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.2;
    }}

    .user-role {{
      font-size: 11px;
      font-weight: 500;
      color: var(--text-sub);
    }}

    /* ---------------- CONTENT AREA ---------------- */
    .content-body {{
      padding: 24px 32px 60px;
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 24px;
      max-width: 1600px;
      width: 100%;
      margin: 0 auto;
    }}

    /* Breadcrumbs */
    .breadcrumbs {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
    }}

    .breadcrumbs a {{
      color: var(--text-muted);
      text-decoration: none;
      transition: color 0.2s;
    }}

    .breadcrumbs a:hover {{
      color: var(--primary);
    }}

    .breadcrumbs i {{
      font-size: 10px;
      color: var(--text-sub);
    }}

    .breadcrumbs .current {{
      color: var(--primary);
      font-weight: 600;
    }}

    /* Page Header */
    .page-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 16px;
    }}

    .title-box {{
      display: flex;
      align-items: flex-start;
      gap: 14px;
    }}

    .title-icon-wrapper {{
      width: 44px;
      height: 44px;
      border-radius: 12px;
      background: var(--primary-light);
      color: var(--primary);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 20px;
      flex-shrink: 0;
      margin-top: 2px;
    }}

    .title-content h1 {{
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
    }}

    .title-content p {{
      font-size: 13.5px;
      color: var(--text-muted);
      margin-top: 3px;
    }}

    .header-btns {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 9px 18px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
      border: none;
      text-decoration: none;
    }}

    .btn-outline {{
      background: #FFFFFF;
      color: var(--text-main);
      border: 1px solid var(--border);
    }}

    .btn-outline:hover {{
      background: #F8FAFC;
      border-color: #CBD5E1;
    }}

    .btn-primary {{
      background: var(--primary);
      color: #FFFFFF;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }}

    .btn-primary:hover {{
      background: var(--primary-hover);
      box-shadow: 0 6px 16px rgba(37, 99, 235, 0.35);
    }}

    .btn-block {{
      width: 100%;
      justify-content: center;
      padding: 12px 20px;
    }}

    /* ---------------- SUB-NAV TABS ---------------- */
    .subnav-tabs {{
      display: flex;
      align-items: center;
      gap: 10px;
      overflow-x: auto;
      padding-bottom: 4px;
      scrollbar-width: none;
    }}

    .subnav-tabs::-webkit-scrollbar {{
      display: none;
    }}

    .subnav-pill {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 16px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      color: #475569;
      background: #FFFFFF;
      border: 1px solid var(--border);
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s ease;
      text-decoration: none;
    }}

    .subnav-pill:hover {{
      background: #F8FAFC;
      color: var(--text-main);
      border-color: #CBD5E1;
    }}

    .subnav-pill.active {{
      background: var(--primary) !important;
      color: #FFFFFF !important;
      border-color: var(--primary) !important;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
    }}

    .subnav-pill i {{
      font-size: 13px;
    }}

    /* ---------------- ROW 1: 6 KPI CARDS ---------------- */
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 16px;
    }}

    .kpi-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 110px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}

    .kpi-card:hover {{
      transform: translateY(-2px);
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
    }}

    .kpi-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}

    .kpi-value {{
      font-size: 26px;
      font-weight: 800;
      color: var(--text-main);
      letter-spacing: -0.02em;
      line-height: 1.1;
    }}

    .kpi-badge {{
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 3px 8px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 700;
    }}

    .kpi-badge.badge-success {{
      background: var(--success-light);
      color: var(--success);
    }}

    .kpi-bottom {{
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      margin-top: 10px;
    }}

    .kpi-label {{
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-muted);
      line-height: 1.3;
    }}

    .kpi-icon-box {{
      width: 36px;
      height: 36px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      flex-shrink: 0;
    }}

    .bg-purple-light {{ background: var(--purple-light); }}
    .text-purple {{ color: var(--purple); }}
    .bg-blue-light {{ background: var(--primary-light); }}
    .text-blue {{ color: var(--primary); }}
    .bg-green-light {{ background: var(--success-light); }}
    .text-green {{ color: var(--success); }}
    .bg-orange-light {{ background: var(--orange-light); }}
    .text-orange {{ color: var(--orange); }}
    .bg-pink-light {{ background: var(--pink-light); }}
    .text-pink {{ color: var(--pink); }}
    .bg-yellow-light {{ background: var(--yellow-light); }}
    .text-yellow {{ color: var(--yellow); }}

    /* ---------------- ROW 2: 3 ANALYTICS VISUAL CARDS ---------------- */
    .row2-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr 1.05fr;
      gap: 20px;
    }}

    .visual-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }}

    .card-header-clean {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 18px;
    }}

    .card-title-group {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}

    .mini-icon {{
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }}

    .card-title-group h3 {{
      font-size: 15px;
      font-weight: 700;
      color: var(--text-main);
    }}

    .period-badge {{
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 600;
      background: var(--success-light);
      color: var(--success);
    }}

    /* Trend Line Chart Container */
    .chart-container-trend {{
      position: relative;
      flex: 1;
      height: 220px;
      width: 100%;
    }}

    .peak-tag-purple {{
      position: absolute;
      top: 14px;
      right: 28px;
      background: #8B5CF6;
      color: #FFFFFF;
      font-size: 12px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 8px;
      box-shadow: 0 4px 10px rgba(139, 92, 246, 0.35);
      z-index: 5;
    }}

    .peak-tag-purple::after {{
      content: '';
      position: absolute;
      bottom: -5px;
      left: 50%;
      transform: translateX(-50%);
      border-width: 5px 5px 0 5px;
      border-style: solid;
      border-color: #8B5CF6 transparent transparent transparent;
    }}

    /* Donut Layout */
    .donut-layout {{
      display: flex;
      align-items: center;
      gap: 16px;
      flex: 1;
    }}

    .donut-wrap {{
      position: relative;
      width: 160px;
      height: 160px;
      margin: 0 auto;
      flex-shrink: 0;
    }}

    .donut-center {{
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
      pointer-events: none;
    }}

    .donut-center .count {{
      font-size: 22px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1;
    }}

    .donut-center .label {{
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 4px;
    }}

    .donut-legend-vertical {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      flex: 1;
    }}

    .legend-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }}

    .legend-left {{
      display: flex;
      align-items: center;
      gap: 7px;
      color: var(--text-muted);
      font-weight: 600;
    }}

    .legend-dot {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      flex-shrink: 0;
    }}

    .legend-right {{
      font-weight: 700;
      color: var(--text-main);
    }}

    /* ---------------- ROW 3: SPLIT SECTION (TABLE & RIGHT COLUMN) ---------------- */
    .row3-grid {{
      display: grid;
      grid-template-columns: 2fr 1.05fr;
      gap: 20px;
    }}

    .table-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }}

    .table-header-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 20px;
    }}

    .table-header-row h3 {{
      font-size: 16px;
      font-weight: 700;
      color: var(--text-main);
    }}

    .table-filter-group {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }}

    .filter-select {{
      height: 36px;
      padding: 0 28px 0 12px;
      background: #FFFFFF url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' fill='none' viewBox='0 0 24 24' stroke='%2364748B'%3E%3Cpath stroke-linecap='round' stroke-linejoin='round' stroke-width='2' d='M19 9l-7 7-7-7'%3E%3C/path%3E%3C/svg%3E") no-repeat right 8px center;
      background-size: 14px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
      outline: none;
      cursor: pointer;
      appearance: none;
      transition: all 0.2s ease;
    }}

    .filter-select:focus {{
      border-color: var(--primary);
    }}

    /* Table Styles */
    .table-responsive {{
      overflow-x: auto;
      scrollbar-width: thin;
    }}

    table.perf-table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }}

    table.perf-table th {{
      padding: 12px 14px;
      background: #F8FAFC;
      color: var(--text-muted);
      font-size: 11.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }}

    table.perf-table td {{
      padding: 14px;
      font-size: 13px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-main);
      vertical-align: middle;
      white-space: nowrap;
    }}

    table.perf-table tr:hover td {{
      background: #F8FAFC;
    }}

    .student-cell {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .student-avatar {{
      width: 32px;
      height: 32px;
      border-radius: 50%;
      font-size: 11.5px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}

    .student-name {{
      font-weight: 700;
      color: var(--text-main);
      text-decoration: none;
      transition: color 0.2s;
    }}

    .student-name:hover {{
      color: var(--primary);
    }}

    /* Course Pill Badges */
    .course-pill {{
      display: inline-block;
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 11.5px;
      font-weight: 600;
    }}

    .badge-blue {{ background: #EFF6FF; color: #2563EB; }}
    .badge-purple {{ background: #F5F3FF; color: #7C3AED; }}
    .badge-indigo {{ background: #EEF2FF; color: #4F46E5; }}
    .badge-yellow {{ background: #FEF9C3; color: #CA8A04; }}
    .badge-pink {{ background: #FDF2F8; color: #DB2777; }}

    /* Document Type Cell */
    .doc-type-cell {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 600;
      font-size: 13px;
    }}

    /* Status Badge */
    .status-badge-issued {{
      display: inline-flex;
      align-items: center;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 700;
      background: var(--success-light);
      color: var(--success);
    }}

    .action-icons {{
      display: flex;
      align-items: center;
      gap: 12px;
      color: var(--text-sub);
    }}

    .action-icon-btn {{
      background: none;
      border: none;
      cursor: pointer;
      color: var(--text-sub);
      font-size: 14px;
      transition: color 0.2s;
      padding: 4px;
    }}

    .action-icon-btn:hover {{
      color: var(--primary);
    }}

    /* Table Footer & Pagination */
    .table-footer {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 16px;
      margin-top: 8px;
      border-top: 1px solid var(--border-light);
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
      flex-wrap: wrap;
      gap: 12px;
    }}

    .pagination-wrap {{
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .page-btn {{
      width: 32px;
      height: 32px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 600;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s;
    }}

    .page-btn:hover {{
      background: #F1F5F9;
      border-color: #CBD5E1;
    }}

    .page-btn.active {{
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      font-weight: 700;
    }}

    /* Right Column Cards Stack */
    .right-column-stack {{
      display: flex;
      flex-direction: column;
      gap: 20px;
    }}

    .side-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }}

    .side-card-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }}

    .side-card-header h3 {{
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-main);
    }}

    .chart-container-grouped {{
      position: relative;
      height: 200px;
      width: 100%;
    }}

    .summary-list {{
      display: flex;
      flex-direction: column;
      gap: 13px;
      margin: 4px 0 6px;
    }}

    .summary-item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border-light);
    }}

    .summary-item.highlight-row {{
      background: var(--success-light);
      padding: 8px 12px;
      border-radius: 8px;
      border-bottom: none;
    }}

    .summary-item:last-child {{
      border-bottom: none;
      padding-bottom: 0;
    }}

    .summary-left {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12.5px;
      color: var(--text-muted);
      font-weight: 500;
    }}

    .summary-left i {{
      font-size: 13px;
      width: 16px;
      text-align: center;
    }}

    .summary-val {{
      font-size: 13px;
      font-weight: 800;
      color: var(--text-main);
    }}

    .summary-val.highlight-val {{
      color: var(--success);
      font-size: 14px;
    }}

    /* ---------------- MODAL STYLES ---------------- */
    .modal-overlay {{
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(15, 23, 42, 0.6);
      backdrop-filter: blur(4px);
      z-index: 1000;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }}

    .modal-overlay.show {{
      display: flex;
    }}

    .modal-card {{
      background: #FFFFFF;
      border-radius: 16px;
      width: 540px;
      max-width: 100%;
      box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }}

    .modal-header {{
      padding: 20px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}

    .modal-header h3 {{
      font-size: 16px;
      font-weight: 700;
      color: var(--text-main);
    }}

    .close-modal-btn {{
      background: none;
      border: none;
      font-size: 18px;
      color: var(--text-sub);
      cursor: pointer;
      transition: color 0.2s;
    }}

    .close-modal-btn:hover {{
      color: var(--text-main);
    }}

    .modal-body {{
      padding: 24px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      max-height: 70vh;
      overflow-y: auto;
    }}

    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}

    .form-group label {{
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-main);
    }}

    .form-control {{
      height: 40px;
      padding: 0 14px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 13px;
      color: var(--text-main);
      outline: none;
      transition: border-color 0.2s;
    }}

    .form-control:focus {{
      border-color: var(--primary);
    }}

    .modal-footer {{
      padding: 16px 24px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 12px;
      background: #F8FAFC;
    }}

    /* ---------------- RESPONSIVE BREAKPOINTS ---------------- */
    @media (max-width: 1280px) {{
      .kpi-grid {{
        grid-template-columns: repeat(3, 1fr);
      }}
      .row2-grid {{
        grid-template-columns: 1fr;
      }}
      .row3-grid {{
        grid-template-columns: 1fr;
      }}
    }}

    @media (max-width: 768px) {{
      .top-header {{
        padding: 0 16px;
      }}
      .mobile-toggle-btn {{
        display: flex;
      }}
      .content-body {{
        padding: 16px;
      }}
      .kpi-grid {{
        grid-template-columns: repeat(2, 1fr);
      }}
      .search-bar-wrap {{
        width: 180px;
      }}
      .donut-layout {{
        flex-direction: column;
      }}
    }}

    @media (max-width: 520px) {{
      .kpi-grid {{
        grid-template-columns: 1fr;
      }}
    }}

{SIDEBAR_CSS}
  </style>
</head>
<body>

{sidebar_markup}

  <!-- ================= MAIN CONTENT ================= -->
  <main class="main-content">
    <!-- Top Navbar -->
    <header class="top-header">
      <div class="header-left">
        <button type="button" class="mobile-toggle-btn" onclick="toggleSidebarMobile()" title="Toggle Sidebar">
          <i class="fa-solid fa-bars"></i>
        </button>
        <div class="search-bar-wrap">
          <i class="fa-solid fa-magnifying-glass"></i>
          <input type="text" id="globalSearchInput" class="search-input" placeholder="Search students, certificates, LORs, reports..." oninput="handleSearch(this.value)">
        </div>
      </div>

      <div class="header-actions">
        <button type="button" class="header-icon-btn" onclick="showToast('Notification: 142 certificates generated today and dispatched')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="badge-dot"></span>
        </button>
        <button type="button" class="header-icon-btn" onclick="showToast('Help: Certificate & LOR Verification QR guide')" title="Help">
          <i class="fa-regular fa-circle-question"></i>
        </button>
        <div class="user-profile" onclick="showToast('Admin Profile: Super Admin (Active)')">
          <div class="user-avatar">AD</div>
          <div class="user-info">
            <span class="user-name">Admin</span>
            <span class="user-role">Super Admin</span>
          </div>
        </div>
      </div>
    </header>

    <!-- Content Body -->
    <div class="content-body">
      <!-- Breadcrumbs -->
      <nav class="breadcrumbs">
        <a href="admin-dashboard.html">Dashboard</a>
        <i class="fa-solid fa-chevron-right"></i>
        <a href="admin-reports.html">Reports & Analytics</a>
        <i class="fa-solid fa-chevron-right"></i>
        <span class="current">Certificate & LOR Reports</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header">
        <div class="title-box">
          <div class="title-icon-wrapper">
            <i class="fa-solid fa-award"></i>
          </div>
          <div class="title-content">
            <h1>Certificate & LOR Reports</h1>
            <p>Track and analyze course certificates, internship certificates, experience letters and LORs.</p>
          </div>
        </div>

        <div class="header-btns">
          <button type="button" class="btn btn-outline" id="periodSelectBtn" onclick="togglePeriodDropdown()">
            <i class="fa-regular fa-calendar"></i>
            <span id="currentPeriodLabel">Last 6 Months</span>
            <i class="fa-solid fa-chevron-down" style="font-size: 11px;"></i>
          </button>
          <button type="button" class="btn btn-primary" onclick="exportReportData()">
            <i class="fa-solid fa-download"></i>
            <span>Export Report</span>
          </button>
        </div>
      </div>

      <!-- Horizontal Sub-Nav Tabs -->
      <div class="subnav-tabs">
        <button type="button" class="subnav-pill active" onclick="switchSubTab(this, 'overview')">
          <i class="fa-solid fa-chart-simple"></i>
          <span>Overview</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'course-certs')">
          <i class="fa-solid fa-award"></i>
          <span>Course Certificates</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'internship-certs')">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>Internship Certificates</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'experience')">
          <i class="fa-regular fa-file-lines"></i>
          <span>Experience Letters</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'lors')">
          <i class="fa-regular fa-star"></i>
          <span>LORs</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'verification')">
          <i class="fa-solid fa-shield-halved"></i>
          <span>Verification Reports</span>
        </button>
      </div>

      <!-- Row 1: 6 KPI Cards -->
      <section class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiTotalCerts">4,721</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +21%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Certificates Issued</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-award"></i>
            </div>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiCourseCerts">2,846</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +18%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Course Certificates</span>
            <div class="kpi-icon-box bg-green-light text-green">
              <i class="fa-solid fa-graduation-cap"></i>
            </div>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiInternshipCerts">842</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +26%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Internship Certificates</span>
            <div class="kpi-icon-box bg-orange-light text-orange">
              <i class="fa-solid fa-briefcase"></i>
            </div>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiExpLetters">805</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +19%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Experience Letters</span>
            <div class="kpi-icon-box bg-blue-light text-blue">
              <i class="fa-regular fa-file-lines"></i>
            </div>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiLorsIssued">228</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +15%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">LORs Issued</span>
            <div class="kpi-icon-box bg-pink-light text-pink">
              <i class="fa-regular fa-star"></i>
            </div>
          </div>
        </div>

        <!-- Card 6 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiVerifSuccess">100%</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Verification Success</span>
            <div class="kpi-icon-box bg-blue-light text-blue">
              <i class="fa-solid fa-shield-halved"></i>
            </div>
          </div>
        </div>
      </section>

      <!-- Row 2: 3 Analytics Visual Cards -->
      <section class="row2-grid">
        <!-- Visual Card 1: Document Issuance Trend -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-purple-light text-purple">
                <i class="fa-solid fa-chart-simple"></i>
              </div>
              <h3>Document Issuance Trend</h3>
            </div>
            <span class="period-badge">
              <i class="fa-solid fa-arrow-up"></i> +21% vs. previous period
            </span>
          </div>

          <div class="chart-container-trend">
            <div class="peak-tag-purple" id="peakTagBadge">912</div>
            <canvas id="issuanceTrendChart"></canvas>
          </div>
        </div>

        <!-- Visual Card 2: Document Distribution -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-purple-light text-purple">
                <i class="fa-solid fa-graduation-cap"></i>
              </div>
              <h3>Document Distribution</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-wrap">
              <canvas id="docDistributionChart"></canvas>
              <div class="donut-center">
                <div class="count" id="donutTotalCount">4,721</div>
                <div class="label">Total Documents</div>
              </div>
            </div>

            <div class="donut-legend-vertical">
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #8B5CF6;"></span>
                  <span>Course Certificate</span>
                </div>
                <div class="legend-right">2,846 (60%)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #2563EB;"></span>
                  <span>Internship Certificate</span>
                </div>
                <div class="legend-right">842 (18%)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #F59E0B;"></span>
                  <span>Experience Letter</span>
                </div>
                <div class="legend-right">805 (17%)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #EC4899;"></span>
                  <span>LOR</span>
                </div>
                <div class="legend-right">228 (5%)</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Visual Card 3: Verification Status -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-purple-light text-purple">
                <i class="fa-solid fa-award"></i>
              </div>
              <h3>Verification Status</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-wrap">
              <canvas id="verificationDonutChart"></canvas>
              <div class="donut-center">
                <div class="count">4,721</div>
                <div class="label">Verified</div>
              </div>
            </div>

            <div class="donut-legend-vertical">
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #10B981;"></span>
                  <span>Valid</span>
                </div>
                <div class="legend-right">4,721 (100%)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #EF4444;"></span>
                  <span>Revoked</span>
                </div>
                <div class="legend-right">0 (0%)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #94A3B8;"></span>
                  <span>Not Found</span>
                </div>
                <div class="legend-right">0 (0%)</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Row 3: Split Section (Recent Issuances Table & Right Stack Column) -->
      <section class="row3-grid">
        <!-- Left Panel: Recent Issuances (4,721) -->
        <div class="table-card">
          <div class="table-header-row">
            <h3>Recent Issuances (4,721)</h3>
            <div class="table-filter-group">
              <select class="filter-select" id="filterDocType" onchange="filterIssuancesTable()">
                <option value="All">All Document Types</option>
                <option value="Course Certificate">Course Certificate</option>
                <option value="Internship Certificate">Internship Certificate</option>
                <option value="Experience Letter">Experience Letter</option>
                <option value="LOR">LOR</option>
              </select>

              <select class="filter-select" id="filterCourse" onchange="filterIssuancesTable()">
                <option value="All">All Courses</option>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
              </select>

              <select class="filter-select" id="filterPeriod" onchange="filterIssuancesTable()">
                <option value="All">Last 6 Months</option>
                <option value="Last 30 Days">Last 30 Days</option>
                <option value="Last 3 Months">Last 3 Months</option>
              </select>
            </div>
          </div>

          <div class="table-responsive">
            <table class="perf-table">
              <thead>
                <tr>
                  <th style="width: 38px;">#</th>
                  <th>Student Name</th>
                  <th>Course</th>
                  <th>Document Type</th>
                  <th>Issued On</th>
                  <th>Verification ID</th>
                  <th>Status</th>
                  <th style="text-align: right;">Actions</th>
                </tr>
              </thead>
              <tbody id="issuancesTbody">
                <!-- Populated via Javascript -->
              </tbody>
            </table>
          </div>

          <div class="table-footer">
            <span id="tableShowingCount">Showing 1 to 8 of 4,721 records</span>
            <div class="pagination-wrap">
              <button type="button" class="page-btn" onclick="goToPage(1)" title="Previous"><i class="fa-solid fa-chevron-left" style="font-size: 10px;"></i></button>
              <button type="button" class="page-btn active" onclick="goToPage(1)">1</button>
              <button type="button" class="page-btn" onclick="goToPage(2)">2</button>
              <button type="button" class="page-btn" onclick="goToPage(3)">3</button>
              <button type="button" class="page-btn" onclick="goToPage(4)">4</button>
              <button type="button" class="page-btn" onclick="goToPage(5)">5</button>
              <span style="color: #94A3B8; padding: 0 4px;">...</span>
              <button type="button" class="page-btn" onclick="goToPage(590)">590</button>
              <button type="button" class="page-btn" onclick="goToPage(2)" title="Next"><i class="fa-solid fa-chevron-right" style="font-size: 10px;"></i></button>
            </div>
          </div>
        </div>

        <!-- Right Side Stack Column -->
        <div class="right-column-stack">
          <!-- Top Card: Course-wise Document Report -->
          <div class="side-card">
            <div class="side-card-header">
              <div class="card-title-group">
                <i class="fa-solid fa-layer-group text-purple" style="font-size: 14px;"></i>
                <h3>Course-wise Document Report</h3>
              </div>
              <div style="display: flex; align-items: center; gap: 12px; font-size: 11px; font-weight: 700;">
                <span style="display:flex; align-items:center; gap:4px; color: #8B5CF6;">
                  <span style="width:8px; height:8px; background:#8B5CF6; border-radius:2px; display:inline-block;"></span> Certificates
                </span>
                <span style="display:flex; align-items:center; gap:4px; color: #2563EB;">
                  <span style="width:8px; height:8px; background:#2563EB; border-radius:2px; display:inline-block;"></span> LORs
                </span>
              </div>
            </div>

            <div class="chart-container-grouped">
              <canvas id="courseDocGroupedChart"></canvas>
            </div>
          </div>

          <!-- Bottom Card: Summary -->
          <div class="side-card">
            <div class="side-card-header" style="margin-bottom: 8px;">
              <div class="card-title-group">
                <i class="fa-regular fa-file-lines text-blue" style="font-size: 14px;"></i>
                <h3>Summary</h3>
              </div>
            </div>

            <div class="summary-list">
              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-graduation-cap text-purple"></i>
                  <span>Course Certificates Issued</span>
                </div>
                <div class="summary-val">: 2,846</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-briefcase text-orange"></i>
                  <span>Internship Certificates Issued</span>
                </div>
                <div class="summary-val">: 842</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-file-lines text-blue"></i>
                  <span>Experience Letters Issued</span>
                </div>
                <div class="summary-val">: 805</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-star text-pink"></i>
                  <span>LORs Issued</span>
                </div>
                <div class="summary-val">: 228</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-layer-group text-purple"></i>
                  <span>Total Documents Issued</span>
                </div>
                <div class="summary-val">: 4,721</div>
              </div>

              <div class="summary-item highlight-row">
                <div class="summary-left">
                  <i class="fa-solid fa-circle-check text-green"></i>
                  <span style="font-weight: 700; color: #065F46;">Verification Success Rate</span>
                </div>
                <div class="summary-val highlight-val">: 100%</div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  </main>

  <!-- ================= DOCUMENT DETAILS MODAL ================= -->
  <div class="modal-overlay" id="docDetailsModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3 id="modalDocTitle">Document Verification Record</h3>
        <button type="button" class="close-modal-btn" onclick="closeModal('docDetailsModal')">&times;</button>
      </div>
      <div class="modal-body" id="modalDocBody">
        <!-- Injected dynamically -->
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeModal('docDetailsModal')">Close</button>
        <button type="button" class="btn btn-primary" onclick="showToast('Downloading verified PDF document with digital seal...')">
          <i class="fa-solid fa-download"></i> Download PDF
        </button>
      </div>
    </div>
  </div>

{HELPER_JS}

  <!-- ================= CERTIFICATE & LOR REPORTS LOGIC SCRIPT ================= -->
  <script>
    // Initial static dataset matching media_1796050634108.jpg
    const DEFAULT_ISSUANCES = [
      {{
        _id: 'iss_1',
        order: 1,
        studentName: 'Ananya Kumar',
        initials: 'AK',
        avatarBg: '#E0F2FE',
        avatarColor: '#0284C7',
        course: 'Data Analytics',
        courseBadgeClass: 'badge-blue',
        documentType: 'Course Certificate',
        issuedOn: 'Nov 22, 2026',
        verificationId: 'EDU-CC-02456',
        status: 'Issued'
      }},
      {{
        _id: 'iss_2',
        order: 2,
        studentName: 'Rahul Sharma',
        initials: 'RS',
        avatarBg: '#F3E8FF',
        avatarColor: '#7C3AED',
        course: 'Data Science',
        courseBadgeClass: 'badge-purple',
        documentType: 'Internship Certificate',
        issuedOn: 'Nov 21, 2026',
        verificationId: 'EDU-IC-01873',
        status: 'Issued'
      }},
      {{
        _id: 'iss_3',
        order: 3,
        studentName: 'Priya Verma',
        initials: 'PV',
        avatarBg: '#FCE7F3',
        avatarColor: '#DB2777',
        course: 'Full Stack Developer',
        courseBadgeClass: 'badge-indigo',
        documentType: 'Experience Letter',
        issuedOn: 'Nov 20, 2026',
        verificationId: 'EDU-EL-00942',
        status: 'Issued'
      }},
      {{
        _id: 'iss_4',
        order: 4,
        studentName: 'Vikram Kumar',
        initials: 'VK',
        avatarBg: '#DCFCE7',
        avatarColor: '#16A34A',
        course: 'Digital Marketing',
        courseBadgeClass: 'badge-yellow',
        documentType: 'LOR',
        issuedOn: 'Nov 19, 2026',
        verificationId: 'EDU-LOR-00421',
        status: 'Issued'
      }},
      {{
        _id: 'iss_5',
        order: 5,
        studentName: 'Sneha Murthy',
        initials: 'SM',
        avatarBg: '#E0E7FF',
        avatarColor: '#4F46E5',
        course: 'Python Full Stack',
        courseBadgeClass: 'badge-pink',
        documentType: 'Course Certificate',
        issuedOn: 'Nov 18, 2026',
        verificationId: 'EDU-CC-02455',
        status: 'Issued'
      }},
      {{
        _id: 'iss_6',
        order: 6,
        studentName: 'Kiran Reddy',
        initials: 'KR',
        avatarBg: '#FEE2E2',
        avatarColor: '#DC2626',
        course: 'Data Analytics',
        courseBadgeClass: 'badge-blue',
        documentType: 'Internship Certificate',
        issuedOn: 'Nov 17, 2026',
        verificationId: 'EDU-IC-01872',
        status: 'Issued'
      }},
      {{
        _id: 'iss_7',
        order: 7,
        studentName: 'Meera Nair',
        initials: 'MN',
        avatarBg: '#ECFDF5',
        avatarColor: '#059669',
        course: 'Data Science',
        courseBadgeClass: 'badge-purple',
        documentType: 'Experience Letter',
        issuedOn: 'Nov 16, 2026',
        verificationId: 'EDU-EL-00941',
        status: 'Issued'
      }},
      {{
        _id: 'iss_8',
        order: 8,
        studentName: 'Arjun Patel',
        initials: 'AP',
        avatarBg: '#FEF3C7',
        avatarColor: '#D97706',
        course: 'Full Stack Developer',
        courseBadgeClass: 'badge-indigo',
        documentType: 'LOR',
        issuedOn: 'Nov 15, 2026',
        verificationId: 'EDU-LOR-00420',
        status: 'Issued'
      }}
    ];

    let currentIssuances = [...DEFAULT_ISSUANCES];
    let trendChartInstance = null;
    let distributionChartInstance = null;
    let verificationChartInstance = null;
    let courseGroupedChartInstance = null;

    document.addEventListener('DOMContentLoaded', () => {{
      initIssuanceTrendChart();
      initDocDistributionChart();
      initVerificationDonutChart();
      initCourseGroupedBarChart();
      fetchCertificateReportData();
    }});

    // Fetch live reports data from backend API
    async function fetchCertificateReportData() {{
      try {{
        const res = await fetch('/api/admin/reports/certificates');
        if (res.ok) {{
          const data = await res.json();
          if (data && data.success) {{
            if (data.records && data.records.length > 0) {{
              currentIssuances = data.records;
            }}
            if (data.kpiSummary) {{
              updateKPICards(data.kpiSummary);
            }}
            if (data.issuanceTrend && trendChartInstance) {{
              trendChartInstance.data.labels = data.issuanceTrend.labels;
              trendChartInstance.data.datasets[0].data = data.issuanceTrend.values;
              trendChartInstance.update();
            }}
          }}
        }}
      }} catch (err) {{
        console.warn('API fetch warning, rendering fallback data:', err);
      }} finally {{
        renderIssuancesTable(currentIssuances);
      }}
    }}

    // Update KPI UI
    function updateKPICards(kpi) {{
      if (!kpi) return;
      if (kpi.totalCertificates) {{
        document.getElementById('kpiTotalCerts').textContent = kpi.totalCertificates;
        document.getElementById('donutTotalCount').textContent = kpi.totalCertificates;
      }}
      if (kpi.courseCertificates) {{
        document.getElementById('kpiCourseCerts').textContent = kpi.courseCertificates;
      }}
      if (kpi.internshipCertificates) {{
        document.getElementById('kpiInternshipCerts').textContent = kpi.internshipCertificates;
      }}
      if (kpi.experienceLetters) {{
        document.getElementById('kpiExpLetters').textContent = kpi.experienceLetters;
      }}
      if (kpi.lorsIssued) {{
        document.getElementById('kpiLorsIssued').textContent = kpi.lorsIssued;
      }}
      if (kpi.verificationSuccess) {{
        document.getElementById('kpiVerifSuccess').textContent = kpi.verificationSuccess;
      }}
    }}

    // 1. Line Chart: Document Issuance Trend
    function initIssuanceTrendChart() {{
      const ctx = document.getElementById('issuanceTrendChart').getContext('2d');
      const gradient = ctx.createLinearGradient(0, 0, 0, 220);
      gradient.addColorStop(0, 'rgba(139, 92, 246, 0.32)');
      gradient.addColorStop(1, 'rgba(139, 92, 246, 0.01)');

      trendChartInstance = new Chart(ctx, {{
        type: 'line',
        data: {{
          labels: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{{
            label: 'Documents Issued',
            data: [200, 490, 480, 630, 650, 912],
            borderColor: '#8B5CF6',
            borderWidth: 3,
            fill: true,
            backgroundColor: gradient,
            tension: 0.35,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#8B5CF6',
            pointBorderWidth: 2,
            pointRadius: 4.5,
            pointHoverRadius: 7
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{ display: false }},
            tooltip: {{
              backgroundColor: '#0F172A',
              padding: 10,
              callbacks: {{
                label: function(ctx) {{
                  return ` Issued: ${{ctx.parsed.y}} documents`;
                }}
              }}
            }}
          }},
          scales: {{
            x: {{
              grid: {{ display: false }},
              ticks: {{
                font: {{ family: 'Plus Jakarta Sans', size: 11, weight: '600' }},
                color: '#64748B'
              }}
            }},
            y: {{
              min: 0,
              max: 1000,
              ticks: {{
                stepSize: 200,
                font: {{ family: 'Plus Jakarta Sans', size: 11 }},
                color: '#94A3B8'
              }},
              grid: {{
                color: '#F1F5F9'
              }}
            }}
          }}
        }}
      }});
    }}

    // 2. Donut Chart: Document Distribution
    function initDocDistributionChart() {{
      const ctx = document.getElementById('docDistributionChart').getContext('2d');
      distributionChartInstance = new Chart(ctx, {{
        type: 'doughnut',
        data: {{
          labels: ['Course Certificate', 'Internship Certificate', 'Experience Letter', 'LOR'],
          datasets: [{{
            data: [2846, 842, 805, 228],
            backgroundColor: ['#8B5CF6', '#2563EB', '#F59E0B', '#EC4899'],
            hoverOffset: 4,
            borderWidth: 2,
            borderColor: '#FFFFFF'
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          cutout: '72%',
          plugins: {{
            legend: {{ display: false }},
            tooltip: {{
              callbacks: {{
                label: function(ctx) {{
                  const val = ctx.parsed;
                  const total = 4721;
                  const pct = Math.round((val / total) * 100);
                  return ` ${{ctx.label}}: ${{val.toLocaleString()}} (${{pct}}%)`;
                }}
              }}
            }}
          }}
        }}
      }});
    }}

    // 3. Donut Chart: Verification Status
    function initVerificationDonutChart() {{
      const ctx = document.getElementById('verificationDonutChart').getContext('2d');
      verificationChartInstance = new Chart(ctx, {{
        type: 'doughnut',
        data: {{
          labels: ['Valid', 'Revoked', 'Not Found'],
          datasets: [{{
            data: [4721, 0, 0],
            backgroundColor: ['#10B981', '#EF4444', '#94A3B8'],
            hoverOffset: 2,
            borderWidth: 2,
            borderColor: '#FFFFFF'
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          cutout: '74%',
          plugins: {{
            legend: {{ display: false }},
            tooltip: {{
              callbacks: {{
                label: function(ctx) {{
                  return ` ${{ctx.label}}: ${{ctx.parsed.toLocaleString()}} (${{ctx.label === 'Valid' ? '100%' : '0%'}})`;
                }}
              }}
            }}
          }}
        }}
      }});
    }}

    // 4. Grouped Bar Chart: Course-wise Document Report
    function initCourseGroupedBarChart() {{
      const ctx = document.getElementById('courseDocGroupedChart').getContext('2d');
      courseGroupedChartInstance = new Chart(ctx, {{
        type: 'bar',
        data: {{
          labels: ['DA', 'DS', 'FSD', 'DM', 'PFS'],
          datasets: [
            {{
              label: 'Certificates',
              data: [780, 584, 650, 552, 357],
              backgroundColor: '#8B5CF6',
              borderRadius: 4,
              barPercentage: 0.65,
              categoryPercentage: 0.7
            }},
            {{
              label: 'LORs',
              data: [64, 58, 42, 36, 18],
              backgroundColor: '#2563EB',
              borderRadius: 4,
              barPercentage: 0.65,
              categoryPercentage: 0.7
            }}
          ]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{ display: false }},
            tooltip: {{
              callbacks: {{
                label: function(ctx) {{
                  return ` ${{ctx.dataset.label}}: ${{ctx.parsed.y}}`;
                }}
              }}
            }}
          }},
          scales: {{
            x: {{
              grid: {{ display: false }},
              ticks: {{
                font: {{ family: 'Plus Jakarta Sans', size: 11, weight: '700' }},
                color: '#475569'
              }}
            }},
            y: {{
              min: 0,
              max: 1000,
              ticks: {{
                stepSize: 200,
                font: {{ family: 'Plus Jakarta Sans', size: 10 }},
                color: '#94A3B8'
              }},
              grid: {{
                color: '#F1F5F9'
              }}
            }}
          }}
        }},
        plugins: [{{
          id: 'customTopBarValues',
          afterDatasetsDraw(chart) {{
            const {{ ctx, data }} = chart;
            chart.data.datasets.forEach((dataset, i) => {{
              const meta = chart.getDatasetMeta(i);
              meta.data.forEach((bar, index) => {{
                const val = dataset.data[index];
                ctx.save();
                ctx.textAlign = 'center';
                ctx.font = 'bold 10px Plus Jakarta Sans';
                ctx.fillStyle = i === 0 ? '#6D28D9' : '#1D4ED8';
                ctx.fillText(val, bar.x, bar.y - 4);
                ctx.restore();
              }});
            }});
          }}
        }}]
      }});
    }}

    // Helper to format Document Type cell
    function renderDocTypeCell(type) {{
      const t = (type || '').toLowerCase();
      if (t.includes('course')) {{
        return `<span class="doc-type-cell" style="color: #7C3AED;"><i class="fa-solid fa-graduation-cap"></i> Course Certificate</span>`;
      }} else if (t.includes('internship')) {{
        return `<span class="doc-type-cell" style="color: #D97706;"><i class="fa-solid fa-briefcase"></i> Internship Certificate</span>`;
      }} else if (t.includes('experience')) {{
        return `<span class="doc-type-cell" style="color: #2563EB;"><i class="fa-regular fa-file-lines"></i> Experience Letter</span>`;
      }} else if (t.includes('lor')) {{
        return `<span class="doc-type-cell" style="color: #DB2777;"><i class="fa-regular fa-star"></i> LOR</span>`;
      }}
      return `<span class="doc-type-cell"><i class="fa-regular fa-file-lines text-blue"></i> ${{type}}</span>`;
    }}

    // Course badge color helper
    function getCourseBadgeClass(course) {{
      const c = (course || '').toLowerCase();
      if (c.includes('analytics')) return 'badge-blue';
      if (c.includes('data science')) return 'badge-purple';
      if (c.includes('full stack developer')) return 'badge-indigo';
      if (c.includes('digital marketing')) return 'badge-yellow';
      if (c.includes('python')) return 'badge-pink';
      return 'badge-blue';
    }}

    // Render Table Rows
    function renderIssuancesTable(records) {{
      const tbody = document.getElementById('issuancesTbody');
      if (!records || records.length === 0) {{
        tbody.innerHTML = `<tr><td colspan="8" style="text-align:center; padding: 32px; color: #64748B;">No matching issuance records found</td></tr>`;
        document.getElementById('tableShowingCount').textContent = 'Showing 0 records';
        return;
      }}

      tbody.innerHTML = records.map((r, idx) => `
        <tr>
          <td style="color: #64748B; font-weight: 600;">${{idx + 1}}</td>
          <td>
            <div class="student-cell">
              <div class="student-avatar" style="background: ${{r.avatarBg || '#E0F2FE'}}; color: ${{r.avatarColor || '#0284C7'}};">
                ${{r.initials || 'ST'}}
              </div>
              <a href="javascript:void(0)" class="student-name" onclick="viewDocDetails('${{r.verificationId}}')">
                ${{r.studentName}}
              </a>
            </div>
          </td>
          <td>
            <span class="course-pill ${{getCourseBadgeClass(r.course)}}">${{r.course}}</span>
          </td>
          <td>
            ${{renderDocTypeCell(r.documentType)}}
          </td>
          <td style="color: #475569; font-weight: 500;">${{r.issuedOn}}</td>
          <td style="font-weight: 700; color: #0F172A; font-family: monospace; font-size: 12px;">${{r.verificationId}}</td>
          <td>
            <span class="status-badge-issued">${{r.status || 'Issued'}}</span>
          </td>
          <td style="text-align: right;">
            <div class="action-icons" style="justify-content: flex-end;">
              <button type="button" class="action-icon-btn" title="View Document" onclick="viewDocDetails('${{r.verificationId}}')">
                <i class="fa-regular fa-eye"></i>
              </button>
              <button type="button" class="action-icon-btn" title="Download Document" onclick="downloadDocument('${{r.verificationId}}')">
                <i class="fa-solid fa-download"></i>
              </button>
              <button type="button" class="action-icon-btn" title="More Options" onclick="openDocMenu(event, '${{r.verificationId}}')">
                <i class="fa-solid fa-ellipsis-vertical"></i>
              </button>
            </div>
          </td>
        </tr>
      `).join('');

      document.getElementById('tableShowingCount').textContent = `Showing 1 to ${{records.length}} of 4,721 records`;
    }}

    // Filter Table based on Dropdowns
    function filterIssuancesTable() {{
      const docTypeFilter = document.getElementById('filterDocType').value;
      const courseFilter = document.getElementById('filterCourse').value;

      let filtered = currentIssuances.filter(r => {{
        if (docTypeFilter !== 'All' && r.documentType !== docTypeFilter) return false;
        if (courseFilter !== 'All' && r.course !== courseFilter) return false;
        return true;
      }});

      renderIssuancesTable(filtered);
    }}

    // Global Search Filter
    function handleSearch(query) {{
      if (!query || query.trim() === '') {{
        renderIssuancesTable(currentIssuances);
        return;
      }}
      const q = query.toLowerCase();
      const filtered = currentIssuances.filter(r => 
        r.studentName.toLowerCase().includes(q) ||
        r.course.toLowerCase().includes(q) ||
        r.verificationId.toLowerCase().includes(q) ||
        r.documentType.toLowerCase().includes(q)
      );
      renderIssuancesTable(filtered);
    }}

    // Subnav Tab Switcher
    function switchSubTab(btn, tabKey) {{
      document.querySelectorAll('.subnav-pill').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      showToast(`Switched view to: ${{tabKey.toUpperCase()}}`);
    }}

    // Period selector dropdown
    function togglePeriodDropdown() {{
      const periods = ['Last 30 Days', 'Last 3 Months', 'Last 6 Months', 'Year to Date', 'All Time'];
      const current = document.getElementById('currentPeriodLabel').textContent;
      const nextIdx = (periods.indexOf(current) + 1) % periods.length;
      document.getElementById('currentPeriodLabel').textContent = periods[nextIdx];
      showToast(`Date filter updated: ${{periods[nextIdx]}}`);
    }}

    // View Document Details Modal
    function viewDocDetails(vId) {{
      const r = currentIssuances.find(item => item.verificationId === vId) || currentIssuances[0];
      document.getElementById('modalDocTitle').textContent = r.documentType + ' — ' + r.studentName;
      document.getElementById('modalDocBody').innerHTML = `
        <div style="display:flex; align-items:center; gap: 14px; padding-bottom: 14px; border-bottom: 1px solid var(--border-light);">
          <div class="student-avatar" style="width:48px; height:48px; font-size:16px; background:${{r.avatarBg || '#E0F2FE'}}; color:${{r.avatarColor || '#0284C7'}};">
            ${{r.initials}}
          </div>
          <div>
            <h4 style="font-size: 16px; font-weight: 800; color: var(--text-main);">${{r.studentName}}</h4>
            <span style="font-size: 12px; color: var(--text-muted);">${{r.course}} • ID: <strong>${{r.verificationId}}</strong></span>
          </div>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 10px;">
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">DOCUMENT TYPE</div>
            <div style="font-size: 16px; font-weight: 800; color: var(--text-main); margin-top: 4px;">${{r.documentType}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">ISSUE DATE</div>
            <div style="font-size: 16px; font-weight: 800; color: var(--primary); margin-top: 4px;">${{r.issuedOn}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">STATUS</div>
            <div style="font-size: 16px; font-weight: 800; color: var(--success); margin-top: 4px;">${{r.status}} (Digitally Verified)</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">VERIFICATION URL</div>
            <div style="font-size: 12px; font-weight: 700; color: var(--primary); margin-top: 4px; word-break: break-all;">verify.edurup.in/${{r.verificationId}}</div>
          </div>
        </div>

        <div style="margin-top: 10px; background: var(--success-light); border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 10px; padding: 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size: 13px; font-weight: 700; color: var(--success);"><i class="fa-solid fa-circle-check"></i> Blockchain & Digital Seal Valid</span>
            <span style="font-size: 12px; font-weight: 700; color: #065F46;">Passcode Verified</span>
          </div>
          <p style="font-size: 11.5px; color: #065F46; margin-top: 4px;">The credential is authenticated against the Edurup Learning digital registrar.</p>
        </div>
      `;
      openModal('docDetailsModal');
    }}

    function downloadDocument(vId) {{
      showToast(`Generating certified PDF for ${{vId}}...`);
      setTimeout(() => {{
        showToast(`Document ${{vId}}.pdf downloaded successfully!`);
      }}, 500);
    }}

    function openDocMenu(e, vId) {{
      e.stopPropagation();
      showToast(`Document Actions for ${{vId}}: [Re-issue | Revoke | Email Student]`);
    }}

    function goToPage(page) {{
      document.querySelectorAll('.page-btn').forEach(b => b.classList.remove('active'));
      const activeBtn = Array.from(document.querySelectorAll('.page-btn')).find(b => b.textContent.trim() === String(page));
      if (activeBtn) activeBtn.classList.add('active');
      showToast(`Navigated to page ${{page}} of records`);
    }}

    // Export Dataset to CSV
    function exportReportData() {{
      const headers = ['#', 'Student Name', 'Course', 'Document Type', 'Issued On', 'Verification ID', 'Status'];
      const rows = currentIssuances.map((r, i) => [
        i + 1,
        `"${{r.studentName}}"`,
        `"${{r.course}}"`,
        `"${{r.documentType}}"`,
        `"${{r.issuedOn}}"`,
        `"${{r.verificationId}}"`,
        `"${{r.status || 'Issued'}}"`
      ]);

      const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(e => e.join(','))].join('\\n');
      const encodedUri = encodeURI(csvContent);
      const link = document.createElement('a');
      link.setAttribute('href', encodedUri);
      link.setAttribute('download', 'Edurup_Certificate_LOR_Reports.csv');
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      showToast('Certificate & LOR Report CSV downloaded successfully!');
    }}

    // Modal Helpers
    function openModal(id) {{
      const el = document.getElementById(id);
      if (el) el.classList.add('show');
    }}

    function closeModal(id) {{
      const el = document.getElementById(id);
      if (el) el.classList.remove('show');
    }}
  </script>
</body>
</html>
"""
    return html_content

def main():
    content = generate_certificate_reports_html()
    target_file = 'admin-certificate-reports.html'
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated {target_file} successfully ({len(content)} chars)")

    # Create aliases for high availability
    aliases = [
        'admin-certificates-reports.html',
        'admin-lor-reports.html',
        'admin-reports-certificates.html',
        'certificate-reports.html'
    ]
    for alias in aliases:
        shutil.copyfile(target_file, alias)
        print(f"Copied alias {alias}")

if __name__ == '__main__':
    main()
