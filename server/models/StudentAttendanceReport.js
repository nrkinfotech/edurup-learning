const mongoose = require('mongoose');

const ModuleItemSchema = new mongoose.Schema({
  title: String,
  pct: Number,
  done: Boolean
}, { _id: false });

const ActivityItemSchema = new mongoose.Schema({
  type: String,
  text: String,
  time: String
}, { _id: false });

const StudentAttendanceReportSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  email: { type: String, required: true },
  avatarCode: { type: String, default: 'ST' },
  avatarBg: { type: String, default: '#DCFCE7' },
  avatarColor: { type: String, default: '#15803D' },
  course: { type: String, default: 'Data Analytics' },
  batch: { type: String, default: 'DA-06' },
  joinedDate: { type: String, default: 'Oct 1, 2026' },
  status: { type: String, enum: ['Active', 'Inactive'], default: 'Active' },
  attendancePct: { type: Number, default: 94 },
  classesAttended: { type: String, default: '15 / 16 Classes' },
  assessmentScore: { type: Number, default: 78 },
  assignmentsPct: { type: Number, default: 96 },
  assignmentsSubmitted: { type: String, default: '22 / 23 Submitted' },
  projectsPct: { type: Number, default: 100 },
  projectsCompleted: { type: String, default: '4 / 4 Completed' },
  courseProgressPct: { type: Number, default: 68 },
  modulesSummary: { type: String, default: '5 / 8 Modules' },
  overallScore: { type: Number, default: 84 },
  progressTrendLabels: [String],
  progressTrendValues: [Number],
  modules: [ModuleItemSchema],
  recentActivity: [ActivityItemSchema],
  highlights: [String]
}, { timestamps: true });

module.exports = mongoose.model('StudentAttendanceReport', StudentAttendanceReportSchema);
