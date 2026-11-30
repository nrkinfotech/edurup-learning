const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const ReportOverview = require('../models/ReportOverview');

const overviewData = {
  kpis: {
    totalStudents: { value: 3248, growth: '+18%' },
    totalCourses: { value: 12 },
    activeLearners: { value: 1286, growth: '+22%' },
    totalInterns: { value: 842, growth: '+26%' },
    placedStudents: { value: 589, growth: '+19%' },
    certificatesIssued: { value: 4721 },
    lorsIssued: { value: 228 }
  },
  enrollmentsTrend: {
    growth: '+22%',
    period: 'vs. previous period',
    peakValue: 520,
    peakMonth: 'Nov',
    labels: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
    values: [220, 260, 240, 320, 380, 520]
  },
  courseEnrollments: {
    total: 3248,
    items: [
      { name: 'Data Analytics', percentage: 24, count: 780, color: '#2563EB' },
      { name: 'Data Science', percentage: 18, count: 584, color: '#06B6D4' },
      { name: 'Full Stack Developer', percentage: 20, count: 650, color: '#10B981' },
      { name: 'Digital Marketing', percentage: 17, count: 552, color: '#EC4899' },
      { name: 'Python Full Stack', percentage: 11, count: 357, color: '#8B5CF6' },
      { name: 'Others', percentage: 10, count: 325, color: '#94A3B8' }
    ]
  },
  overallPerformance: [
    { metric: 'Course Completion', percentage: 76, color: '#10B981' },
    { metric: 'Assessment Average', percentage: 82, color: '#2563EB' },
    { metric: 'Project Completion', percentage: 71, color: '#8B5CF6' },
    { metric: 'Internship Conversion', percentage: 68, color: '#F97316' },
    { metric: 'Placement Rate', percentage: 70, color: '#06B6D4' }
  ],
  placementAnalytics: {
    placementRate: 70,
    placedStudents: 589,
    hiringPartners: '250+',
    growth: '+19%',
    growthPeriod: 'vs. last period'
  },
  internshipAnalytics: {
    totalInterns: 842,
    ongoing: 618,
    completed: 224,
    conversionToPlacement: 82
  },
  certificatesLorAnalytics: {
    certificatesIssued: 4721,
    certificatesGrowth: '+21%',
    lorsIssued: 228,
    lorsGrowth: '+15%'
  },
  topPerformingCourses: [
    { rank: 1, course: 'Data Analytics', enrollments: 780, completion: 79, placement: 72, badgeBg: '#EFF6FF', badgeColor: '#2563EB' },
    { rank: 2, course: 'Full Stack Developer', enrollments: 650, completion: 76, placement: 70, badgeBg: '#F5F3FF', badgeColor: '#7C3AED' },
    { rank: 3, course: 'Data Science', enrollments: 584, completion: 75, placement: 69, badgeBg: '#ECFDF5', badgeColor: '#059669' },
    { rank: 4, course: 'Digital Marketing', enrollments: 552, completion: 77, placement: 71, badgeBg: '#FEF9C3', badgeColor: '#D97706' },
    { rank: 5, course: 'Python Full Stack', enrollments: 357, completion: 73, placement: 66, badgeBg: '#FEE2E2', badgeColor: '#DC2626' }
  ],
  keyInsights: [
    {
      text: 'Enrollments increased by 22% in the last 6 months.',
      type: 'positive',
      icon: 'fa-arrow-trend-up',
      bg: '#ECFDF5',
      color: '#10B981'
    },
    {
      text: 'Placement rate is 70%, up by 19%.',
      type: 'target',
      icon: 'fa-bullseye',
      bg: '#ECFDF5',
      color: '#10B981'
    },
    {
      text: '842 students are currently in internship.',
      type: 'info',
      icon: 'fa-graduation-cap',
      bg: '#EFF6FF',
      color: '#2563EB'
    },
    {
      text: '4,721 certificates and 228 LORs issued.',
      type: 'document',
      icon: 'fa-file-lines',
      bg: '#EFF6FF',
      color: '#2563EB'
    },
    {
      text: 'Course completion can be improved for Python Full Stack (73%).',
      type: 'warning',
      icon: 'fa-triangle-exclamation',
      bg: '#FFFBEB',
      color: '#D97706'
    }
  ]
};

async function seedReportOverview() {
  try {
    await connectDB();
    console.log('Seeding Report Overview Data...');
    await ReportOverview.deleteMany({});
    const record = await ReportOverview.create(overviewData);
    console.log('✅ Successfully seeded Report Overview record:', record._id);
    process.exit(0);
  } catch (err) {
    console.error('❌ Error seeding Report Overview:', err);
    process.exit(1);
  }
}

seedReportOverview();
