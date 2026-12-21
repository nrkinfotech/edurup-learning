const mongoose = require('mongoose');

const AttendanceReportItemSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  studentName: { type: String, required: true },
  email: { type: String, required: true },
  avatarCode: { type: String, default: 'ST' },
  avatarBg: { type: String, default: '#DCFCE7' },
  avatarColor: { type: String, default: '#15803D' },
  batch: { type: String, default: 'DA-06' },
  course: { type: String, default: 'Data Analytics' },
  classesCount: { type: Number, default: 16 },
  presentCount: { type: Number, default: 15 },
  absentCount: { type: Number, default: 1 },
  attendancePct: { type: Number, default: 94 },
  assessmentScore: { type: String, default: '91%' },
  assignmentsDone: { type: String, default: '8 / 8' },
  projectsDone: { type: String, default: '3 / 3' },
  progressPct: { type: String, default: '92%' }
}, { timestamps: true });

module.exports = mongoose.model('AttendanceReportItem', AttendanceReportItemSchema);
