import re
import os

PAGES_CONFIG = {
    'admin-dashboard.html': 'dashboard',
    'admin-students.html': 'students-all',
    'admin-add-student.html': 'students-add',
    'admin-batches.html': 'students-batches',
    'admin-progress.html': 'students-progress',
    'admin-active-dropped.html': 'students-active-dropped',
    'admin-courses.html': 'learning-courses',
    'admin-modules.html': 'learning-modules',
    'admin-recorded-classes.html': 'learning-recorded',
    'admin-quizzes.html': 'learning-quizzes',
    'admin-resources.html': 'learning-resources',
    'admin-companies.html': 'companies-all',
    'admin-internships.html': 'internships-all',
    'admin-internship-postings.html': 'companies-internships',
    'admin-projects.html': 'internships-projects',
    'admin-mentors.html': 'internships-mentors',
    'admin-internship-mentors.html': 'internships-mentors',
    'admin-all-mentors.html': 'companies-mentors',
    'admin-applications.html': 'internships-applications',
    'admin-tasks.html': 'tasks-all',
    'admin-all-projects.html': 'tasks-projects',
    'admin-task-submissions.html': 'tasks-submissions',
    'admin-project-submissions.html': 'tasks-project-submissions',
    'admin-recurring-tasks.html': 'tasks-recurring',
    'admin-assign-tasks.html': 'tasks-assign',
    'admin-partner-requests.html': 'companies-requests',
    'admin-partner-request.html': 'companies-requests',
    'admin-certificates.html': 'certificates-all',
    'admin-certificate.html': 'certificates-all',
    'admin-certificates-overview.html': 'certificates-overview',
    'admin-lor-overview.html': 'certificates-overview',
    'admin-course-reports.html': 'reports-courses',
    'admin-course-report.html': 'reports-courses',
    'admin-reports-courses.html': 'reports-courses',
    'course-reports.html': 'reports-courses',
    'admin-student-reports.html': 'reports-students',
    'admin-student-report.html': 'reports-students',
    'admin-reports-students.html': 'reports-students',
    'student-reports.html': 'reports-students',
    'admin-trainer-reports.html': 'attendance-trainer',
    'admin-trainer-report.html': 'attendance-trainer',
    'admin-templates.html': 'certificates-templates',
    'admin-template.html': 'certificates-templates',
    'admin-lor.html': 'certificates-lor',
    'admin-lors.html': 'certificates-lor',
    'admin-certificate-requests.html': 'certificates-requests',
    'admin-requests.html': 'certificates-requests',
    'admin-verification.html': 'certificates-verification',
    'admin-verify.html': 'certificates-verification',
    'admin-certificates-settings.html': 'certificates-settings',
    'admin-certificate-settings.html': 'certificates-settings',
    'admin-settings.html': 'certificates-settings',
    'admin-reports.html': 'reports-overview',
    'admin-reports-overview.html': 'reports-overview',
    'admin-analytics.html': 'reports-overview',
    'admin-analytics-overview.html': 'reports-overview',
    'admin-internship-reports.html': 'reports-internships',
    'admin-internship-report.html': 'reports-internships',
    'admin-reports-internships.html': 'reports-internships',
    'internship-reports.html': 'reports-internships',
    'admin-placement-reports.html': 'reports-placements',
    'admin-placement-report.html': 'reports-placements',
    'admin-reports-placements.html': 'reports-placements',
    'placement-reports.html': 'reports-placements',
    'admin-certificate-reports.html': 'reports-certificates',
    'admin-certificates-reports.html': 'reports-certificates',
    'admin-lor-reports.html': 'reports-certificates',
    'admin-reports-certificates.html': 'reports-certificates',
    'certificate-reports.html': 'reports-certificates',
    'admin-custom-reports.html': 'reports-custom',
    'admin-custom-report.html': 'reports-custom',
    'admin-reports-custom.html': 'reports-custom',
    'custom-reports.html': 'reports-custom',
    'admin-finance.html': 'finance-overview',
    'admin-finance-overview.html': 'finance-overview',
    'finance-overview.html': 'finance-overview',
    'admin-finance-dashboard.html': 'finance-overview',
    'admin-fees-payments.html': 'finance-payments',
    'admin-finance-payments.html': 'finance-payments',
    'admin-payments.html': 'finance-payments',
    'fees-payments.html': 'finance-payments',
    'admin-invoices.html': 'finance-invoices',
    'admin-finance-invoices.html': 'finance-invoices',
    'admin-invoice.html': 'finance-invoices',
    'invoices.html': 'finance-invoices',
    'admin-refunds.html': 'finance-refunds',
    'admin-finance-refunds.html': 'finance-refunds',
    'admin-refund.html': 'finance-refunds',
    'refunds.html': 'finance-refunds',
    'admin-expenses.html': 'finance-expenses',
    'admin-finance-expenses.html': 'finance-expenses',
    'admin-expense.html': 'finance-expenses',
    'expenses.html': 'finance-expenses',
    'admin-financial-reports.html': 'finance-reports',
    'admin-finance-reports.html': 'finance-reports',
    'admin-finance-report.html': 'finance-reports',
    'financial-reports.html': 'finance-reports',
    'admin-payment-settings.html': 'finance-settings',
    'admin-finance-settings.html': 'finance-settings',
    'admin-finance-payment-settings.html': 'finance-settings',
    'payment-settings.html': 'finance-settings',
    'admin-communication-logs.html': 'comms-logs',
    'admin-logs-reports.html': 'comms-logs',
    'admin-communications-logs.html': 'comms-logs',
    'communication-logs.html': 'comms-logs',
    'admin-automations.html': 'comms-automations',
    'admin-communication-automations.html': 'comms-automations',
    'admin-communications-automations.html': 'comms-automations',
    'automations.html': 'comms-automations',
    'admin-communication-templates.html': 'comms-templates',
    'admin-comm-templates.html': 'comms-templates',
    'admin-communications-templates.html': 'comms-templates',
    'communication-templates.html': 'comms-templates',
    'admin-broadcast.html': 'comms-broadcast',
    'admin-communication-broadcast.html': 'comms-broadcast',
    'admin-communications-broadcast.html': 'comms-broadcast',
    'broadcast.html': 'comms-broadcast',
    'admin-campaigns.html': 'comms-campaigns',
    'admin-communication-campaigns.html': 'comms-campaigns',
    'admin-communications-campaigns.html': 'comms-campaigns',
    'campaigns.html': 'comms-campaigns',
    'admin-security.html': 'settings-security',
    'admin-settings-security.html': 'settings-security',
    'settings-security.html': 'settings-security',
    'security.html': 'settings-security',
    'admin-integrations.html': 'settings-integrations',
    'admin-settings-integrations.html': 'settings-integrations',
    'settings-integrations.html': 'settings-integrations',
    'integrations.html': 'settings-integrations',
    'admin-general-settings.html': 'settings-general',
    'admin-settings-general.html': 'settings-general',
    'settings-general.html': 'settings-general',
    'general-settings.html': 'settings-general',
    'admin-organization.html': 'settings-org',
    'admin-settings-organization.html': 'settings-org',
    'settings-organization.html': 'settings-org',
    'organization.html': 'settings-org',
    'admin-roles-permissions.html': 'settings-roles',
    'admin-settings-roles.html': 'settings-roles',
    'settings-roles.html': 'settings-roles',
    'roles-permissions.html': 'settings-roles',
    'admin-live-classes.html': 'learning-live',
    'admin-learning-live-classes.html': 'learning-live',
    'learning-live-classes.html': 'learning-live',
    'admin-internship-certificates.html': 'internships-certificates',
    'admin-internships-certificates.html': 'internships-certificates',
    'internship-certificates.html': 'internships-certificates',
    'admin-task-templates.html': 'tasks-templates',
    'admin-tasks-templates.html': 'tasks-templates',
    'task-templates.html': 'tasks-templates',
    'admin-partnerships.html': 'companies-partnerships',
    'admin-companies-partnerships.html': 'companies-partnerships',
    'partnerships.html': 'companies-partnerships',
    'admin-hiring-drives.html': 'companies-drives',
    'admin-companies-hiring-drives.html': 'companies-drives',
    'hiring-drives.html': 'companies-drives',
    'admin-attendance.html': 'attendance-all',
    'attendance.html': 'attendance-all',
    'admin-attendance-reports.html': 'attendance-reports',
    'admin-reports-attendance.html': 'attendance-reports',
    'admin-batch-reports.html': 'attendance-batch',
    'admin-attendance-batch-reports.html': 'attendance-batch',
    'batch-reports.html': 'attendance-batch',
    'admin-attendance-student-reports.html': 'attendance-student',
    'attendance-student-reports.html': 'attendance-student',
    'admin-attendance-course-reports.html': 'attendance-course-reports',
    'attendance-course-reports.html': 'attendance-course-reports',
    'admin-performance-analytics.html': 'reports-performance',
    'admin-reports-performance.html': 'reports-performance',
    'performance-analytics.html': 'reports-performance',
    'admin-communications.html': 'comms-overview',
    'admin-communications-overview.html': 'comms-overview',
    'communications-overview.html': 'comms-overview',
    'admin-companies-applications.html': 'companies-applications',
    'companies-applications.html': 'companies-applications',
    'admin-audit-logs.html': 'settings-audit',
    'admin-settings-audit-logs.html': 'settings-audit',
    'audit-logs.html': 'settings-audit',
    'admin-profit-loss.html': 'finance-pnl',
    'admin-finance-profit-loss.html': 'finance-pnl',
    'profit-loss.html': 'finance-pnl',
    'admin-users-access.html': 'settings-users',
    'admin-settings-users.html': 'settings-users',
    'users-access.html': 'settings-users',
}

