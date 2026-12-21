const mongoose = require('mongoose');

const BatchPerfSchema = new mongoose.Schema({
  batchCode: String,
  studentsCount: Number,
  progressPct: Number
}, { _id: false });

const CourseModuleProgressSchema = new mongoose.Schema({
  num: Number,
  moduleTitle: String,
  completedLabel: String,
  completionPct: Number
}, { _id: false });

const CourseAttendanceReportSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  courseName: { type: String, required: true, unique: true },
  studentsCount: { type: Number, default: 48 },
  progressPct: { type: Number, default: 68 },
  completionPct: { type: Number, default: 64 },
  totalBatches: { type: Number, default: 2 },
  durationLabel: { type: String, default: '4 Months' },
  activeBatchesLabel: { type: String, default: 'DA-06, DA-07' },
  attendancePct: { type: Number, default: 92 },
  assessmentScore: { type: Number, default: 78 },
  completedCount: { type: Number, default: 31 },
  inProgressCount: { type: Number, default: 12 },
  notStartedCount: { type: Number, default: 5 },
  atRiskCount: { type: Number, default: 12 },
  iconClass: { type: String, default: 'fa-chart-column' },
  iconBg: { type: String, default: '#EFF6FF' },
  iconColor: { type: String, default: '#2563EB' },
  trendLabels: [String],
  trendValues: [Number],
  batches: [BatchPerfSchema],
  modules: [CourseModuleProgressSchema],
  insights: [String]
}, { timestamps: true });

module.exports = mongoose.model('CourseAttendanceReport', CourseAttendanceReportSchema);
