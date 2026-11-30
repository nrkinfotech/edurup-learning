const mongoose = require('mongoose');

const templateSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  templateName: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  templateType: {
    type: String,
    enum: ['Certificate', 'Internship', 'Experience', 'LOR'],
    required: true,
    index: true
  },
  lastUpdated: {
    type: String,
    default: 'Nov 14, 2026'
  },
  lastUpdatedDate: {
    type: Date,
    default: Date.now
  },
  status: {
    type: String,
    enum: ['Active', 'Draft', 'Archived'],
    default: 'Active',
    index: true
  },
  icon: {
    type: String,
    default: 'fa-graduation-cap'
  },
  iconColor: {
    type: String,
    default: '#2563EB'
  },
  theme: {
    type: String,
    default: 'Classic Gold'
  },
  title: {
    type: String,
    default: 'Certificate of Completion'
  },
  sampleStudent: {
    type: String,
    default: 'Ananya Kumar'
  },
  sampleCourse: {
    type: String,
    default: 'Data Analytics Course'
  },
  sampleText: {
    type: String,
    default: 'has successfully completed the'
  },
  sampleSubtext: {
    type: String,
    default: 'with distinction.'
  },
  sampleDuration: {
    type: String,
    default: 'Duration: 4 Months | Completed on: Nov 14, 2026'
  },
  directorName: {
    type: String,
    default: 'Rupesh Kumar'
  },
  directorTitle: {
    type: String,
    default: 'Director'
  },
  signatoryName: {
    type: String,
    default: 'Sirija Devi'
  },
  signatoryTitle: {
    type: String,
    default: 'Authorized Signatory'
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('Template', templateSchema);