SIDEBAR_CSS = """
    /* ---------------- UNIFIED ADMIN SIDEBAR ---------------- */
    aside.sidebar {
      width: 260px;
      background: #0B132B !important;
      color: #cbd5e1 !important;
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
      min-height: 100vh;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
      z-index: 100;
      transition: all 0.3s ease;
    }

    aside.sidebar::-webkit-scrollbar {
      width: 4px;
    }
    aside.sidebar::-webkit-scrollbar-thumb {
      background: rgba(255, 255, 255, 0.1);
      border-radius: 4px;
    }

    .sidebar-header {
      padding: 24px 20px 20px;
      display: flex;
      align-items: center;
      gap: 12px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }

    .brand-logo-badge {
      width: 40px;
      height: 40px;
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #ffffff;
      font-weight: 800;
      font-size: 20px;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
      flex-shrink: 0;
    }

    .brand-info h2 {
      font-size: 16px;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.2;
    }

    .brand-info span {
      font-size: 11px;
      color: #94a3b8;
      font-weight: 500;
    }

    .sidebar-nav {
      padding: 16px 12px 30px;
      display: flex;
      flex-direction: column;
      gap: 4px;
      flex: 1;
    }

    .nav-item-btn {
      display: flex;
      align-items: center;
      justify-content: space-between;
      width: 100%;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      color: #94a3b8;
      background: transparent;
      border: none;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.2s ease;
    }

    .nav-item-btn:hover {
      color: #ffffff;
      background: rgba(255, 255, 255, 0.05);
    }

    .nav-item-btn.active {
      background: #2563eb !important;
      color: #ffffff !important;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3) !important;
    }

    .nav-item-btn.active-category {
      color: #ffffff !important;
      background: rgba(37, 99, 235, 0.15) !important;
    }

    .nav-item-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .nav-item-left i {
      font-size: 14px;
      width: 18px;
      text-align: center;
    }

    .nav-chevron {
      font-size: 10px;
      transition: transform 0.2s ease;
      color: #64748b;
    }

    .nav-group.open .nav-chevron {
      transform: rotate(180deg);
    }

    .nav-sublist {
      display: none;
      flex-direction: column;
      gap: 2px;
      padding-left: 36px;
      padding-top: 4px;
      padding-bottom: 6px;
    }

    .nav-group.open .nav-sublist {
      display: flex;
    }

    .nav-subitem {
      padding: 7px 10px;
      font-size: 12.5px;
      color: #94a3b8;
      text-decoration: none;
      border-radius: 6px;
      transition: all 0.15s ease;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .nav-subitem:hover {
      color: #ffffff;
      background: rgba(255, 255, 255, 0.05);
    }

    .nav-subitem.active-subitem {
      color: #ffffff !important;
      font-weight: 700 !important;
      background: #2563eb !important;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.3) !important;
    }

    .nav-subitem::before {
      content: "•";
      font-size: 14px;
      color: #475569;
    }

    .nav-subitem.active-subitem::before {
      color: #ffffff !important;
    }
    .nav-subitem:hover::before {
      color: #60a5fa;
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
      font-size: 13px;
      font-weight: 600;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3);
      display: flex;
      align-items: center;
      gap: 10px;
      z-index: 9999;
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s ease;
      pointer-events: none;
    }

    .toast-msg.show {
      transform: translateY(0);
      opacity: 1;
      pointer-events: auto;
    }

    @media (max-width: 900px) {
      aside.sidebar {
        position: fixed;
        left: -260px;
      }
      aside.sidebar.mobile-open {
        left: 0;
      }
    }
"""

