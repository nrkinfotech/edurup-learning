const mongoose = require('mongoose');

const LiveClassSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  dayLabel: { type: String, default: 'Mon' },
  dateLabel: { type: String, default: 'Dec 01' },
  timeRange: { type: String, default: '07:00 PM - 08:00 PM' },
  durationLabel: { type: String, default: '(1 hr)' },
  course: { type: String, required: true },
  topic: { type: String, default: '' },
  courseIcon: { type: String, default: 'fa-chart-simple' },
  courseColor: { type: String, default: '#2563EB' },
  batch: { type: String, default: 'DA-2026-01' },
  faculty: { type: String, default: 'Priya Sharma' },
  mode: { type: String, enum: ['Google Meet', 'Zoom'], default: 'Google Meet' },
  tabStatus: { type: String, enum: ['Upcoming', 'Ongoing', 'Past', 'Recording'], default: 'Upcoming' },
  trackStatus: { type: String, enum: ['On Time', 'Delayed', 'Missed'], default: 'On Time' },
  meetingLink: { type: String, default: 'https://meet.google.com/edu-live-cls' },
  recordingUrl: { type: String, default: '' },
  attendancePct: { type: Number, default: 98 }
}, { timestamps: true });

module.exports = mongoose.model('LiveClass', LiveClassSchema);
