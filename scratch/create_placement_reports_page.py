import os
import shutil
import json

from unify_admin_sidebar import build_sidebar_html, SIDEBAR_CSS, HELPER_JS

def generate_placement_reports_html():
    sidebar_markup = build_sidebar_html('reports-placements')

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Placement Reports | Reports & Analytics | Edurup Learning</title>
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
    .bg-yellow-light {{ background: var(--yellow-light); }}
    .text-yellow {{ color: var(--yellow); }}

    /* ---------------- ROW 2: 3 ANALYTICS VISUAL CARDS ---------------- */
    .row2-grid {{
      display: grid;
      grid-template-columns: 1fr 1.22fr 1.15fr;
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
      height: 230px;
      width: 100%;
    }}

    .peak-tag-purple {{
      position: absolute;
      top: 14px;
      right: 30px;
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

    /* Donut Split Layout */
    .course-donut-layout {{
      display: grid;
      grid-template-columns: 180px 1fr;
      align-items: center;
      gap: 16px;
      flex: 1;
    }}

    .donut-wrap {{
      position: relative;
      width: 170px;
      height: 170px;
      margin: 0 auto;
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
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      margin-top: 4px;
    }}

    .donut-legend-vertical {{
      display: flex;
      flex-direction: column;
      gap: 7px;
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
      color: var(--text-main);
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

    /* Package Distribution Bar Chart */
    .chart-container-bar {{
      position: relative;
      flex: 1;
      height: 230px;
      width: 100%;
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

    /* Company Logo Types */
    .company-cell {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 700;
      font-size: 13px;
    }}

    .logo-accenture {{
      color: #A100FF;
      font-weight: 800;
      font-size: 14px;
    }}

    .logo-ibm {{
      color: #0F62FE;
      font-weight: 900;
      letter-spacing: 1px;
    }}

    .logo-infosys {{
      color: #007CC3;
      font-weight: 700;
    }}

    .logo-simplilearn {{
      color: #0B66C3;
      font-weight: 700;
    }}

    .logo-wipro {{
      color: #333333;
      font-weight: 700;
    }}

    .logo-tcs {{
      color: #DC2626;
      font-weight: 800;
    }}

    .logo-capgemini {{
      color: #0070AD;
      font-weight: 700;
    }}

    .logo-deloitte {{
      color: #000000;
      font-weight: 800;
    }}
    .logo-deloitte span {{
      color: #86BC25;
    }}

    /* Status Badge */
    .status-badge-placed {{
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
      gap: 14px;
      margin: 16px 0 22px;
    }}

    .summary-item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 10px;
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
      font-size: 13.5px;
      font-weight: 800;
      color: var(--text-main);
    }}

    .summary-val.highlight-val {{
      color: var(--success);
      font-size: 15px;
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
      .course-donut-layout {{
        grid-template-columns: 1fr;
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
          <input type="text" id="globalSearchInput" class="search-input" placeholder="Search students, placements, companies, reports..." oninput="handleSearch(this.value)">
        </div>
      </div>

      <div class="header-actions">
        <button type="button" class="header-icon-btn" onclick="showToast('Notification: 18 new placement offers received this week')" title="Notifications">
          <i class="fa-regular fa-bell"></i>
          <span class="badge-dot"></span>
        </button>
        <button type="button" class="header-icon-btn" onclick="showToast('Help: Placement Analytics guide and export documentation')" title="Help">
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
        <span class="current">Placement Reports</span>
      </nav>

      <!-- Page Header -->
      <div class="page-header">
        <div class="title-box">
          <div class="title-icon-wrapper">
            <i class="fa-solid fa-graduation-cap"></i>
          </div>
          <div class="title-content">
            <h1>Placement Reports</h1>
            <p>Track placement performance, offers, companies, packages and conversions.</p>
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
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'placed')">
          <i class="fa-solid fa-users"></i>
          <span>Placed Students</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'offers')">
          <i class="fa-regular fa-file-lines"></i>
          <span>Offers</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'companies')">
          <i class="fa-solid fa-building"></i>
          <span>Companies</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'packages')">
          <i class="fa-solid fa-layer-group"></i>
          <span>Package Analysis</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'coursewise')">
          <i class="fa-solid fa-graduation-cap"></i>
          <span>Course-wise</span>
        </button>
        <button type="button" class="subnav-pill" onclick="switchSubTab(this, 'batchwise')">
          <i class="fa-regular fa-calendar"></i>
          <span>Batch-wise</span>
        </button>
      </div>

      <!-- Row 1: 6 KPI Cards -->
      <section class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiEligible">589</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Eligible for Placement</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-users"></i>
            </div>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiPlaced">412</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +19%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Students Placed</span>
            <div class="kpi-icon-box bg-green-light text-green">
              <i class="fa-solid fa-briefcase"></i>
            </div>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiRate">70%</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +12%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Placement Rate</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-bullseye"></i>
            </div>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiAvgPkg">₹7.8 LPA</div>
            <span class="kpi-badge badge-success"><i class="fa-solid fa-arrow-up"></i> +18%</span>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Avg. Package</span>
            <div class="kpi-icon-box bg-orange-light text-orange">
              <i class="fa-solid fa-layer-group"></i>
            </div>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiHighestPkg">₹15.0 LPA</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Highest Package</span>
            <div class="kpi-icon-box bg-purple-light text-purple">
              <i class="fa-solid fa-sack-dollar"></i>
            </div>
          </div>
        </div>

        <!-- Card 6 -->
        <div class="kpi-card">
          <div class="kpi-top">
            <div class="kpi-value" id="kpiPartners">250+</div>
          </div>
          <div class="kpi-bottom">
            <span class="kpi-label">Hiring Partners</span>
            <div class="kpi-icon-box bg-blue-light text-blue">
              <i class="fa-solid fa-building"></i>
            </div>
          </div>
        </div>
      </section>

      <!-- Row 2: 3 Analytics Visual Cards -->
      <section class="row2-grid">
        <!-- Visual Card 1: Placement Trend -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-purple-light text-purple">
                <i class="fa-solid fa-chart-line"></i>
              </div>
              <h3>Placement Trend</h3>
            </div>
            <span class="period-badge">
              <i class="fa-solid fa-arrow-up"></i> +19% vs. previous period
            </span>
          </div>

          <div class="chart-container-trend">
            <div class="peak-tag-purple" id="peakTagBadge">86</div>
            <canvas id="placementTrendChart"></canvas>
          </div>
        </div>

        <!-- Visual Card 2: Placement by Course -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-blue-light text-blue">
                <i class="fa-regular fa-circle-check"></i>
              </div>
              <h3>Placement by Course</h3>
            </div>
          </div>

          <div class="course-donut-layout">
            <div class="donut-wrap">
              <canvas id="courseDonutChart"></canvas>
              <div class="donut-center">
                <div class="count" id="donutTotalCount">412</div>
                <div class="label">Placed Students</div>
              </div>
            </div>

            <div class="donut-legend-vertical">
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #2563EB;"></span>
                  <span>Data Analytics</span>
                </div>
                <div class="legend-right">24% (99)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #8B5CF6;"></span>
                  <span>Data Science</span>
                </div>
                <div class="legend-right">18% (74)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #10B981;"></span>
                  <span>Full Stack Dev</span>
                </div>
                <div class="legend-right">16% (66)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #F59E0B;"></span>
                  <span>Digital Marketing</span>
                </div>
                <div class="legend-right">14% (58)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #EC4899;"></span>
                  <span>Python Full Stack</span>
                </div>
                <div class="legend-right">11% (45)</div>
              </div>
              <div class="legend-row">
                <div class="legend-left">
                  <span class="legend-dot" style="background: #06B6D4;"></span>
                  <span>Others</span>
                </div>
                <div class="legend-right">17% (70)</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Visual Card 3: Package Distribution -->
        <div class="visual-card">
          <div class="card-header-clean">
            <div class="card-title-group">
              <div class="mini-icon bg-blue-light text-blue">
                <i class="fa-solid fa-chart-simple"></i>
              </div>
              <h3>Package Distribution</h3>
            </div>
          </div>

          <div class="chart-container-bar">
            <canvas id="packageBarChart"></canvas>
          </div>
        </div>
      </section>

      <!-- Row 3: Split Section (Recent Placements Table & Summary Panel) -->
      <section class="row3-grid">
        <!-- Left Panel: Recent Placements (412) -->
        <div class="table-card">
          <div class="table-header-row">
            <h3>Recent Placements (412)</h3>
            <div class="table-filter-group">
              <select class="filter-select" id="filterCourse" onchange="filterPlacementsTable()">
                <option value="All">All Courses</option>
                <option value="Data Analytics">Data Analytics</option>
                <option value="Data Science">Data Science</option>
                <option value="Full Stack Developer">Full Stack Developer</option>
                <option value="Digital Marketing">Digital Marketing</option>
                <option value="Python Full Stack">Python Full Stack</option>
              </select>

              <select class="filter-select" id="filterBatch" onchange="filterPlacementsTable()">
                <option value="All">All Batches</option>
                <option value="Batch 2026-A">Batch 2026-A</option>
                <option value="Batch 2026-B">Batch 2026-B</option>
                <option value="Batch 2026-C">Batch 2026-C</option>
                <option value="Batch 2026-D">Batch 2026-D</option>
              </select>

              <select class="filter-select" id="filterCompany" onchange="filterPlacementsTable()">
                <option value="All">All Companies</option>
                <option value="Accenture">Accenture</option>
                <option value="IBM">IBM</option>
                <option value="Infosys">Infosys</option>
                <option value="Simplilearn">Simplilearn</option>
                <option value="Wipro">Wipro</option>
                <option value="TCS">TCS</option>
                <option value="Capgemini">Capgemini</option>
                <option value="Deloitte">Deloitte</option>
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
                  <th>Company</th>
                  <th>Package</th>
                  <th>Offer Date</th>
                  <th>Status</th>
                  <th style="text-align: right;">Actions</th>
                </tr>
              </thead>
              <tbody id="placementsTbody">
                <!-- Populated via Javascript -->
              </tbody>
            </table>
          </div>

          <div class="table-footer">
            <span id="tableShowingCount">Showing 1 to 8 of 412 placements</span>
            <div class="pagination-wrap">
              <button type="button" class="page-btn" onclick="goToPage(1)" title="Previous"><i class="fa-solid fa-chevron-left" style="font-size: 10px;"></i></button>
              <button type="button" class="page-btn active" onclick="goToPage(1)">1</button>
              <button type="button" class="page-btn" onclick="goToPage(2)">2</button>
              <button type="button" class="page-btn" onclick="goToPage(3)">3</button>
              <button type="button" class="page-btn" onclick="goToPage(4)">4</button>
              <button type="button" class="page-btn" onclick="goToPage(5)">5</button>
              <span style="color: #94A3B8; padding: 0 4px;">...</span>
              <button type="button" class="page-btn" onclick="goToPage(52)">52</button>
              <button type="button" class="page-btn" onclick="goToPage(2)" title="Next"><i class="fa-solid fa-chevron-right" style="font-size: 10px;"></i></button>
            </div>
          </div>
        </div>

        <!-- Right Panel: Placement Summary -->
        <div class="summary-card">
          <div>
            <div class="card-header-clean" style="margin-bottom: 8px;">
              <div class="card-title-group">
                <div class="mini-icon bg-blue-light text-blue">
                  <i class="fa-regular fa-file-lines"></i>
                </div>
                <h3>Placement Summary</h3>
              </div>
            </div>

            <div class="summary-list">
              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-graduation-cap text-purple"></i>
                  <span>Total Eligible Students</span>
                </div>
                <div class="summary-val" id="sumEligible">: 589</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-users text-blue"></i>
                  <span>Students Placed</span>
                </div>
                <div class="summary-val" id="sumPlaced">: 412</div>
              </div>

              <div class="summary-item highlight-row">
                <div class="summary-left">
                  <i class="fa-solid fa-bullseye text-green"></i>
                  <span style="font-weight: 700; color: #065F46;">Placement Rate</span>
                </div>
                <div class="summary-val highlight-val" id="sumRate">: 70%</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-layer-group text-orange"></i>
                  <span>Avg. Package</span>
                </div>
                <div class="summary-val" id="sumAvgPkg">: ₹7.8 LPA</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-sack-dollar text-purple"></i>
                  <span>Highest Package</span>
                </div>
                <div class="summary-val" id="sumHighestPkg">: ₹15.0 LPA</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-solid fa-building text-blue"></i>
                  <span>Companies Hired</span>
                </div>
                <div class="summary-val" id="sumCompanies">: 250+</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-file-lines text-purple"></i>
                  <span>Total Offers</span>
                </div>
                <div class="summary-val" id="sumOffers">: 428</div>
              </div>

              <div class="summary-item">
                <div class="summary-left">
                  <i class="fa-regular fa-circle-check text-green"></i>
                  <span>Offer Acceptance Rate</span>
                </div>
                <div class="summary-val" id="sumAcceptance">: 96%</div>
              </div>
            </div>
          </div>

          <div>
            <button type="button" class="btn btn-primary btn-block" onclick="viewDetailedReport()">
              <i class="fa-solid fa-arrow-up-right-from-square"></i>
              <span>View Detailed Placement Report</span>
            </button>
          </div>
        </div>
      </section>
    </div>
  </main>

  <!-- ================= PLACEMENT DETAILS MODAL ================= -->
  <div class="modal-overlay" id="placementDetailsModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3 id="modalStudentTitle">Student Placement Offer</h3>
        <button type="button" class="close-modal-btn" onclick="closeModal('placementDetailsModal')">&times;</button>
      </div>
      <div class="modal-body" id="modalStudentBody">
        <!-- Injected dynamically -->
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeModal('placementDetailsModal')">Close</button>
        <button type="button" class="btn btn-primary" onclick="showToast('Downloading verified offer letter and credential pack...')">
          <i class="fa-solid fa-download"></i> Download Offer Dossier
        </button>
      </div>
    </div>
  </div>

  <!-- ================= ADD NEW PLACEMENT MODAL ================= -->
  <div class="modal-overlay" id="newPlacementModal">
    <div class="modal-card">
      <div class="modal-header">
        <h3>Record New Placement</h3>
        <button type="button" class="close-modal-btn" onclick="closeModal('newPlacementModal')">&times;</button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label>Student Full Name</label>
          <input type="text" id="newStudentName" class="form-control" placeholder="e.g. Tanvi Agarwal">
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Course</label>
            <select id="newStudentCourse" class="form-control">
              <option value="Data Analytics">Data Analytics</option>
              <option value="Data Science">Data Science</option>
              <option value="Full Stack Developer">Full Stack Developer</option>
              <option value="Digital Marketing">Digital Marketing</option>
              <option value="Python Full Stack">Python Full Stack</option>
            </select>
          </div>
          <div class="form-group">
            <label>Batch</label>
            <input type="text" id="newStudentBatch" class="form-control" value="Batch 2026-A">
          </div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
          <div class="form-group">
            <label>Company</label>
            <input type="text" id="newStudentCompany" class="form-control" placeholder="e.g. Google / Microsoft / Accenture">
          </div>
          <div class="form-group">
            <label>Annual Package</label>
            <input type="text" id="newStudentPackage" class="form-control" placeholder="e.g. ₹9.0 LPA" value="₹9.0 LPA">
          </div>
        </div>
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-outline" onclick="closeModal('newPlacementModal')">Cancel</button>
        <button type="button" class="btn btn-primary" onclick="submitNewPlacement()">
          <i class="fa-solid fa-check"></i> Save Placement
        </button>
      </div>
    </div>
  </div>

{HELPER_JS}

  <!-- ================= PLACEMENT REPORTS LOGIC SCRIPT ================= -->
  <script>
    // Initial static dataset matching media_1796049692037.jpg
    const DEFAULT_PLACEMENTS = [
      {{
        _id: 'plc_1',
        order: 1,
        studentName: 'Ananya Kumar',
        initials: 'AK',
        avatarBg: '#E0F2FE',
        avatarColor: '#0284C7',
        course: 'Data Analytics',
        courseBadgeClass: 'badge-blue',
        company: 'Accenture',
        companyLogoType: 'accenture',
        package: '₹8.5 LPA',
        packageNum: 8.5,
        offerDate: 'Nov 20, 2026',
        status: 'Placed',
        batch: 'Batch 2026-A'
      }},
      {{
        _id: 'plc_2',
        order: 2,
        studentName: 'Rahul Sharma',
        initials: 'RS',
        avatarBg: '#F3E8FF',
        avatarColor: '#7C3AED',
        course: 'Data Science',
        courseBadgeClass: 'badge-purple',
        company: 'IBM',
        companyLogoType: 'ibm',
        package: '₹11.0 LPA',
        packageNum: 11.0,
        offerDate: 'Nov 18, 2026',
        status: 'Placed',
        batch: 'Batch 2026-A'
      }},
      {{
        _id: 'plc_3',
        order: 3,
        studentName: 'Priya Verma',
        initials: 'PV',
        avatarBg: '#FCE7F3',
        avatarColor: '#DB2777',
        course: 'Full Stack Developer',
        courseBadgeClass: 'badge-indigo',
        company: 'Infosys',
        companyLogoType: 'infosys',
        package: '₹7.0 LPA',
        packageNum: 7.0,
        offerDate: 'Nov 15, 2026',
        status: 'Placed',
        batch: 'Batch 2026-B'
      }},
      {{
        _id: 'plc_4',
        order: 4,
        studentName: 'Vikram Kumar',
        initials: 'VK',
        avatarBg: '#DCFCE7',
        avatarColor: '#16A34A',
        course: 'Digital Marketing',
        courseBadgeClass: 'badge-yellow',
        company: 'Simplilearn',
        companyLogoType: 'simplilearn',
        package: '₹6.0 LPA',
        packageNum: 6.0,
        offerDate: 'Nov 12, 2026',
        status: 'Placed',
        batch: 'Batch 2026-B'
      }},
      {{
        _id: 'plc_5',
        order: 5,
        studentName: 'Sneha Murthy',
        initials: 'SM',
        avatarBg: '#E0E7FF',
        avatarColor: '#4F46E5',
        course: 'Python Full Stack',
        courseBadgeClass: 'badge-pink',
        company: 'Wipro',
        companyLogoType: 'wipro',
        package: '₹9.5 LPA',
        packageNum: 9.5,
        offerDate: 'Nov 10, 2026',
        status: 'Placed',
        batch: 'Batch 2026-C'
      }},
      {{
        _id: 'plc_6',
        order: 6,
        studentName: 'Kiran Reddy',
        initials: 'KR',
        avatarBg: '#FEE2E2',
        avatarColor: '#DC2626',
        course: 'Data Analytics',
        courseBadgeClass: 'badge-blue',
        company: 'TCS',
        companyLogoType: 'tcs',
        package: '₹8.0 LPA',
        packageNum: 8.0,
        offerDate: 'Nov 08, 2026',
        status: 'Placed',
        batch: 'Batch 2026-C'
      }},
      {{
        _id: 'plc_7',
        order: 7,
        studentName: 'Meera Nair',
        initials: 'MN',
        avatarBg: '#ECFDF5',
        avatarColor: '#059669',
        course: 'Data Science',
        courseBadgeClass: 'badge-purple',
        company: 'Capgemini',
        companyLogoType: 'capgemini',
        package: '₹10.0 LPA',
        packageNum: 10.0,
        offerDate: 'Nov 06, 2026',
        status: 'Placed',
        batch: 'Batch 2026-D'
      }},
      {{
        _id: 'plc_8',
        order: 8,
        studentName: 'Arjun Patel',
        initials: 'AP',
        avatarBg: '#FEF3C7',
        avatarColor: '#D97706',
        course: 'Full Stack Developer',
        courseBadgeClass: 'badge-indigo',
        company: 'Deloitte',
        companyLogoType: 'deloitte',
        package: '₹12.0 LPA',
        packageNum: 12.0,
        offerDate: 'Nov 05, 2026',
        status: 'Placed',
        batch: 'Batch 2026-D'
      }}
    ];

    let currentPlacements = [...DEFAULT_PLACEMENTS];
    let trendChartInstance = null;
    let donutChartInstance = null;
    let barChartInstance = null;

    document.addEventListener('DOMContentLoaded', () => {{
      initPlacementTrendChart();
      initCourseDonutChart();
      initPackageBarChart();
      fetchPlacementReportData();
    }});

    // Fetch placement reports from backend
    async function fetchPlacementReportData() {{
      try {{
        const res = await fetch('/api/admin/reports/placements');
        if (res.ok) {{
          const data = await res.json();
          if (data && data.success) {{
            if (data.placements && data.placements.length > 0) {{
              currentPlacements = data.placements;
            }}
            if (data.kpiSummary) {{
              updateKPICards(data.kpiSummary);
            }}
            if (data.placementTrend && trendChartInstance) {{
              trendChartInstance.data.labels = data.placementTrend.labels;
              trendChartInstance.data.datasets[0].data = data.placementTrend.values;
              trendChartInstance.update();
            }}
          }}
        }}
      }} catch (err) {{
        console.warn('API fetch warning, rendering fallback data:', err);
      }} finally {{
        renderPlacementsTable(currentPlacements);
      }}
    }}

    // Update KPI UI
    function updateKPICards(kpi) {{
      if (!kpi) return;
      if (kpi.eligibleStudents) {{
        document.getElementById('kpiEligible').textContent = kpi.eligibleStudents;
        document.getElementById('sumEligible').textContent = ': ' + kpi.eligibleStudents;
      }}
      if (kpi.studentsPlaced) {{
        document.getElementById('kpiPlaced').textContent = kpi.studentsPlaced;
        document.getElementById('sumPlaced').textContent = ': ' + kpi.studentsPlaced;
        document.getElementById('donutTotalCount').textContent = kpi.studentsPlaced;
      }}
      if (kpi.placementRate) {{
        document.getElementById('kpiRate').textContent = kpi.placementRate;
        document.getElementById('sumRate').textContent = ': ' + kpi.placementRate;
      }}
      if (kpi.avgPackage) {{
        document.getElementById('kpiAvgPkg').textContent = kpi.avgPackage;
        document.getElementById('sumAvgPkg').textContent = ': ' + kpi.avgPackage;
      }}
      if (kpi.highestPackage) {{
        document.getElementById('kpiHighestPkg').textContent = kpi.highestPackage;
        document.getElementById('sumHighestPkg').textContent = ': ' + kpi.highestPackage;
      }}
      if (kpi.hiringPartners) {{
        document.getElementById('kpiPartners').textContent = kpi.hiringPartners;
        document.getElementById('sumCompanies').textContent = ': ' + kpi.hiringPartners;
      }}
      if (kpi.totalOffers) {{
        document.getElementById('sumOffers').textContent = ': ' + kpi.totalOffers;
      }}
      if (kpi.offerAcceptanceRate) {{
        document.getElementById('sumAcceptance').textContent = ': ' + kpi.offerAcceptanceRate;
      }}
    }}

    // Initialize Placement Trend Line Chart
    function initPlacementTrendChart() {{
      const ctx = document.getElementById('placementTrendChart').getContext('2d');
      const gradient = ctx.createLinearGradient(0, 0, 0, 220);
      gradient.addColorStop(0, 'rgba(139, 92, 246, 0.32)');
      gradient.addColorStop(1, 'rgba(139, 92, 246, 0.01)');

      trendChartInstance = new Chart(ctx, {{
        type: 'line',
        data: {{
          labels: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
          datasets: [{{
            label: 'Placements',
            data: [22, 48, 46, 58, 65, 86],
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
                  return ` Placed: ${{ctx.parsed.y}} students`;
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
              max: 100,
              ticks: {{
                stepSize: 20,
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

    // Initialize Placement by Course Donut Chart
    function initCourseDonutChart() {{
      const ctx = document.getElementById('courseDonutChart').getContext('2d');
      donutChartInstance = new Chart(ctx, {{
        type: 'doughnut',
        data: {{
          labels: ['Data Analytics', 'Data Science', 'Full Stack Dev', 'Digital Marketing', 'Python Full Stack', 'Others'],
          datasets: [{{
            data: [99, 74, 66, 58, 45, 70],
            backgroundColor: ['#2563EB', '#8B5CF6', '#10B981', '#F59E0B', '#EC4899', '#06B6D4'],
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
                  const total = 412;
                  const pct = Math.round((val / total) * 100);
                  return ` ${{ctx.label}}: ${{val}} (${{pct}}%)`;
                }}
              }}
            }}
          }}
        }}
      }});
    }}

    // Initialize Package Distribution Bar Chart
    function initPackageBarChart() {{
      const ctx = document.getElementById('packageBarChart').getContext('2d');
      barChartInstance = new Chart(ctx, {{
        type: 'bar',
        data: {{
          labels: ['3-5 LPA', '5-8 LPA', '8-10 LPA', '10-15 LPA', '15+ LPA'],
          datasets: [{{
            label: 'Percentage',
            data: [28, 34, 22, 12, 4],
            backgroundColor: ['#2563EB', '#8B5CF6', '#10B981', '#F97316', '#EF4444'],
            borderRadius: 6,
            barPercentage: 0.65
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{
            legend: {{ display: false }},
            tooltip: {{
              callbacks: {{
                label: function(ctx) {{
                  return ` Share: ${{ctx.parsed.y}}%`;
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
              max: 40,
              ticks: {{
                stepSize: 10,
                callback: function(value) {{ return value + '%'; }},
                font: {{ family: 'Plus Jakarta Sans', size: 11 }},
                color: '#94A3B8'
              }},
              grid: {{
                color: '#F1F5F9'
              }}
            }}
          }}
        }},
        plugins: [{{
          id: 'customBarTopLabels',
          afterDatasetsDraw(chart) {{
            const {{ ctx, data }} = chart;
            chart.getDatasetMeta(0).data.forEach((bar, index) => {{
              const val = data.datasets[0].data[index];
              ctx.save();
              ctx.textAlign = 'center';
              ctx.font = 'bold 12px Plus Jakarta Sans';
              ctx.fillStyle = '#0F172A';
              ctx.fillText(val + '%', bar.x, bar.y - 6);
              ctx.restore();
            }});
          }}
        }}]
      }});
    }}

    // Helper to render stylized company logos
    function renderCompanyLogo(company) {{
      const c = (company || '').toLowerCase();
      if (c.includes('accenture')) {{
        return `<span class="company-cell"><span class="logo-accenture">&gt;</span> accenture</span>`;
      }} else if (c.includes('ibm')) {{
        return `<span class="company-cell"><span class="logo-ibm">IBM</span></span>`;
      }} else if (c.includes('infosys')) {{
        return `<span class="company-cell"><span class="logo-infosys">Infosys<span style="font-size:10px;">*</span></span></span>`;
      }} else if (c.includes('simplilearn')) {{
        return `<span class="company-cell"><span class="logo-simplilearn">simplilearn</span></span>`;
      }} else if (c.includes('wipro')) {{
        return `<span class="company-cell"><span class="logo-wipro">wipro</span></span>`;
      }} else if (c.includes('tcs')) {{
        return `<span class="company-cell"><span class="logo-tcs">tcs</span></span>`;
      }} else if (c.includes('capgemini')) {{
        return `<span class="company-cell"><span class="logo-capgemini">Capgemini</span></span>`;
      }} else if (c.includes('deloitte')) {{
        return `<span class="company-cell"><span class="logo-deloitte">Deloitte<span>.</span></span></span>`;
      }}
      return `<span class="company-cell"><i class="fa-solid fa-building text-blue"></i> ${{company}}</span>`;
    }}

    // Helper for course badge styling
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
    function renderPlacementsTable(placements) {{
      const tbody = document.getElementById('placementsTbody');
      if (!placements || placements.length === 0) {{
        tbody.innerHTML = `<tr><td colspan="8" style="text-align:center; padding: 32px; color: #64748B;">No matching placement records found</td></tr>`;
        document.getElementById('tableShowingCount').textContent = 'Showing 0 placements';
        return;
      }}

      tbody.innerHTML = placements.map((p, idx) => `
        <tr>
          <td style="color: #64748B; font-weight: 600;">${{idx + 1}}</td>
          <td>
            <div class="student-cell">
              <div class="student-avatar" style="background: ${{p.avatarBg || '#E0F2FE'}}; color: ${{p.avatarColor || '#0284C7'}};">
                ${{p.initials || 'ST'}}
              </div>
              <a href="javascript:void(0)" class="student-name" onclick="viewPlacementDetails('${{p.studentName}}')">
                ${{p.studentName}}
              </a>
            </div>
          </td>
          <td>
            <span class="course-pill ${{getCourseBadgeClass(p.course)}}">${{p.course}}</span>
          </td>
          <td>
            ${{renderCompanyLogo(p.company)}}
          </td>
          <td style="font-weight: 800; color: #0F172A;">${{p.package}}</td>
          <td style="color: #475569; font-weight: 500;">${{p.offerDate}}</td>
          <td>
            <span class="status-badge-placed">${{p.status || 'Placed'}}</span>
          </td>
          <td style="text-align: right;">
            <div class="action-icons" style="justify-content: flex-end;">
              <button type="button" class="action-icon-btn" title="View Offer Dossier" onclick="viewPlacementDetails('${{p.studentName}}')">
                <i class="fa-regular fa-eye"></i>
              </button>
              <button type="button" class="action-icon-btn" title="More Options" onclick="openPlacementMenu(event, '${{p.studentName}}')">
                <i class="fa-solid fa-ellipsis-vertical"></i>
              </button>
            </div>
          </td>
        </tr>
      `).join('');

      document.getElementById('tableShowingCount').textContent = `Showing 1 to ${{placements.length}} of 412 placements`;
    }}

    // Filter Table based on Dropdowns
    function filterPlacementsTable() {{
      const courseFilter = document.getElementById('filterCourse').value;
      const batchFilter = document.getElementById('filterBatch').value;
      const companyFilter = document.getElementById('filterCompany').value;

      let filtered = currentPlacements.filter(p => {{
        if (courseFilter !== 'All' && p.course !== courseFilter) return false;
        if (batchFilter !== 'All' && p.batch !== batchFilter) return false;
        if (companyFilter !== 'All' && p.company.toLowerCase() !== companyFilter.toLowerCase()) return false;
        return true;
      }});

      renderPlacementsTable(filtered);
    }}

    // Global Search Filter
    function handleSearch(query) {{
      if (!query || query.trim() === '') {{
        renderPlacementsTable(currentPlacements);
        return;
      }}
      const q = query.toLowerCase();
      const filtered = currentPlacements.filter(p => 
        p.studentName.toLowerCase().includes(q) ||
        p.course.toLowerCase().includes(q) ||
        p.company.toLowerCase().includes(q)
      );
      renderPlacementsTable(filtered);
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

    // View Placement Details Modal
    function viewPlacementDetails(studentName) {{
      const p = currentPlacements.find(item => item.studentName === studentName) || currentPlacements[0];
      document.getElementById('modalStudentTitle').textContent = p.studentName + ' — Placement Dossier';
      document.getElementById('modalStudentBody').innerHTML = `
        <div style="display:flex; align-items:center; gap: 14px; padding-bottom: 14px; border-bottom: 1px solid var(--border-light);">
          <div class="student-avatar" style="width:48px; height:48px; font-size:16px; background:${{p.avatarBg || '#E0F2FE'}}; color:${{p.avatarColor || '#0284C7'}};">
            ${{p.initials}}
          </div>
          <div>
            <h4 style="font-size: 16px; font-weight: 800; color: var(--text-main);">${{p.studentName}}</h4>
            <span style="font-size: 12px; color: var(--text-muted);">${{p.course}} • ${{p.batch || 'Batch 2026-A'}}</span>
          </div>
        </div>

        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 10px;">
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">HIRING COMPANY</div>
            <div style="font-size: 18px; font-weight: 800; color: var(--text-main); margin-top: 4px;">${{p.company}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">OFFER PACKAGE</div>
            <div style="font-size: 18px; font-weight: 800; color: var(--success); margin-top: 4px;">${{p.package}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">OFFER RELEASE DATE</div>
            <div style="font-size: 15px; font-weight: 700; color: var(--text-main); margin-top: 4px;">${{p.offerDate}}</div>
          </div>
          <div style="background: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11.5px; color: var(--text-muted); font-weight: 600;">ACCEPTANCE STATUS</div>
            <div style="font-size: 15px; font-weight: 700; color: var(--success); margin-top: 4px;">Accepted & Joined</div>
          </div>
        </div>

        <div style="margin-top: 10px; background: var(--success-light); border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 10px; padding: 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size: 13px; font-weight: 700; color: var(--success);"><i class="fa-solid fa-circle-check"></i> Verification Check Passed</span>
            <span style="font-size: 12px; font-weight: 700; color: #065F46;">ID: EDU-PLC-2026-${{p.order || '101'}}</span>
          </div>
          <p style="font-size: 11.5px; color: #065F46; margin-top: 4px;">Offer letter, joining verification, and background credential pack approved by the placement cell.</p>
        </div>
      `;
      openModal('placementDetailsModal');
    }}

    function openPlacementMenu(e, studentName) {{
      e.stopPropagation();
      showToast(`Options for ${{studentName}}: [Offer Letter | Contact Student | Edit Record]`);
    }}

    function viewDetailedReport() {{
      showToast('Opening Full Comprehensive Placement Analytics Report...');
      setTimeout(() => {{
        window.location.href = 'admin-reports.html';
      }}, 500);
    }}

    function goToPage(page) {{
      document.querySelectorAll('.page-btn').forEach(b => b.classList.remove('active'));
      const activeBtn = Array.from(document.querySelectorAll('.page-btn')).find(b => b.textContent.trim() === String(page));
      if (activeBtn) activeBtn.classList.add('active');
      showToast(`Navigated to page ${{page}} of placements`);
    }}

    // Export Dataset to CSV
    function exportReportData() {{
      const headers = ['#', 'Student Name', 'Course', 'Company', 'Package', 'Offer Date', 'Status', 'Batch'];
      const rows = currentPlacements.map((p, i) => [
        i + 1,
        `"${{p.studentName}}"`,
        `"${{p.course}}"`,
        `"${{p.company}}"`,
        `"${{p.package}}"`,
        `"${{p.offerDate}}"`,
        `"${{p.status || 'Placed'}}"`,
        `"${{p.batch || 'Batch 2026-A'}}"`
      ]);

      const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(e => e.join(','))].join('\\n');
      const encodedUri = encodeURI(csvContent);
      const link = document.createElement('a');
      link.setAttribute('href', encodedUri);
      link.setAttribute('download', 'Edurup_Placement_Reports.csv');
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      showToast('Placement Report CSV downloaded successfully!');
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

    function openNewPlacementModal() {{
      openModal('newPlacementModal');
    }}

    async function submitNewPlacement() {{
      const name = document.getElementById('newStudentName').value.trim();
      const course = document.getElementById('newStudentCourse').value;
      const batch = document.getElementById('newStudentBatch').value.trim() || 'Batch 2026-A';
      const company = document.getElementById('newStudentCompany').value.trim() || 'Tech Corp';
      const pkg = document.getElementById('newStudentPackage').value.trim() || '₹8.0 LPA';

      if (!name) {{
        alert('Please enter student name');
        return;
      }}

      const initials = name.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase();
      const newObj = {{
        order: currentPlacements.length + 1,
        studentName: name,
        initials: initials,
        avatarBg: '#E0F2FE',
        avatarColor: '#0284C7',
        course: course,
        company: company,
        package: pkg,
        offerDate: 'Nov 22, 2026',
        status: 'Placed',
        batch: batch
      }};

      try {{
        const res = await fetch('/api/admin/reports/placements', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify(newObj)
        }});
        if (res.ok) {{
          const saved = await res.json();
          if (saved.placement) {{
            currentPlacements.unshift(saved.placement);
          }} else {{
            currentPlacements.unshift(newObj);
          }}
        }} else {{
          currentPlacements.unshift(newObj);
        }}
      }} catch (e) {{
        currentPlacements.unshift(newObj);
      }}

      closeModal('newPlacementModal');
      renderPlacementsTable(currentPlacements);
      showToast(`Placement record for "${{name}}" saved successfully!`);
    }}
  </script>
</body>
</html>
"""
    return html_content

def main():
    content = generate_placement_reports_html()
    target_file = 'admin-placement-reports.html'
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Generated {target_file} successfully ({len(content)} chars)")

    # Create aliases for high availability
    aliases = [
        'admin-placement-report.html',
        'admin-reports-placements.html',
        'placement-reports.html',
        'admin-placements-report.html'
    ]
    for alias in aliases:
        shutil.copyfile(target_file, alias)
        print(f"Copied alias {alias}")

if __name__ == '__main__':
    main()