def build_sidebar_html(page_key):
    is_dashboard = (page_key == 'dashboard')
    is_students = page_key.startswith('students-')
    is_learning = page_key.startswith('learning-')
    is_internships = page_key.startswith('internships-')
    is_tasks = page_key.startswith('tasks-')

    # Dashboard active class
    dashboard_active = ' active' if is_dashboard else ''

    # Students Management classes
    students_open = ' open' if is_students else ''
    students_cat_active = ' active-category' if is_students else ''
    all_students_active = ' active-subitem' if page_key == 'students-all' else ''
    add_student_active = ' active-subitem' if page_key == 'students-add' else ''
    batches_active = ' active-subitem' if page_key == 'students-batches' else ''
    progress_active = ' active-subitem' if page_key == 'students-progress' else ''
    active_dropped_active = ' active-subitem' if page_key == 'students-active-dropped' else ''

    # Learning Management classes
    learning_open = ' open' if is_learning else ''
    learning_cat_active = ' active-category' if is_learning else ''
    courses_active = ' active-subitem' if page_key == 'learning-courses' else ''
    modules_active = ' active-subitem' if page_key == 'learning-modules' else ''
    recorded_active = ' active-subitem' if page_key == 'learning-recorded' else ''
    live_active = ' active-subitem' if page_key == 'learning-live' else ''
    quizzes_active = ' active-subitem' if page_key == 'learning-quizzes' else ''
    resources_active = ' active-subitem' if page_key == 'learning-resources' else ''

    # Internship Management classes
    internships_open = ' open' if is_internships else ''
    internships_cat_active = ' active-category' if is_internships else ''
    internships_sub_active = ' active-subitem' if page_key == 'internships-all' else ''
    projects_active = ' active-subitem' if page_key == 'internships-projects' else ''
    mentors_active = ' active-subitem' if page_key == 'internships-mentors' else ''
    applications_active = ' active-subitem' if page_key == 'internships-applications' else ''
    internships_certs_active = ' active-subitem' if page_key == 'internships-certificates' else ''

    # Tasks & Projects classes
    tasks_open = ' open' if is_tasks else ''
    tasks_cat_active = ' active-category' if is_tasks else ''
    tasks_all_active = ' active-subitem' if page_key == 'tasks-all' else ''
    tasks_projects_active = ' active-subitem' if page_key == 'tasks-projects' else ''
    tasks_submissions_active = ' active-subitem' if page_key == 'tasks-submissions' else ''
    tasks_proj_submissions_active = ' active-subitem' if page_key == 'tasks-project-submissions' else ''
    tasks_assign_active = ' active-subitem' if page_key == 'tasks-assign' else ''
    tasks_templates_active = ' active-subitem' if page_key == 'tasks-templates' else ''
    tasks_recurring_active = ' active-subitem' if page_key == 'tasks-recurring' else ''

    # Companies & Mentors classes
    is_companies = page_key.startswith('companies-')
    companies_open = ' open' if is_companies else ''
    companies_cat_active = ' active-category' if is_companies else ''
    companies_all_active = ' active-subitem' if page_key == 'companies-all' else ''
    companies_mentors_active = ' active-subitem' if page_key == 'companies-mentors' else ''
    companies_partnerships_active = ' active-subitem' if page_key == 'companies-partnerships' else ''
    companies_postings_active = ' active-subitem' if page_key == 'companies-internships' else ''
    companies_apps_active = ' active-subitem' if page_key == 'companies-applications' else ''
    companies_drives_active = ' active-subitem' if page_key == 'companies-drives' else ''
    companies_interactions_active = ' active-subitem' if page_key == 'companies-interactions' else ''
    companies_requests_active = ' active-subitem' if page_key == 'companies-requests' else ''

    # Certificates & LOR classes
    is_certificates = page_key.startswith('certificates-')
    certs_open = ' open' if is_certificates else ''
    certs_cat_active = ' active-category' if is_certificates else ''
    certs_overview_active = ' active-subitem' if page_key == 'certificates-overview' else ''
    certs_all_active = ' active-subitem' if page_key == 'certificates-all' else ''
    certs_lor_active = ' active-subitem' if page_key == 'certificates-lor' else ''
    certs_templates_active = ' active-subitem' if page_key == 'certificates-templates' else ''
    certs_requests_active = ' active-subitem' if page_key == 'certificates-requests' else ''
    certs_verification_active = ' active-subitem' if page_key == 'certificates-verification' else ''
    certs_settings_active = ' active-subitem' if page_key == 'certificates-settings' else ''

    # Attendance & Reports classes
    is_attendance = page_key.startswith('attendance-')
    attendance_open = ' open' if is_attendance else ''
    attendance_cat_active = ' active-category' if is_attendance else ''
    attendance_sub_active = ' active-subitem' if page_key == 'attendance-all' else ''
    attendance_reports_active = ' active-subitem' if page_key == 'attendance-reports' else ''
    attendance_batch_active = ' active-subitem' if page_key == 'attendance-batch' else ''
    attendance_trainer_active = ' active-subitem' if page_key == 'attendance-trainer' else ''
    attendance_student_active = ' active-subitem' if page_key == 'attendance-student' else ''
    attendance_course_active = ' active-subitem' if page_key == 'attendance-course-reports' else ''

    # Reports & Analytics classes
    is_reports = page_key.startswith('reports-')
    reports_open = ' open' if is_reports else ''
    reports_cat_active = ' active-category' if is_reports else ''
    reports_overview_active = ' active-subitem' if page_key == 'reports-overview' else ''
    reports_students_active = ' active-subitem' if page_key == 'reports-students' else ''
    reports_courses_active = ' active-subitem' if page_key == 'reports-courses' else ''
    reports_internships_active = ' active-subitem' if page_key == 'reports-internships' else ''
    reports_placements_active = ' active-subitem' if page_key == 'reports-placements' else ''
    reports_certificates_active = ' active-subitem' if page_key == 'reports-certificates' else ''
    reports_performance_active = ' active-subitem' if page_key == 'reports-performance' else ''
    reports_custom_active = ' active-subitem' if page_key == 'reports-custom' else ''

    # Finance classes
    is_finance = page_key.startswith('finance-')
    finance_open = ' open' if is_finance else ''
    finance_cat_active = ' active-category' if is_finance else ''
    finance_overview_active = ' active-subitem' if page_key == 'finance-overview' else ''
    finance_payments_active = ' active-subitem' if page_key == 'finance-payments' else ''
    finance_invoices_active = ' active-subitem' if page_key == 'finance-invoices' else ''
    finance_refunds_active = ' active-subitem' if page_key == 'finance-refunds' else ''
    finance_expenses_active = ' active-subitem' if page_key == 'finance-expenses' else ''
    finance_pnl_active = ' active-subitem' if page_key == 'finance-pnl' else ''
    finance_reports_active = ' active-subitem' if page_key == 'finance-reports' else ''
    finance_settings_active = ' active-subitem' if page_key == 'finance-settings' else ''

    # Communications classes
    is_comms = page_key.startswith('comms-')
    comms_open = ' open' if is_comms else ''
    comms_cat_active = ' active-category' if is_comms else ''
    comms_overview_active = ' active-subitem' if page_key == 'comms-overview' else ''
    comms_campaigns_active = ' active-subitem' if page_key == 'comms-campaigns' else ''
    comms_broadcast_active = ' active-subitem' if page_key == 'comms-broadcast' else ''
    comms_templates_active = ' active-subitem' if page_key == 'comms-templates' else ''
    comms_automations_active = ' active-subitem' if page_key == 'comms-automations' else ''
    comms_logs_active = ' active-subitem' if page_key == 'comms-logs' else ''

    # Settings & Access classes
    is_settings = page_key.startswith('settings-')
    settings_open = ' open' if is_settings else ''
    settings_cat_active = ' active-category' if is_settings else ''
    settings_users_active = ' active-subitem' if page_key == 'settings-users' else ''
    settings_roles_active = ' active-subitem' if page_key == 'settings-roles' else ''
    settings_org_active = ' active-subitem' if page_key == 'settings-org' else ''
    settings_general_active = ' active-subitem' if page_key == 'settings-general' else ''
    settings_integrations_active = ' active-subitem' if page_key == 'settings-integrations' else ''
    settings_security_active = ' active-subitem' if page_key == 'settings-security' else ''
    settings_audit_active = ' active-subitem' if page_key == 'settings-audit' else ''

    return f"""  <!-- ================= SIDEBAR ================= -->
  <aside class="sidebar" id="adminSidebar">
    <div class="sidebar-header">
      <div class="brand-logo-badge">E</div>
      <div class="brand-info">
        <h2>Edurup Learning</h2>
        <span>Admin Panel</span>
      </div>
    </div>

    <nav class="sidebar-nav">
      <!-- Dashboard -->
      <a href="admin-dashboard.html" class="nav-item-btn{dashboard_active}">
        <div class="nav-item-left">
          <i class="fa-solid fa-house"></i>
          <span>Dashboard</span>
        </div>
      </a>

      <!-- Students Management -->
      <div class="nav-group{students_open}" id="navGroupStudents">
        <button type="button" class="nav-item-btn{students_cat_active}" onclick="toggleNavGroup('navGroupStudents')">
          <div class="nav-item-left">
            <i class="fa-solid fa-users"></i>
            <span>Students Management</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-students.html" class="nav-subitem{all_students_active}">All Students</a>
          <a href="admin-add-student.html" class="nav-subitem{add_student_active}">Add Student</a>
          <a href="admin-batches.html" class="nav-subitem{batches_active}">Student Batches</a>
          <a href="admin-progress.html" class="nav-subitem{progress_active}">Student Progress</a>
          <a href="admin-active-dropped.html" class="nav-subitem{active_dropped_active}">Active / Dropped</a>
        </div>
      </div>

      <!-- Learning Management -->
      <div class="nav-group{learning_open}" id="navGroupLearning">
        <button type="button" class="nav-item-btn{learning_cat_active}" onclick="toggleNavGroup('navGroupLearning')">
          <div class="nav-item-left">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>Learning Management</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-courses.html" class="nav-subitem{courses_active}">Courses</a>
          <a href="admin-modules.html" class="nav-subitem{modules_active}">Modules & Content</a>
          <a href="admin-recorded-classes.html" class="nav-subitem{recorded_active}">Recorded Classes</a>
          <a href="admin-live-classes.html" class="nav-subitem{live_active}">Live Classes</a>
          <a href="admin-quizzes.html" class="nav-subitem{quizzes_active}">Quizzes & Assessments</a>
          <a href="admin-resources.html" class="nav-subitem{resources_active}">Learning Resources</a>
        </div>
      </div>

      <!-- Internship Management -->
      <div class="nav-group{internships_open}" id="navGroupInternships">
        <button type="button" class="nav-item-btn{internships_cat_active}" onclick="toggleNavGroup('navGroupInternships')">
          <div class="nav-item-left">
            <i class="fa-solid fa-briefcase"></i>
            <span>Internship Management</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-internships.html" class="nav-subitem{internships_sub_active}">Internships</a>
          <a href="admin-projects.html" class="nav-subitem{projects_active}">Projects</a>
          <a href="admin-mentors.html" class="nav-subitem{mentors_active}">Mentors</a>
          <a href="admin-applications.html" class="nav-subitem{applications_active}">Applications</a>
          <a href="admin-internship-certificates.html" class="nav-subitem{internships_certs_active}">Certificates</a>
        </div>
      </div>

      <!-- Tasks & Projects -->
      <div class="nav-group{tasks_open}" id="navGroupTasks">
        <button type="button" class="nav-item-btn{tasks_cat_active}" onclick="toggleNavGroup('navGroupTasks')">
          <div class="nav-item-left">
            <i class="fa-solid fa-list-check"></i>
            <span>Tasks & Projects</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-tasks.html" class="nav-subitem{tasks_all_active}">All Tasks</a>
          <a href="admin-all-projects.html" class="nav-subitem{tasks_projects_active}">All Projects</a>
          <a href="admin-task-submissions.html" class="nav-subitem{tasks_submissions_active}">Task Submissions</a>
          <a href="admin-project-submissions.html" class="nav-subitem{tasks_proj_submissions_active}">Project Submissions</a>
          <a href="admin-assign-tasks.html" class="nav-subitem{tasks_assign_active}">Assign Tasks</a>
          <a href="admin-task-templates.html" class="nav-subitem{tasks_templates_active}">Task Templates</a>
          <a href="admin-recurring-tasks.html" class="nav-subitem{tasks_recurring_active}">Recurring Tasks</a>
        </div>
      </div>

      <!-- Companies & Mentors -->
      <div class="nav-group{companies_open}" id="navGroupCompanies">
        <button type="button" class="nav-item-btn{companies_cat_active}" onclick="toggleNavGroup('navGroupCompanies')">
          <div class="nav-item-left">
            <i class="fa-solid fa-building"></i>
            <span>Companies & Mentors</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-companies.html" class="nav-subitem{companies_all_active}">All Companies</a>
          <a href="admin-all-mentors.html" class="nav-subitem{companies_mentors_active}">All Mentors</a>
          <a href="admin-partnerships.html" class="nav-subitem{companies_partnerships_active}">Partnerships</a>
          <a href="admin-internship-postings.html" class="nav-subitem{companies_postings_active}">Internship Postings</a>
          <a href="admin-companies-applications.html" class="nav-subitem{companies_apps_active}">Applications</a>
          <a href="admin-hiring-drives.html" class="nav-subitem{companies_drives_active}">Hiring Drives</a>
          <a href="javascript:void(0)" onclick="showToast('Corporate Interactions')" class="nav-subitem{companies_interactions_active}">Interactions</a>
          <a href="admin-partner-requests.html" class="nav-subitem{companies_requests_active}">Partner Requests</a>
        </div>
      </div>

      <!-- Attendance & Reports -->
      <div class="nav-group{attendance_open}" id="navGroupAttendance">
        <button type="button" class="nav-item-btn{attendance_cat_active}" onclick="toggleNavGroup('navGroupAttendance')">
          <div class="nav-item-left">
            <i class="fa-solid fa-calendar-check"></i>
            <span>Attendance & Reports</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-attendance.html" class="nav-subitem{attendance_sub_active}">Attendance</a>
          <a href="admin-attendance-reports.html" class="nav-subitem{attendance_reports_active}">Reports</a>
          <a href="admin-batch-reports.html" class="nav-subitem{attendance_batch_active}">Batch Reports</a>
          <a href="admin-trainer-reports.html" class="nav-subitem{attendance_trainer_active}">Trainer Reports</a>
          <a href="admin-attendance-student-reports.html" class="nav-subitem{attendance_student_active}">Student Reports</a>
          <a href="admin-attendance-course-reports.html" class="nav-subitem{attendance_course_active}">Course Reports</a>
        </div>
      </div>

      <!-- Certificates & LOR -->
      <div class="nav-group{certs_open}" id="navGroupCertificates">
        <button type="button" class="nav-item-btn{certs_cat_active}" onclick="toggleNavGroup('navGroupCertificates')">
          <div class="nav-item-left">
            <i class="fa-solid fa-award"></i>
            <span>Certificates & LOR</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-certificates-overview.html" class="nav-subitem{certs_overview_active}">Overview</a>
          <a href="admin-certificates.html" class="nav-subitem{certs_all_active}">Certificates</a>
          <a href="admin-lor.html" class="nav-subitem{certs_lor_active}">LOR</a>
          <a href="admin-templates.html" class="nav-subitem{certs_templates_active}">Templates</a>
          <a href="admin-certificate-requests.html" class="nav-subitem{certs_requests_active}">Requests</a>
          <a href="admin-verification.html" class="nav-subitem{certs_verification_active}">Verification</a>
          <a href="admin-certificates-settings.html" class="nav-subitem{certs_settings_active}">Settings</a>
        </div>
      </div>

      <!-- Reports & Analytics -->
      <div class="nav-group{reports_open}" id="navGroupReports">
        <button type="button" class="nav-item-btn{reports_cat_active}" onclick="toggleNavGroup('navGroupReports')">
          <div class="nav-item-left">
            <i class="fa-solid fa-chart-line"></i>
            <span>Reports & Analytics</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-reports.html" class="nav-subitem{reports_overview_active}"><i class="fa-solid fa-chart-pie" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Overview</a>
          <a href="admin-student-reports.html" class="nav-subitem{reports_students_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Student Reports</a>
          <a href="admin-course-reports.html" class="nav-subitem{reports_courses_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Course Reports</a>
          <a href="admin-internship-reports.html" class="nav-subitem{reports_internships_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Internship Reports</a>
          <a href="admin-placement-reports.html" class="nav-subitem{reports_placements_active}"><i class="fa-solid fa-graduation-cap" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Placement Reports</a>
          <a href="admin-certificate-reports.html" class="nav-subitem{reports_certificates_active}"><i class="fa-solid fa-award" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Certificate & LOR Reports</a>
          <a href="admin-performance-analytics.html" class="nav-subitem{reports_performance_active}"><i class="fa-solid fa-arrow-trend-up" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Performance Analytics</a>
          <a href="admin-custom-reports.html" class="nav-subitem{reports_custom_active}"><i class="fa-solid fa-sliders" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Custom Reports</a>
        </div>
      </div>

      <!-- Finance -->
      <div class="nav-group{finance_open}" id="navGroupFinance">
        <button type="button" class="nav-item-btn{finance_cat_active}" onclick="toggleNavGroup('navGroupFinance')">
          <div class="nav-item-left">
            <i class="fa-solid fa-wallet"></i>
            <span>Finance</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-finance.html" class="nav-subitem{finance_overview_active}"><i class="fa-regular fa-credit-card" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Overview</a>
          <a href="admin-fees-payments.html" class="nav-subitem{finance_payments_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Fees & Payments</a>
          <a href="admin-invoices.html" class="nav-subitem{finance_invoices_active}"><i class="fa-solid fa-file-invoice" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Invoices</a>
          <a href="admin-refunds.html" class="nav-subitem{finance_refunds_active}"><i class="fa-solid fa-circle-half-stroke" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Refunds</a>
          <a href="admin-expenses.html" class="nav-subitem{finance_expenses_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Expenses</a>
          <a href="admin-profit-loss.html" class="nav-subitem{finance_pnl_active}"><i class="fa-solid fa-chart-line" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Profit & Loss</a>
          <a href="admin-financial-reports.html" class="nav-subitem{finance_reports_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Financial Reports</a>
          <a href="admin-payment-settings.html" class="nav-subitem{finance_settings_active}"><i class="fa-regular fa-credit-card" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Payment Settings</a>
        </div>
      </div>

      <!-- Communications -->
      <div class="nav-group{comms_open}" id="navGroupComms">
        <button type="button" class="nav-item-btn{comms_cat_active}" onclick="toggleNavGroup('navGroupComms')">
          <div class="nav-item-left">
            <i class="fa-solid fa-comments"></i>
            <span>Communications</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-communications.html" class="nav-subitem{comms_overview_active}"><i class="fa-regular fa-clipboard" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Overview</a>
          <a href="admin-campaigns.html" class="nav-subitem{comms_campaigns_active}"><i class="fa-regular fa-envelope" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Campaigns</a>
          <a href="admin-broadcast.html" class="nav-subitem{comms_broadcast_active}"><i class="fa-solid fa-paper-plane" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Broadcast</a>
          <a href="admin-communication-templates.html" class="nav-subitem{comms_templates_active}"><i class="fa-regular fa-file-lines" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Templates</a>
          <a href="admin-automations.html" class="nav-subitem{comms_automations_active}"><i class="fa-solid fa-gear" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Automations</a>
          <a href="admin-communication-logs.html" class="nav-subitem{comms_logs_active}"><i class="fa-solid fa-chart-line" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Logs & Reports</a>
        </div>
      </div>

      <!-- Settings & Access -->
      <div class="nav-group{settings_open}" id="navGroupSettings">
        <button type="button" class="nav-item-btn{settings_cat_active}" onclick="toggleNavGroup('navGroupSettings')">
          <div class="nav-item-left">
            <i class="fa-solid fa-gear"></i>
            <span>Settings & Access</span>
          </div>
          <i class="fa-solid fa-chevron-down nav-chevron"></i>
        </button>
        <div class="nav-sublist">
          <a href="admin-users-access.html" class="nav-subitem{settings_users_active}"><i class="fa-solid fa-users" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Users & Access</a>
          <a href="admin-roles-permissions.html" class="nav-subitem{settings_roles_active}"><i class="fa-solid fa-user-shield" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Roles & Permissions</a>
          <a href="admin-organization.html" class="nav-subitem{settings_org_active}"><i class="fa-solid fa-building" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Organization</a>
          <a href="admin-general-settings.html" class="nav-subitem{settings_general_active}"><i class="fa-solid fa-sliders" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>General</a>
          <a href="admin-integrations.html" class="nav-subitem{settings_integrations_active}"><i class="fa-solid fa-plug" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Integrations</a>
          <a href="admin-security.html" class="nav-subitem{settings_security_active}"><i class="fa-solid fa-shield-halved" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Security</a>
          <a href="admin-audit-logs.html" class="nav-subitem{settings_audit_active}"><i class="fa-regular fa-clipboard" style="font-size:11px; margin-right:6px; opacity:0.85;"></i>Audit Logs</a>
        </div>
      </div>
    </nav>
  </aside>"""

