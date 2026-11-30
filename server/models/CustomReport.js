const mongoose = require('mongoose');

const customReportSchema = new mongoose.Schema({
  reportName: {
    type: String,
    required: true,
    trim: true,
    default: 'Data Analytics - Oct 2026 Performance Report'
  },
  reportType: {
    type: String,
    default: 'Student Report'
  },
  filters: {
    course: { type: String, default: 'All Courses' },
    subscriptionMonth: { type: String, default: 'All Months' },
    enrollmentDateRange: { type: String, default: '01 Jun 2026 - 30 Nov 2026' },
    studentStatus: { type: String, default: 'All Status' },
    internshipStatus: { type: String, default: 'All Status' },
    placementStatus: { type: String, default: 'All Status' }
  },
  selectedFields: {
    type: [String],
    default: [
      'Student ID',
      'Student Name',
      'Course',
      'Enrollment Date',
      'Progress (%)',
      'Attendance (%)',
      'Assessment Score',
      'Project Status',
      'Internship Status',
      'Placement Status'
    ]
  },
  dateRange: {
    type: String,
    default: 'Last 6 Months'
  },
  saveForFuture: {
    type: Boolean,
    default: true
  },
  scheduleReport: {
    type: Boolean,
    default: true
  },
  shareWithTeam: {
    type: Boolean,
    default: false
  },
  status: {
    type: String,
    enum: ['Generated', 'Scheduled', 'Draft', 'Archived'],
    default: 'Generated'
  },
  previewMetrics: {
    students: { type: Number, default: 780 },
    completion: { type: Number, default: 83 },
    avgScore: { type: Number, default: 84 },
    placement: { type: Number, default: 72 }
  },
  previewData: [
    {
      order: Number,
      studentName: String,
      progress: String,
      attendance: String,
      assessment: String,
      placement: String
    }
  ]
}, {
  timestamps: true
});

module.exports = mongoose.model('CustomReport', customReportSchema);
