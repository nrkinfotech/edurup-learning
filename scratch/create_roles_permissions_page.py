import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Roles & Permissions | Settings & Access | Edurup Learning</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

  <style>
    :root {
      --bg-sidebar: #0B132B;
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

    .header-left { display: flex; align-items: center; gap: 16px; }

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

    .search-bar-wrap { position: relative; width: 440px; max-width: 100%; }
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
      outline: none;
    }

    .header-right { display: flex; align-items: center; gap: 18px; }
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

    .user-info { line-height: 1.25; }
    .user-info .name { font-size: 13.5px; font-weight: 700; color: var(--text-main); }
    .user-info .role { font-size: 11px; font-weight: 500; color: var(--text-muted); }

    /* ---------------- PAGE CONTENT ---------------- */
    .page-content {
      padding: 18px 26px 48px;
      max-width: 1580px;
      margin: 0 auto;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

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
    }

    .breadcrumbs .sep { font-size: 10px; color: var(--text-sub); }
    .breadcrumbs .current { color: var(--primary); font-weight: 600; }

    .header-title-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-title-box { display: flex; align-items: flex-start; gap: 12px; }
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

    .page-title-text h1 { font-size: 22px; font-weight: 800; color: var(--text-main); line-height: 1.2; }
    .page-title-text p { font-size: 13px; color: var(--text-muted); margin-top: 3px; }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      border: none;
      border-radius: 10px;
      background: var(--primary);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25);
    }
    .btn-primary:hover { background: var(--primary-hover); }

    /* ---------------- 3-COLUMN WORKSPACE ---------------- */
    .roles-workspace {
      display: grid;
      grid-template-columns: 245px 1fr 270px;
      gap: 15px;
      align-items: start;
    }

    @media (max-width: 1320px) {
      .roles-workspace { grid-template-columns: 230px 1fr; }
      .summary-col { grid-column: 1 / -1; }
    }
    @media (max-width: 960px) {
      .roles-workspace { grid-template-columns: 1fr; }
    }

    .panel-card {
      background: #FFFFFF;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 15px;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .panel-head-title {
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text-main);
      margin-bottom: 12px;
    }

    /* Left Column: Roles List */
    .roles-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .role-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 11px;
      border: 1px solid var(--border-light);
      border-radius: 11px;
      background: #FFFFFF;
      cursor: pointer;
      transition: all 0.15s;
    }

    .role-item:hover { background: #F8FAFC; border-color: #CBD5E1; }
    .role-item.selected {
      background: #EFF6FF;
      border-color: #3B82F6;
      box-shadow: 0 0 0 1px #3B82F6;
    }

    .role-item-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .role-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 14px;
      flex-shrink: 0;
    }

    .role-name { font-size: 12.5px; font-weight: 700; color: var(--text-main); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .role-users { font-size: 10.5px; color: var(--text-muted); margin-top: 1px; }

    .st-active {
      padding: 2px 8px;
      border-radius: 6px;
      background: #DCFCE7;
      color: #15803D;
      font-size: 10px;
      font-weight: 700;
      flex-shrink: 0;
    }

    .st-inactive {
      padding: 2px 8px;
      border-radius: 6px;
      background: #F1F5F9;
      color: #475569;
      font-size: 10px;
      font-weight: 700;
      flex-shrink: 0;
    }

    /* Middle Column: Editor */
    .edit-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 12px;
    }

    .edit-head-left {
      display: flex;
      align-items: flex-start;
      gap: 10px;
    }

    .edit-head h2 { font-size: 16px; font-weight: 800; color: var(--text-main); line-height: 1.25; }
    .edit-head p { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }

    .status-toggle-wrap {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .toggle-switch {
      position: relative;
      width: 40px;
      height: 22px;
      flex-shrink: 0;
      display: inline-block;
    }
    .toggle-switch input { opacity: 0; width: 0; height: 0; }
    .toggle-slider {
      position: absolute;
      cursor: pointer;
      inset: 0;
      background: #CBD5E1;
      border-radius: 999px;
      transition: 0.2s;
    }
    .toggle-slider::before {
      position: absolute;
      content: "";
      height: 16px;
      width: 16px;
      left: 3px;
      bottom: 3px;
      background: #FFFFFF;
      border-radius: 50%;
      transition: 0.2s;
    }
    .toggle-switch input:checked + .toggle-slider { background: #16A34A; }
    .toggle-switch input:checked + .toggle-slider::before { transform: translateX(18px); }

    /* Sub-Tabs */
    .sub-tabs {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
      margin-bottom: 14px;
    }

    .sub-tab-btn {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }

    .sub-tab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #FFFFFF;
    }

    /* Matrix Bar */
    .matrix-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
      font-size: 12.5px;
      font-weight: 700;
    }

    .chk-lbl {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      cursor: pointer;
    }

    .chk-lbl input[type="checkbox"], .perm-table input[type="checkbox"] {
      width: 15px;
      height: 15px;
      accent-color: #2563EB;
      cursor: pointer;
    }

    /* Permissions Matrix Table */
    .table-wrap { overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }
    .perm-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }

    .perm-table th {
      background: #FAFBFD;
      color: var(--text-muted);
      font-weight: 700;
      font-size: 11px;
      padding: 9px 10px;
      border-bottom: 1px solid var(--border);
      text-align: center;
    }

    .perm-table th:first-child { text-align: left; }

    .perm-table td {
      padding: 9px 10px;
      border-bottom: 1px solid var(--border-light);
      text-align: center;
      vertical-align: middle;
    }

    .perm-table td:first-child {
      text-align: left;
      font-weight: 600;
      color: var(--text-main);
      white-space: nowrap;
    }

    .mod-cell {
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .mod-cell i { width: 15px; color: var(--text-muted); text-align: center; }

    .editor-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      gap: 10px;
      flex-wrap: wrap;
    }

    .btn-outline {
      padding: 8px 14px;
      border: 1px solid var(--border);
      border-radius: 9px;
      background: #FFFFFF;
      color: var(--text-main);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .btn-outline:hover { background: #F8FAFC; }

    /* Right Column: Summary */
    .sum-role-head {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14px;
      font-weight: 800;
      color: var(--text-main);
      padding-bottom: 10px;
      border-bottom: 1px solid var(--border-light);
      margin-bottom: 10px;
    }

    .sum-kv-list {
      display: flex;
      flex-direction: column;
      gap: 7px;
      margin-bottom: 13px;
    }

    .sum-kv {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
    }
    .sum-kv span.k { color: var(--text-muted); font-weight: 600; }
    .sum-kv span.v { font-weight: 800; color: var(--text-main); }

    .access-list-title {
      font-size: 12.5px;
      font-weight: 800;
      margin-bottom: 8px;
      padding-top: 10px;
      border-top: 1px solid var(--border-light);
    }

    .access-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .access-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-main);
    }

    .access-row-left {
      display: flex;
      align-items: center;
      gap: 7px;
    }
    .access-row-left i { width: 14px; color: var(--text-muted); text-align: center; }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.55);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 999;
      padding: 16px;
    }
    .modal-backdrop.open { display: flex; }

    .modal-card {
      background: #FFFFFF;
      border-radius: 16px;
      width: 100%;
      max-width: 440px;
      padding: 22px;
      box-shadow: 0 20px 50px rgba(15, 23, 42, 0.25);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .modal-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 10px;
    }
    .modal-close { background: none; border: none; font-size: 18px; color: var(--text-muted); cursor: pointer; }
    .m-field { display: flex; flex-direction: column; gap: 5px; }
    .m-field label { font-size: 11.5px; font-weight: 700; }
    .m-field input, .m-field textarea {
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 12.5px;
      outline: none;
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
          <input type="text" id="topSearchInput" placeholder="Search roles, permissions or modules..." onkeyup="filterModulesAndRoles(this.value)">
        </div>
      </div>

      <div class="header-right">
        <button class="header-icon-btn" onclick="showToast('All 9 role permission matrices are active')" title="Notifications">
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
        <a href="admin-roles-permissions.html">Settings & Access</a>
        <span class="sep"><i class="fa-solid fa-chevron-right"></i></span>
        <span class="current">Roles & Permissions</span>
      </div>

      <!-- HEADER BAR -->
      <div class="header-title-bar">
        <div class="page-title-box">
          <div class="page-icon-badge">
            <i class="fa-solid fa-user-shield"></i>
          </div>
          <div class="page-title-text">
            <h1>Roles & Permissions</h1>
            <p>Create roles, assign platform permissions and control access to modules and data.</p>
          </div>
        </div>

        <button class="btn-primary" onclick="openCreateRoleModal()">
          <i class="fa-solid fa-plus"></i> Create Role
        </button>
      </div>

      <!-- 3-COLUMN WORKSPACE -->
      <div class="roles-workspace">

        <!-- COL 1: ROLES LIST -->
        <div class="panel-card">
          <div class="panel-head-title" id="rolesHeading">Roles (9)</div>
          <div class="roles-list" id="rolesList"></div>
        </div>

        <!-- COL 2: ROLE EDITOR -->
        <div class="panel-card">
          <div class="edit-head">
            <div class="edit-head-left">
              <div class="role-icon" id="editRoleIcon" style="background:#DCFCE7;color:#16A34A;">
                <i class="fa-solid fa-graduation-cap"></i>
              </div>
              <div>
                <h2 id="editRoleTitle">Edit Role: Academic Manager</h2>
                <p id="editRoleDesc">Manage permissions for course, batch, student and academic operations.</p>
              </div>
            </div>

            <div class="status-toggle-wrap">
              <span class="st-active" id="editStatusBadge">Active</span>
              <label class="toggle-switch">
                <input type="checkbox" id="editStatusToggle" checked onchange="toggleRoleStatus()">
                <span class="toggle-slider"></span>
              </label>
            </div>
          </div>

          <!-- TABS -->
          <div class="sub-tabs">
            <button class="sub-tab-btn active" onclick="switchSubTab(this, 'tabPerms')">
              <i class="fa-solid fa-shield-halved"></i> Permissions
            </button>
            <button class="sub-tab-btn" onclick="switchSubTab(this, 'tabUsers')" id="tabUsersBtn">
              <i class="fa-solid fa-users"></i> Users (2)
            </button>
            <button class="sub-tab-btn" onclick="switchSubTab(this, 'tabDetails')">
              <i class="fa-regular fa-file-lines"></i> Role Details
            </button>
          </div>

          <!-- TAB 1: PERMISSIONS MATRIX -->
          <div id="tabPerms">
            <div class="matrix-bar">
              <label class="chk-lbl"><input type="checkbox" checked disabled> Module Permissions</label>
              <label class="chk-lbl" style="font-size:12px;">
                <input type="checkbox" id="chkSelectAll" onchange="toggleAllPermissions(this.checked)"> Select All Permissions
              </label>
            </div>

            <div class="table-wrap">
              <table class="perm-table">
                <thead>
                  <tr>
                    <th>Module</th>
                    <th>View</th>
                    <th>Create</th>
                    <th>Edit</th>
                    <th>Delete</th>
                    <th>Approve</th>
                    <th>Export</th>
                  </tr>
                </thead>
                <tbody id="permMatrixBody"></tbody>
              </table>
            </div>
          </div>

          <!-- TAB 2: ASSIGNED USERS -->
          <div id="tabUsers" style="display:none;padding:8px 0;">
            <div style="font-size:13px;font-weight:700;margin-bottom:8px;">Users Assigned to this Role</div>
            <div id="assignedUsersList" style="display:flex;flex-direction:column;gap:8px;"></div>
          </div>

          <!-- TAB 3: ROLE DETAILS -->
          <div id="tabDetails" style="display:none;padding:8px 0;">
            <div class="m-field" style="margin-bottom:10px;">
              <label>Role Name</label>
              <input type="text" id="detEditName">
            </div>
            <div class="m-field">
              <label>Description</label>
              <textarea rows="3" id="detEditDesc"></textarea>
            </div>
          </div>

          <!-- FOOTER BUTTONS -->
          <div class="editor-footer">
            <button type="button" class="btn-outline" onclick="resetCurrentRole()">
              <i class="fa-solid fa-rotate-left"></i> Reset to Default
            </button>

            <div style="display:flex;gap:8px;">
              <button type="button" class="btn-outline" onclick="loadRoles(selectedRoleId)">Cancel</button>
              <button type="button" class="btn-primary" onclick="saveCurrentRole()">
                <i class="fa-regular fa-floppy-disk"></i> Save Changes
              </button>
            </div>
          </div>
        </div>

        <!-- COL 3: ROLE SUMMARY -->
        <div class="panel-card summary-col">
          <div class="panel-head-title" style="margin-bottom:8px;">Role Summary</div>
          <div class="sum-role-head">
            <i class="fa-solid fa-graduation-cap" id="sumIcon" style="color:#2563EB;"></i>
            <span id="sumRoleName">Academic Manager</span>
          </div>

          <div class="sum-kv-list">
            <div class="sum-kv">
              <span class="k">Status</span>
              <span class="st-active" id="sumStatus">Active</span>
            </div>
            <div class="sum-kv">
              <span class="k">Users Assigned</span>
              <span class="v" id="sumUsers">2</span>
            </div>
            <div class="sum-kv">
              <span class="k">Total Permissions</span>
              <span class="v" id="sumPermsCount">42 / 72</span>
            </div>
          </div>

          <div class="access-list-title" id="sumAccessTitle">Module Access (10 of 12)</div>
          <div class="access-list" id="sumAccessList"></div>
        </div>

      </div>
    </div>
  </main>

  <!-- CREATE ROLE MODAL -->
  <div class="modal-backdrop" id="createRoleModal">
    <div class="modal-card">
      <div class="modal-head">
        <h3 style="font-size:16px;font-weight:800;">Create Role</h3>
        <button class="modal-close" onclick="closeModal('createRoleModal')">&times;</button>
      </div>
      <div class="m-field">
        <label>Role Name *</label>
        <input type="text" id="newRoleName" placeholder="e.g., Placement Coordinator">
      </div>
      <div class="m-field">
        <label>Description</label>
        <textarea rows="3" id="newRoleDesc" placeholder="Describe responsibilities and access scope"></textarea>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:6px;">
        <button class="btn-outline" onclick="closeModal('createRoleModal')">Cancel</button>
        <button class="btn-primary" onclick="submitNewRole()">Create Role</button>
      </div>
    </div>
  </div>

  <!-- ================= JAVASCRIPT ================= -->
  <script>
    let allRoles = [];
    let selectedRoleId = null;
    let searchTerm = '';

    const MODULE_ICONS = {
      'Students Management': 'fa-users',
      'Learning Management (LMS)': 'fa-book-open',
      'Courses & Batches': 'fa-layer-group',
      'Tasks & Projects': 'fa-list-check',
      'Internship Management': 'fa-briefcase',
      'Companies & Mentors': 'fa-building',
      'Attendance & Reports': 'fa-calendar-check',
      'Certificates & LOR': 'fa-award',
      'Reports & Analytics': 'fa-chart-column',
      'Finance': 'fa-coins',
      'Communications': 'fa-bullhorn',
      'Settings & Access': 'fa-gear'
    };

    function getCurrentRole() {
      return allRoles.find(r => r._id === selectedRoleId);
    }

    function renderRolesList() {
      const container = document.getElementById('rolesList');
      const filtered = allRoles.filter(r => !searchTerm || r.name.toLowerCase().includes(searchTerm));
      document.getElementById('rolesHeading').textContent = `Roles (${allRoles.length})`;
      container.innerHTML = filtered.map(r => `
        <div class="role-item ${r._id === selectedRoleId ? 'selected' : ''}" onclick="selectRole('${r._id}')">
          <div class="role-item-left">
            <div class="role-icon" style="background:${r.iconBg || '#EFF6FF'};color:${r.iconColor || '#2563EB'};">
              <i class="fa-solid ${r.icon || 'fa-user-shield'}"></i>
            </div>
            <div style="min-width:0;">
              <div class="role-name">${r.name}</div>
              <div class="role-users">${r.usersCount} ${r.usersCount === 1 ? 'User' : 'Users'}</div>
            </div>
          </div>
          <span class="${r.status === 'Active' ? 'st-active' : 'st-inactive'}">${r.status}</span>
        </div>
      `).join('');
    }

    function renderMatrixAndSummary() {
      const role = getCurrentRole();
      if (!role) return;

      document.getElementById('editRoleIcon').style.background = role.iconBg || '#EFF6FF';
      document.getElementById('editRoleIcon').style.color = role.iconColor || '#2563EB';
      document.getElementById('editRoleIcon').innerHTML = `<i class="fa-solid ${role.icon || 'fa-user-shield'}"></i>`;
      document.getElementById('editRoleTitle').textContent = `Edit Role: ${role.name}`;
      document.getElementById('editRoleDesc').textContent = role.description || '';

      const isActive = role.status === 'Active';
      const stBadge = document.getElementById('editStatusBadge');
      stBadge.textContent = role.status;
      stBadge.className = isActive ? 'st-active' : 'st-inactive';
      document.getElementById('editStatusToggle').checked = isActive;
      document.getElementById('tabUsersBtn').innerHTML = `<i class="fa-solid fa-users"></i> Users (${role.usersCount})`;

      document.getElementById('detEditName').value = role.name;
      document.getElementById('detEditDesc').value = role.description || '';

      const usersList = role.assignedUsers && role.assignedUsers.length
        ? role.assignedUsers
        : ['No direct users assigned yet'];
      document.getElementById('assignedUsersList').innerHTML = usersList.map(u => `
        <div style="padding:8px 12px;border:1px solid var(--border-light);border-radius:8px;background:#FAFBFD;font-size:12.5px;font-weight:600;">
          <i class="fa-regular fa-user" style="color:var(--primary);margin-right:8px;"></i>${u}
        </div>
      `).join('');

      const perms = role.modulePermissions || [];
      let totalChecked = 0;
      let totalPossible = perms.length * 6;
      let activeModulesCount = 0;

      const filteredPerms = perms.filter(p => !searchTerm || p.module.toLowerCase().includes(searchTerm));

      document.getElementById('permMatrixBody').innerHTML = filteredPerms.map((p, idx) => {
        const realIdx = perms.findIndex(x => x.module === p.module);
        return `
          <tr>
            <td>
              <span class="mod-cell">
                <i class="fa-solid ${MODULE_ICONS[p.module] || 'fa-folder'}"></i>
                ${p.module}
              </span>
            </td>
            ${['view', 'create', 'edit', 'delete', 'approve', 'export'].map(act => `
              <td>
                <input type="checkbox" ${p[act] ? 'checked' : ''} onchange="togglePerm(${realIdx}, '${act}', this.checked)">
              </td>
            `).join('')}
          </tr>
        `;
      }).join('');

      perms.forEach(p => {
        const rowCnt = ['view', 'create', 'edit', 'delete', 'approve', 'export'].filter(a => p[a]).length;
        totalChecked += rowCnt;
        if (rowCnt > 0) activeModulesCount++;
      });

      document.getElementById('chkSelectAll').checked = totalPossible > 0 && totalChecked === totalPossible;

      // Update Summary Panel
      document.getElementById('sumIcon').className = `fa-solid ${role.icon || 'fa-user-shield'}`;
      document.getElementById('sumRoleName').textContent = role.name;
      const sumSt = document.getElementById('sumStatus');
      sumSt.textContent = role.status;
      sumSt.className = isActive ? 'st-active' : 'st-inactive';
      document.getElementById('sumUsers').textContent = role.usersCount;
      document.getElementById('sumPermsCount').textContent = `${totalChecked} / ${totalPossible}`;
      document.getElementById('sumAccessTitle').textContent = `Module Access (${activeModulesCount} of ${perms.length})`;

      document.getElementById('sumAccessList').innerHTML = perms.map(p => {
        const hasAny = ['view', 'create', 'edit', 'delete', 'approve', 'export'].some(a => p[a]);
        return `
          <div class="access-row">
            <span class="access-row-left">
              <i class="fa-solid ${MODULE_ICONS[p.module] || 'fa-folder'}"></i>
              ${p.module}
            </span>
            ${hasAny
              ? '<i class="fa-solid fa-circle-check" style="color:#16A34A;font-size:13px;"></i>'
              : '<i class="fa-solid fa-circle-xmark" style="color:#EF4444;font-size:13px;"></i>'}
          </div>
        `;
      }).join('');
    }

    function selectRole(id) {
      selectedRoleId = id;
      renderRolesList();
      renderMatrixAndSummary();
    }

    function togglePerm(modIdx, act, val) {
      const role = getCurrentRole();
      if (!role || !role.modulePermissions[modIdx]) return;
      role.modulePermissions[modIdx][act] = val;
      renderMatrixAndSummary();
    }

    function toggleAllPermissions(checked) {
      const role = getCurrentRole();
      if (!role) return;
      role.modulePermissions.forEach(p => {
        ['view', 'create', 'edit', 'delete', 'approve', 'export'].forEach(a => { p[a] = checked; });
      });
      renderMatrixAndSummary();
    }

    function toggleRoleStatus() {
      const role = getCurrentRole();
      if (!role) return;
      role.status = document.getElementById('editStatusToggle').checked ? 'Active' : 'Inactive';
      renderRolesList();
      renderMatrixAndSummary();
    }

    function switchSubTab(btn, tabId) {
      document.querySelectorAll('.sub-tab-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      ['tabPerms', 'tabUsers', 'tabDetails'].forEach(id => {
        document.getElementById(id).style.display = (id === tabId) ? '' : 'none';
      });
    }

    function filterModulesAndRoles(val) {
      searchTerm = (val || '').trim().toLowerCase();
      renderRolesList();
      renderMatrixAndSummary();
    }

    function saveCurrentRole() {
      const role = getCurrentRole();
      if (!role) return;
      role.name = document.getElementById('detEditName').value.trim() || role.name;
      role.description = document.getElementById('detEditDesc').value.trim();

      fetch(`/api/admin/settings/roles/${role._id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: role.name,
          description: role.description,
          status: role.status,
          modulePermissions: role.modulePermissions
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          allRoles = res.roles || allRoles;
          renderRolesList();
          renderMatrixAndSummary();
          showToast(res.message);
        }
      });
    }

    function resetCurrentRole() {
      const role = getCurrentRole();
      if (!role) return;
      fetch(`/api/admin/settings/roles/${role._id}/reset`, { method: 'POST' })
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allRoles = res.roles || allRoles;
            renderRolesList();
            renderMatrixAndSummary();
            showToast(res.message);
          }
        });
    }

    function openCreateRoleModal() { document.getElementById('createRoleModal').classList.add('open'); }
    function closeModal(id) { document.getElementById(id).classList.remove('open'); }

    function submitNewRole() {
      const name = document.getElementById('newRoleName').value.trim();
      if (!name) {
        showToast('Please enter a role name');
        return;
      }
      fetch('/api/admin/settings/roles/create', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          description: document.getElementById('newRoleDesc').value.trim(),
          status: 'Active'
        })
      })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          allRoles = res.roles || [];
          closeModal('createRoleModal');
          if (res.role) selectedRoleId = res.role._id;
          renderRolesList();
          renderMatrixAndSummary();
          showToast(res.message);
        }
      });
    }

    function loadRoles(keepId) {
      fetch('/api/admin/settings/roles')
        .then(r => r.json())
        .then(res => {
          if (res.success) {
            allRoles = res.roles || [];
            if (keepId) {
              selectedRoleId = keepId;
            } else {
              const acad = allRoles.find(r => r.key === 'academic-manager') || allRoles[0];
              selectedRoleId = acad ? acad._id : null;
            }
            renderRolesList();
            renderMatrixAndSummary();
          }
        });
    }

    window.addEventListener('DOMContentLoaded', () => loadRoles());
  </script>
</body>
</html>
"""

for fname in [
    'admin-roles-permissions.html',
    'admin-settings-roles.html',
    'settings-roles.html',
    'roles-permissions.html'
]:
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

print("Generated admin-roles-permissions.html and aliases successfully!")
