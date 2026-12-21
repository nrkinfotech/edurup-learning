const mongoose = require('mongoose');

const BatchReportSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  batchCode: { type: String, required: true, unique: true },
  courseName: { type: String, required: true },
  durationLabel: { type: String, default: 'Oct 1, 2026 – Jan 31, 2027' },
  totalStudents: { type: Number, default: 48 },
  avgAttendancePct: { type: Number, default: 94 },
  attendanceDelta: { type: String, default: '+4%' },
  avgAssessmentPct: { type: Number, default: 78 },
  courseProgressPct: { type: Number, default: 68 },
  activeStudents: { type: Number, default: 46 },
  inactiveStudents: { type: Number, default: 2 },
  modulesCompleted: { type: Number, default: 5 },
  modulesInProgress: { type: Number, default: 2 },
  modulesNotStarted: { type: Number, default: 1 },
  totalModules: { type: Number, default: 8 },
  assignmentsDoneLabel: { type: String, default: '46 / 48' },
  assignmentsPct: { type: Number, default: 96 },
  projectsDoneLabel: { type: String, default: '32 / 48' },
  projectsPct: { type: Number, default: 67 },
  badgeBg: { type: String, default: '#DBEAFE' },
  badgeColor: { type: String, default: '#1D4ED8' },
  trendLabels: [String],
  trendValues: [Number],
  insights: [String]
}, { timestamps: true });

module.exports = mongoose.model('BatchReport', BatchReportSchema);