HELPER_JS = """
  <!-- Standard Sidebar and Toast Helper Scripts -->
  <script>
    if (typeof toggleNavGroup !== 'function') {
      window.toggleNavGroup = function(id) {
        const group = document.getElementById(id);
        if (group) group.classList.toggle('open');
      };
    }
    if (typeof showToast !== 'function') {
      window.showToast = function(text) {
        let toast = document.getElementById('toastMsg');
        if (!toast) {
          toast = document.createElement('div');
          toast.id = 'toastMsg';
          toast.className = 'toast-msg';
          toast.innerHTML = '<i class="fa-solid fa-circle-check" style="color: #22c55e;"></i><span id="toastText"></span>';
          document.body.appendChild(toast);
        }
        const textElem = toast.querySelector('#toastText') || toast;
        textElem.textContent = text;
        toast.classList.add('show');
        clearTimeout(window.__toastTimer);
        window.__toastTimer = setTimeout(() => {
          toast.classList.remove('show');
        }, 3200);
      };
    }
    if (typeof toggleSidebarMobile !== 'function') {
      window.toggleSidebarMobile = function() {
        const sb = document.getElementById('adminSidebar');
        if (sb) sb.classList.toggle('mobile-open');
      };
    }
  </script>
"""

def update_file(filename, page_key):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace the entire <aside class="sidebar"> ... </aside>
    new_sidebar = build_sidebar_html(page_key)
    sidebar_pattern = r'<aside[^>]*class=[\'"][^\'"]*sidebar[^\'"]*[\'"][^>]*>[\s\S]*?</aside>'
    
    if not re.search(sidebar_pattern, content):
        print(f"ERROR: Could not find <aside class='sidebar'> in {filename}")
        return False
        
    content = re.sub(sidebar_pattern, new_sidebar, content, count=1)

    # 2. Ensure unified sidebar CSS is present before </style>
    if '/* ---------------- UNIFIED ADMIN SIDEBAR ---------------- */' not in content:
        content = content.replace('</style>', f"{SIDEBAR_CSS}\n  </style>", 1)

    # 3. Ensure helper script is present before </body>
    if 'window.toggleNavGroup' not in content:
        content = content.replace('</body>', f"{HELPER_JS}\n</body>", 1)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Updated {filename} successfully for {page_key}!")
    return True

if __name__ == '__main__':
    for fname, pkey in PAGES_CONFIG.items():
        if os.path.exists(fname):
            update_file(fname, pkey)
        else:
            print(f"File {fname} not found!")
