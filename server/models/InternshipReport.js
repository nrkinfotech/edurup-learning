const mongoose = require('mongoose');

const internshipReportSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  trackName: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  code: {
    type: String,
    trim: true,
    default: 'DA'
  },
  badgeBg: {
    type: String,
    default: '#EFF6FF'
  },
  badgeColor: {
    type: String,
    default: '#2563EB'
  },
  enrolled: {
    type: Number,
    required: true,
    default: 0
  },
  ongoing: {
    type: Number,
    required: true,
    default: 0
  },
  completed: {
    type: Number,
    required: true,
    default: 0
  },
  completionRate: {
    type: Number,
    required: true,
    default: 0 // percentage e.g. 73
  },
  placementRate: {
    type: Number,
    required: true,
    default: 0 // percentage e.g. 72
  },
  placedCount: {
    type: Number,
    default: 0
  },
  status: {
    type: String,
    enum: ['Active', 'Completed', 'Upcoming'],
    default: 'Active',
    index: true
  },
  batch: {
    type: String,
    default: 'All Batches',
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

module.exports = mongoose.model('InternshipReport', internshipReportSchema);
