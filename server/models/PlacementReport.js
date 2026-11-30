const mongoose = require('mongoose');

const placementReportSchema = new mongoose.Schema({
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
  company: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  companyLogoType: {
    type: String,
    default: 'accenture'
  },
  package: {
    type: String,
    required: true,
    default: '₹7.5 LPA'
  },
  packageNum: {
    type: Number,
    default: 7.5
  },
  offerDate: {
    type: String,
    default: 'Nov 20, 2026'
  },
  status: {
    type: String,
    enum: ['Placed', 'Offered', 'Pending', 'In Interview'],
    default: 'Placed',
    index: true
  },
  batch: {
    type: String,
    default: 'Batch 2026-A',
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

module.exports = mongoose.model('PlacementReport', placementReportSchema);
