const mongoose = require('mongoose');

const certificateReportSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  studentName: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  initials: {
    type: String,
    trim: true,
    default: 'ST'
  },
  avatarBg: {
    type: String,
    default: '#EFF6FF'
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
  courseBadgeClass: {
    type: String,
    default: 'badge-blue'
  },
  documentType: {
    type: String,
    enum: ['Course Certificate', 'Internship Certificate', 'Experience Letter', 'LOR'],
    default: 'Course Certificate',
    index: true
  },
  issuedOn: {
    type: String,
    default: 'Nov 22, 2026'
  },
  verificationId: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  status: {
    type: String,
    enum: ['Issued', 'Pending', 'Revoked'],
    default: 'Issued',
    index: true
  },
  period: {
    type: String,
    default: 'Last 6 Months',
    index: true
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('CertificateReport', certificateReportSchema);
