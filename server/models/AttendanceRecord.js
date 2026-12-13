const mongoose = require('mongoose');

const AttendanceRecordSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  studentName: { type: String, required: true },
  email: { type: String, required: true },
  avatarCode: { type: String, default: 'ST' },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#1D4ED8' },
  course: { type: String, default: 'Data Analytics' },
  batch: { type: String, default: 'DA-2026-01' },
  sessionTitle: { type: String, default: 'Power BI – Data Visualization' },
  faculty: { type: String, default: 'Rajesh Verma' },
  sessionTime: { type: String, default: '10:00 AM – 11:30 AM' },
  dateStr: { type: String, default: 'Dec 07, 2026' },
  status: { type: String, enum: ['Present', 'Absent', 'Not Marked'], default: 'Present' },
  joinTime: { type: String, default: '10:00 AM' },
  leaveTime: { type: String, default: '11:30 AM' },
  duration: { type: String, default: '1h 30m' }
}, { timestamps: true });

module.exports = mongoose.model('AttendanceRecord', AttendanceRecordSchema);
