import os
import shutil
import json

from unify_admin_sidebar import build_sidebar_html, SIDEBAR_CSS, HELPER_JS

def generate_internship_reports_html():
    sidebar_markup = build_sidebar_html('reports-internships')

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Internship Reports | Reports & Analytics | Edurup Learning</title>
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
      background: linear-gradient(135deg, #2563EB, #1D4ED8);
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

    /* Breadcrumb */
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
    .bg-yellow-light {{ background: var(--yellow-light); }}
    .text-yellow {{ color: var(--yellow); }}

    /* ---------------- ROW 2: 3 ANALYTICS VISUAL CARDS ---------------- */
    .row2-grid {{
      display: grid;
      grid-template-columns: 1.25fr 1fr 1.05fr;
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

    /* Line Chart Area */
    .chart-container-line {{
      position: relative;
      flex: 1;
      height: 230px;
      width: 100%;
    }}

    .peak-tag {{
      position: absolute;
      top: 24px;
      right: 32px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 12px;
      font-weight: 800;
      padding: 4px 10px;
      border-radius: 8px;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.35);
      z-index: 5;
    }}

    .peak-tag::after {{
      content: '';
      position: absolute;
      bottom: -5px;
      left: 50%;
      transform: translateX(-50%);
      border-width: 5px 5px 0 5px;
      border-style: solid;
      border-color: var(--primary) transparent transparent transparent;
    }}

    /* Donut Area */
    .donut-layout {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      flex: 1;
    }}

    .donut-wrap {{
      position: relative;
      width: 170px;
      height: 170px;
      margin: 4px auto 14px;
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
      font-size: 24px;
      font-weight: 800;
      color: var(--text-main);
      line-height: 1;
    }}

    .donut-center .label {{
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 4px;
    }}

    .donut-legend-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px 16px;
      width: 100%;
      padding-top: 8px;
      border-top: 1px solid var(--border-light);
    }}

    .legend-item {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      color: var(--text-muted);
    }}

    .legend-dot {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      flex-shrink: 0;
    }}

    .legend-item strong {{
      color: var(--text-main);
      font-weight: 700;
      margin-left: 2px;
    }}

    /* Funnel Area */
    .funnel-container {{
      display: flex;
      flex-direction: column;
      gap: 12px;
      justify-content: center;
      flex: 1;
      padding: 10px 0;
    }}

    .funnel-step {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 18px;
      border-radius: 10px;
      color: #FFFFFF;
      font-weight: 700;
      font-size: 13.5px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
      transition: transform 0.2s ease;
      margin: 0 auto;
    }}

    .funnel-step:hover {{
      transform: scale(1.02);
    }}

    .funnel-count {{
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.01em;
    }}

    .funnel-label {{
      font-size: 13px;
      font-weight: 600;
      opacity: 0.95;
    }}

    .funnel-1 {{
      width: 100%;
      background: linear-gradient(90deg, #2563EB, #1D4ED8);
    }}

    .funnel-2 {{
      width: 88%;
      background: linear-gradient(90deg, #7C3AED, #6D28D9);
    }}

    .funnel-3 {{
      width: 74%;
      background: linear-gradient(90deg, #9333EA, #7E22CE);
    }}

    .funnel-4 {{
      width: 60%;
      background: linear-gradient(90deg, #10B981, #059669);
    }}

    /* ---------------- ROW 3: SPLIT SECTION (TABLE & SUMMARY) ---------------- */
    .row3-grid {{
      display: grid;
      grid-template-columns: 2.15fr 1fr;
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

    .track-cell {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .track-badge {{
      width: 32px;
      height: 32px;
      border-radius: 8px;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}

    .track-name {{
      font-weight: 700;
      color: var(--text-main);
      text-decoration: none;
      transition: color 0.2s;
    }}

    .track-name:hover {{
      color: var(--primary);
    }}

    /* Mini Progress Bar */
    .comp-cell {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .progress-bar-wrap {{
      width: 70px;
      height: 6px;
      background: #E2E8F0;
      border-radius: 999px;
      overflow: hidden;
      flex-shrink: 0;
    }}

    .progress-bar-fill {{
      height: 100%;
      background: var(--success);
      border-radius: 999px;
    }}

    .rate-text {{
      font-weight: 700;
      font-size: 12.5px;
      color: var(--text-main);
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
    }}

    /* Summary Card */
    .summary-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }}

    .summary-list {{
      display: flex;
      flex-direction: column;
      gap: 16px;
      margin: 18px 0 24px;
    }}

    .summary-item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-light);
    }}

    .summary-item:last-child {{
      border-bottom: none;
      padding-bottom: 0;
    }}

    .summary-left {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 13px;
      color: var(--text-muted);
      font-weight: 500;
    }}

    .summary-left i {{
      font-size: 14px;
      width: 18px;
      text-align: center;
    }}

    .summary-val {{
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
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
          <input type="text" id="globalSearchInput" class="search-input" placeholder="Search students, internships, companies, reports..." oninput="handleSearch(this.value)">
        </div>
      </div>

      <div class="header-actions">
        <button type="button" class="header-icon-btn" onclick="showToast('Notification: 82 interns are due for completion this month')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="badge-dot"></span>
        </button>
        <button type="button" class="header-icon-btn" onclick="showToast('Help & Documentation: Internship Reports guide ready')" title="Help">
          <i class="fa-regular fa-circle-question"></i>
        </button>
        <div class="user-profile" onclick="showToast('Admin Profile: Super Admin (Active)')">
          <div class="user-avatar">A</div>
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
        <span class="current">Internship Reports</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header">
        <div class="title-box">
          <div class="title-icon-wrapper">
            <i class="fa-solid fa-briefcase"></i>
          </div>
          <div class="title-content">
            <h1>Internship Reports</h1>
            <p>Track internship enrollments, progress, completion, performance and conversion to placements.</p>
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
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'enrollments')">
          <i class="fa-solid fa-users"></i>
          <span>Enrollments</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'progress')">
          <i class="fa-solid fa-chart-line"></i>
          <span>Progress</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'tasks')">
          <i class="fa-regular fa-square-check"></i>
          <span>Tasks & Projects</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'daily')">
          <i class="fa-regular fa-calendar"></i>
          <span>Daily Reports</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'completion')">
          <i class="fa-regular fa-circle-check"></i>
          <span>Completion</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'conversion')">
          <i class="fa-solid fa-trophy"></i>
          <span>Conversion</span>
        </button>
      </div>

      <!-- Row 1: 6 KPI Cards -->
      <section class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiTotalInterns">842</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +26%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Total Interns</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-users"></i>
            </div>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiOngoing">618</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Ongoing Internships</span>
            <div class="kpi-icon-box bg-blue-light text-blue">
              <i class="fa-regular fa-circle-play"></i>
            </div>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiCompleted">224</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +32%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Completed Internships</span>
            <div class="kpi-icon-box bg-green-light text-green">
              <i class="fa-regular fa-circle-check"></i>
            </div>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiDue">82</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Due for Completion</span>
            <div class="kpi-icon-box bg-orange-light text-orange">
              <i class="fa-regular fa-clock"></i>
            </div>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiCompletionRate">82%</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Internship Completion Rate</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-trophy"></i>
            </div>
          </div>
        </div>

        <!-- Card 6 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiPlacementRate">70%</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Converted to Placement</span>
            <div class="kpi-icon-box bg-green-light text-green">
              <i class="fa-solid fa-briefcase"></i>
            </div>
          </div>
        </div>
      </section>

      <!-- Row 2: 3 Analytics Visual Cards -->
      <section class="row2-grid">
        <!-- Visual Card 1: Internship Enrollments Trend -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-blue-light text-blue">
                <i class="fa-solid fa-arrow-trend-up"></i>
              </div>
              <h3>Internship Enrollments Trend</h3>
            </div>
            <span class="period-badge">
              <i class="fa-solid fa-arrow-up"></i> +26% vs. previous period
            </span>
          </div>

          <div class="chart-container-line">
            <div class="peak-tag" id="peakTagBadge">228</div>
            <canvas id="enrollmentTrendChart"></canvas>
          </div>
        </div>

        <!-- Visual Card 2: Internship Status Distribution -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-blue-light text-blue">
                <i class="fa-solid fa-graduation-cap"></i>
              </div>
              <h3>Internship Status Distribution</h3>
            </div>
          </div>

          <div class="donut-layout">
            <div class="donut-wrap">
              <canvas id="statusDonutChart"></canvas>
              <div class="donut-center">
                <div class="count" id="donutTotalCount">842</div>
                <div class="label">Interns</div>
              </div>
            </div>

            <div class="donut-legend-grid">
              <div class="legend-item">
                <span class="legend-dot" style="background: #10B981;"></span>
                <span>Ongoing: <strong>618 (73%)</strong></span>
              </div>
              <div class="legend-item">
                <span class="legend-dot" style="background: #2563EB;"></span>
                <span>Completed: <strong>224 (27%)</strong></span>
              </div>
              <div class="legend-item">
                <span class="legend-dot" style="background: #F59E0B;"></span>
                <span>Due Soon: <strong>54 (6%)</strong></span>
              </div>
              <div class="legend-item">
                <span class="legend-dot" style="background: #EF4444;"></span>
                <span>Overdue: <strong>28 (3%)</strong></span>
              </div>
            </div>
          </div>
        </div>

        <!-- Visual Card 3: Internship Conversion Funnel -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-blue-light text-blue">
                <i class="fa-solid fa-filter"></i>
              </div>
              <h3>Internship Conversion Funnel</h3>
            </div>
          </div>

          <div class="funnel-container" id="funnelStepsContainer">
            <div class="funnel-step funnel-1">
              <span class="funnel-count">842</span>
              <span class="funnel-label">Enrolled in Internship</span>
            </div>
            <div class="funnel-step funnel-2">
              <span class="funnel-count">618</span>
              <span class="funnel-label">Active (73%)</span>
            </div>
            <div class="funnel-step funnel-3">
              <span class="funnel-count">224</span>
              <span class="funnel-label">Completed (27%)</span>
            </div>
            <div class="funnel-step funnel-4">
              <span class="funnel-count">157</span>
              <span class="funnel-label">Placed (70%)</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Row 3: Split Section (Performance Table & Summary Panel) -->
      <section class="row3-grid">
        <!-- Left Panel: Internship-wise Performance -->
        <div class="table-card">
          <div class="table-header-row">
            <h3>Internship-wise Performance</h3>
            <div class="table-filter-group">
              <select class="filter-select" id="filterTrack" onchange="filterTracksTable()">
                <option value="All">All Internship Tracks</option>
                <option value="Data Analytics Internship">Data Analytics</option>
                <option value="Data Science Internship">Data Science</option>
                <option value="Artificial Intelligence Internship">Artificial Intelligence</option>
                <option value="Digital Marketing Internship">Digital Marketing</option>
                <option value="Full Stack Development Internship">Full Stack Dev</option>
                <option value="HR Management Internship">HR Management</option>
                <option value="Sales & Marketing Internship">Sales & Marketing</option>
                <option value="Entrepreneurship Internship">Entrepreneurship</option>
              </select>

              <select class="filter-select" id="filterStatus" onchange="filterTracksTable()">
                <option value="All">All Status</option>
                <option value="Active">Active</option>
                <option value="Completed">Completed</option>
              </select>

              <select class="filter-select" id="filterBatch" onchange="filterTracksTable()">
                <option value="All">All Batches</option>
                <option value="Batch 2026-A">Batch 2026-A</option>
                <option value="Batch 2026-B">Batch 2026-B</option>
                <option value="Batch 2026-C">Batch 2026-C</option>
                <option value="Batch 2026-D">Batch 2026-D</option>
              </select>
            </div>
          </div>

          <div class="table-responsive">
            <table class="perf-table">
              <thead>
                <tr>
                  <th style="width: 38px;">#</th>
                  <th>Internship Track</th>
                  <th>Enrolled</th>
                  <th>Ongoing</th>
                  <th>Completed</th>
                  <th>Completion Rate</th>
                  <th>Placement Rate</th>
                  <th style="text-align: right;">Actions</th>
                </tr>
              </thead>
              <tbody id="internshipTracksTbody">
                <!-- Populated via Javascript -->
              </tbody>
            </table>
          </div>

          <div class="table-footer">
            <span id="tableShowingCount">Showing 1 to 8 of 8 internship tracks</span>
            <div style="display: flex; gap: 8px;">
              <button type="button" class="btn btn-outline" style="padding: 6px 12px; font-size: 12px;" onclick="showToast('Exporting table records to CSV...')">
                <i class="fa-solid fa-file-csv"></i> CSV
              </button>
              <button type="button" class="btn btn-outline" style="padding: 6px 12px; font-size: 12px;" onclick="openNewTrackModal()">
                <i class="fa-solid fa-plus"></i> Add Track
              </button>
            </div>
          </div>
        </div>

        <!-- Right Panel: Internship Summary -->
        <div class="summary-card">
          <div>
            <div class="card-header-clean" style="margin-bottom: 8px;">
              <div class="card-title-group">
                <div class="mini-icon bg-blue-light text-blue">
                  <i class="fa-regular fa-file-lines"></i>
                </div>
                <h3>Internship Summary</h3>
              </div>
            </div>

            <div class="summary-list">
              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-calendar text-blue"></i>
                  <span>Total Interns</span>
                </div>
                <div class="summary-val" id="summaryTotalInterns">842</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-circle-play text-blue"></i>
                  <span>Ongoing Internships</span>
                </div>
                <div class="summary-val" id="summaryOngoing">618</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-circle-check text-green"></i>
                  <span>Completed Internships</span>
                </div>
                <div class="summary-val" id="summaryCompleted">224</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-clock text-orange"></i>
                  <span>Avg. Duration</span>
                </div>
                <div class="summary-val" id="summaryAvgDuration">181 Days</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-chart-pie text-purple"></i>
                  <span>Completion Rate</span>
                </div>
                <div class="summary-val" id="summaryCompletionRate">82%</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-trophy text-green"></i>
                  <span>Placement Conversion</span>
                </div>
                <div class="summary-val" id="summaryPlacementRate">70%</div>
              </div>
            </div>
          </div>

          <div>
            <button type="button" class="btn btn-primary btn-block" onclick="viewDetailedReport()">
              <i class="fa-solid fa-arrow-up-right-from-square"></i>
              <span>View Detailed Internship Report</span>
            </button>
          </div>
        </div>
      </section>
    </div>
  </main>

  <!-- ================= TRACK DETAILS MODAL ================= -->
  <div class="modal-overlay" id="trackDetailsModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3 id="modalTrackTitle">Track Details</h3>
        <button type="button" class="close-modal-btn" onclick="closeModal('trackDetailsModal')">&times;</button>
      </div>
      <div class="modal-body" id="modalTrackBody">
        <!-- Injected dynamically -->
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeModal('trackDetailsModal')">Close</button>
        <button type="button" class="btn btn-primary" onclick="showToast('Exporting track report dataset...')">
          <i class="fa-solid fa-download"></i> Download Details
        </button>
      </div>
    </div>
  </div>

  <!-- ================= ADD NEW TRACK MODAL ================= -->
  <div class="modal-overlay" id="newTrackModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3>Add New Internship Track</h3>
        <button type="button" class="close-modal-btn" onclick="closeModal('newTrackModal')">&times;</button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Track Name</label>
          <input type="text" id="newTrackName" class="form-control" placeholder="e.g. Cloud Architecture Internship">
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Badge Code</label>
            <input type="text" id="newTrackCode" class="form-control" placeholder="e.g. CA">
          </div>
          <div class="form-group">
            <label>Batch</label>
            <input type="text" id="newTrackBatch" class="form-control" value="Batch 2026-A">
          </div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Enrolled</label>
            <input type="number" id="newTrackEnrolled" class="form-control" value="50">
          </div>
          <div class="form-group">
            <label>Ongoing</label>
            <input type="number" id="newTrackOngoing" class="form-control" value="38">
          </div>
          <div class="form-group">
            <label>Completed</label>
            <input type="number" id="newTrackCompleted" class="form-control" value="12">
          </div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Completion Rate (%)</label>
            <input type="number" id="newTrackCompRate" class="form-control" value="75">
          </div>
          <div class="form-group">
            <label>Placement Rate (%)</label>
            <input type="number" id="newTrackPlaceRate" class="form-control" value="70">
          </div>
        </div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeModal('newTrackModal')">Cancel</button>
        <button type="button" class="btn btn-primary" onclick="submitNewTrack()">
          <i class="fa-solid fa-check"></i> Save Track
        </button>
      </div>
    </div>
  </div>

