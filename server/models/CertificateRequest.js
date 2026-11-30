const mongoose = require('mongoose');

const certificateRequestSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  requestId: {
    type: String,
    required: true,
    unique: true,
    trim: true,
    index: true
  },
  studentName: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  studentId: {
    type: String,
    default: 'EDU-ST-1024',
    trim: true
  },
  studentEmail: {
    type: String,
    trim: true
  },
  avatarInitials: {
    type: String,
    default: 'AK'
  },
  avatarColor: {
    type: String,
    default: '#2563EB'
  },
  course: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  requestType: {
    type: String,
    enum: ['Course Certificate', 'Internship Certificate', 'LOR', 'Experience Letter'],
    default: 'Course Certificate',
    index: true
  },
  typeIcon: {
    type: String,
    default: 'fa-graduation-cap'
  },
  typeColor: {
    type: String,
    default: '#2563EB'
  },
  requestedOn: {
    type: String,
    default: 'Nov 14, 2026'
  },
  requestedOnFull: {
    type: String,
    default: 'Nov 14, 2026, 10:24 AM'
  },
  requestedOnDateTime: {
    type: Date,
    default: Date.now,
    index: true
  },
  status: {
    type: String,
    enum: ['Pending', 'Approved', 'Rejected', 'Draft'],
    default: 'Pending',
    index: true
  },
  reason: {
    type: String,
    default: 'Completed all course requirements and final project.'
  },
  attachmentName: {
    type: String,
    default: 'Project_Report.pdf'
  },
  attachmentSize: {
    type: String,
    default: '2.4 MB'
  },
  eligibility: {
    courseCompleted: { type: Boolean, default: true },
    courseCompletedPercent: { type: String, default: '100%' },
    projectSubmitted: { type: Boolean, default: true },
    assessmentsPassed: { type: Boolean, default: true },
    eligible: { type: Boolean, default: true }
  },
  certificateDetails: {
    title: { type: String, default: 'Certificate of Completion' },
    duration: { type: String, default: '4 Months' },
    completedOn: { type: String, default: 'Nov 14, 2026' },
    directorName: { type: String, default: 'Rupesh Kumar' },
    signatoryName: { type: String, default: 'Sirija Devi' }
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('CertificateRequest', certificateRequestSchema);