{HELPER_JS}

  <!-- ================= INTERNSHIP REPORTS LOGIC SCRIPT ================= -->
  <script>
    // Initial static dataset matching media_1796048400369.png
    const DEFAULT_TRACKS = [
      {{
        _id: 'trk_1',
        order: 1,
        trackName: 'Data Analytics Internship',
        code: 'DA',
        badgeBg: '#EFF6FF',
        badgeColor: '#2563EB',
        enrolled: 168,
        ongoing: 122,
        completed: 46,
        completionRate: 73,
        placementRate: 72,
        placedCount: 33,
        status: 'Active',
        batch: 'Batch 2026-A'
      }},
      {{
        _id: 'trk_2',
        order: 2,
        trackName: 'Data Science Internship',
        code: 'DS',
        badgeBg: '#ECFEFF',
        badgeColor: '#0284C7',
        enrolled: 124,
        ongoing: 92,
        completed: 32,
        completionRate: 74,
        placementRate: 69,
        placedCount: 22,
        status: 'Active',
        batch: 'Batch 2026-A'
      }},
      {{
        _id: 'trk_3',
        order: 3,
        trackName: 'Artificial Intelligence Internship',
        code: 'AI',
        badgeBg: '#ECFDF5',
        badgeColor: '#10B981',
        enrolled: 98,
        ongoing: 70,
        completed: 28,
        completionRate: 78,
        placementRate: 75,
        placedCount: 21,
        status: 'Active',
        batch: 'Batch 2026-B'
      }},
      {{
        _id: 'trk_4',
        order: 4,
        trackName: 'Digital Marketing Internship',
        code: 'DM',
        badgeBg: '#FEF9C3',
        badgeColor: '#CA8A04',
        enrolled: 142,
        ongoing: 104,
        completed: 38,
        completionRate: 73,
        placementRate: 71,
        placedCount: 27,
        status: 'Active',
        batch: 'Batch 2026-B'
      }},
      {{
        _id: 'trk_5',
        order: 5,
        trackName: 'Full Stack Development Internship',
        code: 'FS',
        badgeBg: '#F5F3FF',
        badgeColor: '#8B5CF6',
        enrolled: 116,
        ongoing: 86,
        completed: 30,
        completionRate: 72,
        placementRate: 68,
        placedCount: 20,
        status: 'Active',
        batch: 'Batch 2026-C'
      }},
      {{
        _id: 'trk_6',
        order: 6,
        trackName: 'HR Management Internship',
        code: 'HR',
        badgeBg: '#FDF2F8',
        badgeColor: '#EC4899',
        enrolled: 64,
        ongoing: 44,
        completed: 20,
        completionRate: 76,
        placementRate: 70,
        placedCount: 14,
        status: 'Active',
        batch: 'Batch 2026-C'
      }},
      {{
        _id: 'trk_7',
        order: 7,
        trackName: 'Sales & Marketing Internship',
        code: 'SM',
        badgeBg: '#EFF6FF',
        badgeColor: '#3B82F6',
        enrolled: 68,
        ongoing: 50,
        completed: 18,
        completionRate: 74,
        placementRate: 67,
        placedCount: 12,
        status: 'Active',
        batch: 'Batch 2026-D'
      }},
      {{
        _id: 'trk_8',
        order: 8,
        trackName: 'Entrepreneurship Internship',
        code: 'EN',
        badgeBg: '#FFF7ED',
        badgeColor: '#F97316',
        enrolled: 62,
        ongoing: 50,
        completed: 12,
        completionRate: 67,
        placementRate: 65,
        placedCount: 8,
        status: 'Active',
        batch: 'Batch 2026-D'
      }}
    ];

    let currentTracks = [...DEFAULT_TRACKS];
    let trendChartInstance = null;
    let donutChartInstance = null;

    // Load data on page load
    document.addEventListener('DOMContentLoaded', () => {{
      initTrendChart();
      initDonutChart();
      fetchInternshipReportData();
    }});

    // Fetch data from backend API
    async function fetchInternshipReportData() {{
      try {{
        const res = await fetch('/api/admin/reports/internships');
        if (res.ok) {{
          const data = await res.json();
          if (data && data.success) {{
            if (data.tracks && data.tracks.length > 0) {{
              currentTracks = data.tracks;
            }}
            if (data.kpiSummary) {{
              updateKPICards(data.kpiSummary);
            }}
            if (data.enrollmentTrend && trendChartInstance) {{
              trendChartInstance.data.labels = data.enrollmentTrend.labels;
              trendChartInstance.data.datasets[0].data = data.enrollmentTrend.values;
              trendChartInstance.update();
            }}
          }}
        }}
      }} catch (err) {{
        console.warn('API fetch warning, rendering fallback data:', err);
      }} finally {{
        renderTracksTable(currentTracks);
      }}
    }}

    // Update KPI UI
    function updateKPICards(kpi) {{
      if (!kpi) return;
      if (kpi.totalInterns) {{
        document.getElementById('kpiTotalInterns').textContent = kpi.totalInterns.toLocaleString();
        document.getElementById('summaryTotalInterns').textContent = kpi.totalInterns.toLocaleString();
        document.getElementById('donutTotalCount').textContent = kpi.totalInterns.toLocaleString();
      }}
      if (kpi.ongoing !== undefined) {{
        document.getElementById('kpiOngoing').textContent = kpi.ongoing.toLocaleString();
        document.getElementById('summaryOngoing').textContent = kpi.ongoing.toLocaleString();
      }}
      if (kpi.completed !== undefined) {{
        document.getElementById('kpiCompleted').textContent = kpi.completed.toLocaleString();
        document.getElementById('summaryCompleted').textContent = kpi.completed.toLocaleString();
      }}
      if (kpi.dueForCompletion !== undefined) {{
        document.getElementById('kpiDue').textContent = kpi.dueForCompletion.toLocaleString();
      }}
      if (kpi.completionRate) {{
        document.getElementById('kpiCompletionRate').textContent = kpi.completionRate;
        document.getElementById('summaryCompletionRate').textContent = kpi.completionRate;
      }}
      if (kpi.placementConversion) {{
        document.getElementById('kpiPlacementRate').textContent = kpi.placementConversion;
        document.getElementById('summaryPlacementRate').textContent = kpi.placementConversion;
      }}
    }}

    // Initialize Line Chart for Internship Enrollments Trend
    function initTrendChart() {{
      const ctx = document.getElementById('enrollmentTrendChart').getContext('2d');
      const gradient = ctx.createLinearGradient(0, 0, 0, 220);
      gradient.addColorStop(0, 'rgba(37, 99, 235, 0.28)');
      gradient.addColorStop(1, 'rgba(37, 99, 235, 0.01)');

      trendChartInstance = new Chart(ctx, {{
        type: 'line',
        data: {{
          labels: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{{
            label: 'Enrollments',
            data: [60, 110, 105, 140, 160, 228],
            borderColor: '#2563EB',
            borderWidth: 3,
            fill: true,
            backgroundColor: gradient,
            tension: 0.38,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#2563EB',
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
              titleFont: {{ size: 12, weight: '700' }},
              bodyFont: {{ size: 12 }},
              callbacks: {{
                label: function(ctx) {{
                  return ` Enrollments: ${{ctx.parsed.y}}`;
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
              max: 250,
              ticks: {{
                stepSize: 50,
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

    // Initialize Donut Chart for Internship Status Distribution
    function initDonutChart() {{
      const ctx = document.getElementById('statusDonutChart').getContext('2d');
      donutChartInstance = new Chart(ctx, {{
        type: 'doughnut',
        data: {{
          labels: ['Ongoing', 'Completed', 'Due Soon', 'Overdue'],
          datasets: [{{
            data: [618, 224, 54, 28],
            backgroundColor: ['#10B981', '#2563EB', '#F59E0B', '#EF4444'],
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
                  const total = 842;
                  const pct = Math.round((val / total) * 100);
                  return ` ${{ctx.label}}: ${{val}} (${{pct}}%)`;
                }}
              }}
            }}
          }}
        }}
      }});
    }}

    // Render Table Rows
    function renderTracksTable(tracks) {{
      const tbody = document.getElementById('internshipTracksTbody');
      if (!tracks || tracks.length === 0) {{
        tbody.innerHTML = `<tr><td colspan="8" style="text-align:center; padding: 32px; color: #64748B;">No matching internship tracks found</td></tr>`;
        document.getElementById('tableShowingCount').textContent = 'Showing 0 tracks';
        return;
      }}

      tbody.innerHTML = tracks.map((t, idx) => `
        <tr>
          <td style="color: #64748B; font-weight: 600;">${{idx + 1}}</td>
          <td>
            <div class="track-cell">
              <div class="track-badge" style="background: ${{t.badgeBg || '#EFF6FF'}}; color: ${{t.badgeColor || '#2563EB'}};">
                ${{t.code || 'DA'}}
              </div>
              <a href="javascript:void(0)" class="track-name" onclick="viewTrackDetails('${{t.trackName}}')">
                ${{t.trackName}}
              </a>
            </div>
          </td>
          <td style="font-weight: 700;">${{t.enrolled}}</td>
          <td>${{t.ongoing}}</td>
          <td>${{t.completed}}</td>
          <td>
            <div class="comp-cell">
              <div class="progress-bar-wrap">
                <div class="progress-bar-fill" style="width: ${{t.completionRate}}%;"></div>
              </div>
              <span class="rate-text">${{t.completionRate}}%</span>
            </div>
          </td>
          <td>
            <span class="rate-text">${{t.placementRate}}%</span>
          </td>
          <td style="text-align: right;">
            <div class="action-icons" style="justify-content: flex-end;">
              <button type="button" class="action-icon-btn" title="View Details" onclick="viewTrackDetails('${{t.trackName}}')">
                <i class="fa-regular fa-eye"></i>
              </button>
              <button type="button" class="action-icon-btn" title="View Performance" onclick="viewTrackAnalytics('${{t.trackName}}')">
                <i class="fa-solid fa-chart-simple"></i>
              </button>
              <button type="button" class="action-icon-btn" title="More Options" onclick="openTrackMenu(event, '${{t.trackName}}')">
                <i class="fa-solid fa-ellipsis-vertical"></i>
              </button>
            </div>
          </td>
        </tr>
      `).join('');

      document.getElementById('tableShowingCount').textContent = `Showing 1 to ${{tracks.length}} of ${{tracks.length}} internship tracks`;
    }}

    // Filter Table based on Dropdowns
    function filterTracksTable() {{
      const trackFilter = document.getElementById('filterTrack').value;
      const statusFilter = document.getElementById('filterStatus').value;
      const batchFilter = document.getElementById('filterBatch').value;

      let filtered = currentTracks.filter(t => {{
        if (trackFilter !== 'All' && t.trackName !== trackFilter) return false;
        if (statusFilter !== 'All' && t.status !== statusFilter) return false;
        if (batchFilter !== 'All' && t.batch !== batchFilter) return false;
        return true;
      }});

      renderTracksTable(filtered);
    }}

    // Global Search Filter
    function handleSearch(query) {{
      if (!query || query.trim() === '') {{
        renderTracksTable(currentTracks);
        return;
      }}
      const q = query.toLowerCase();
      const filtered = currentTracks.filter(t => 
        t.trackName.toLowerCase().includes(q) ||
        (t.code && t.code.toLowerCase().includes(q)) ||
        (t.batch && t.batch.toLowerCase().includes(q))
      );
      renderTracksTable(filtered);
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

    // View Track Details Modal
    function viewTrackDetails(trackName) {{
      const t = currentTracks.find(item => item.trackName === trackName) || currentTracks[0];
      document.getElementById('modalTrackTitle').textContent = t.trackName;
      document.getElementById('modalTrackBody').innerHTML = `
        <div style="display:flex; align-items:center; gap: 14px; padding-bottom: 14px; border-bottom: 1px solid var(--border-light);">
          <div class="track-badge" style="width:48px; height:48px; font-size:16px; background:${{t.badgeBg || '#EFF6FF'}}; color:${{t.badgeColor || '#2563EB'}};">
            ${{t.code}}
          </div>
          <div>
            <h4 style="font-size: 16px; font-weight: 800; color: var(--text-main);">${{t.trackName}}</h4>
            <span style="font-size: 12px; color: var(--text-muted);">${{t.batch || 'Batch 2026-A'}} • Status: <strong style="color: var(--success);">${{t.status || 'Active'}}</strong></span>
          </div>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 10px;">
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">TOTAL ENROLLED</div>
            <div style="font-size: 22px; font-weight: 800; color: var(--text-main); margin-top: 4px;">${{t.enrolled}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">CURRENTLY ONGOING</div>
            <div style="font-size: 22px; font-weight: 800; color: var(--primary); margin-top: 4px;">${{t.ongoing}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">COMPLETED INTERNS</div>
            <div style="font-size: 22px; font-weight: 800; color: var(--success); margin-top: 4px;">${{t.completed}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">COMPLETION RATE</div>
            <div style="font-size: 22px; font-weight: 800; color: var(--text-main); margin-top: 4px;">${{t.completionRate}}%</div>
          </div>
        </div>

        <div style="margin-top: 10px; background: var(--success-light); border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 10px; padding: 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size: 13px; font-weight: 700; color: var(--success);">Placement Conversion Rate</span>
            <span style="font-size: 18px; font-weight: 800; color: var(--success);">${{t.placementRate}}%</span>
          </div>
          <p style="font-size: 11.5px; color: #065F46; margin-top: 4px;">${{t.placedCount || Math.round(t.completed * (t.placementRate / 100))}} interns successfully placed into partner companies.</p>
        </div>
      `;
      openModal('trackDetailsModal');
    }}

    function viewTrackAnalytics(trackName) {{
      showToast(`Generating deep-dive analytics report for ${{trackName}}...`);
      setTimeout(() => {{
        viewTrackDetails(trackName);
      }}, 300);
    }}

    function openTrackMenu(e, trackName) {{
      e.stopPropagation();
      showToast(`Track Actions: [Edit | Reassign | Export] for ${{trackName}}`);
    }}

    function viewDetailedReport() {{
      showToast('Opening Full Comprehensive Internship Analytics Report...');
      setTimeout(() => {{
        window.location.href = 'admin-reports.html';
      }}, 600);
    }}

    // Export Dataset to CSV
    function exportReportData() {{
      const headers = ['Track Name', 'Code', 'Batch', 'Enrolled', 'Ongoing', 'Completed', 'Completion Rate (%)', 'Placement Rate (%)'];
      const rows = currentTracks.map(t => [
        `"${{t.trackName}}"`,
        `"${{t.code}}"`,
        `"${{t.batch || 'Batch 2026-A'}}"`,
        t.enrolled,
        t.ongoing,
        t.completed,
        t.completionRate,
        t.placementRate
      ]);

      const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(e => e.join(','))].join('\\n');
      const encodedUri = encodeURI(csvContent);
      const link = document.createElement('a');
      link.setAttribute('href', encodedUri);
      link.setAttribute('download', 'Edurup_Internship_Reports.csv');
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      showToast('Internship Report CSV downloaded successfully!');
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

    function openNewTrackModal() {{
      openModal('newTrackModal');
    }}

    async function submitNewTrack() {{
      const name = document.getElementById('newTrackName').value.trim();
      const code = document.getElementById('newTrackCode').value.trim() || 'IT';
      const batch = document.getElementById('newTrackBatch').value.trim() || 'Batch 2026-A';
      const enrolled = parseInt(document.getElementById('newTrackEnrolled').value) || 0;
      const ongoing = parseInt(document.getElementById('newTrackOngoing').value) || 0;
      const completed = parseInt(document.getElementById('newTrackCompleted').value) || 0;
      const compRate = parseInt(document.getElementById('newTrackCompRate').value) || 70;
      const placeRate = parseInt(document.getElementById('newTrackPlaceRate').value) || 68;

      if (!name) {{
        alert('Please enter a track name');
        return;
      }}

      const newTrackObj = {{
        order: currentTracks.length + 1,
        trackName: name,
        code: code,
        badgeBg: '#EFF6FF',
        badgeColor: '#2563EB',
        enrolled,
        ongoing,
        completed,
        completionRate: compRate,
        placementRate: placeRate,
        placedCount: Math.round(completed * (placeRate / 100)),
        status: 'Active',
        batch
      }};

      try {{
        const res = await fetch('/api/admin/reports/internships', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify(newTrackObj)
        }});
        if (res.ok) {{
          const saved = await res.json();
          if (saved.track) {{
            currentTracks.push(saved.track);
          }} else {{
            currentTracks.push(newTrackObj);
          }}
        }} else {{
          currentTracks.push(newTrackObj);
        }}
      }} catch (e) {{
        currentTracks.push(newTrackObj);
      }}

      closeModal('newTrackModal');
      renderTracksTable(currentTracks);
      showToast(`Track "${{name}}" added successfully!`);
    }}
  </script>
</body>
</html>
"""
    return html_content

def main():
    content = generate_internship_reports_html()
    target_file = 'admin-internship-reports.html'
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated {target_file} successfully ({len(content)} chars)")

    # Create aliases for high availability
    aliases = [
        'admin-internship-report.html',
        'admin-reports-internships.html',
        'internship-reports.html'
    ]
    for alias in aliases:
        shutil.copyfile(target_file, alias)
        print(f"Copied alias {alias}")

if __name__ == '__main__':
    main()
