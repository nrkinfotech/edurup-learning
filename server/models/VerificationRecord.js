const mongoose = require('mongoose');

const verificationRecordSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  verificationId: {
    type: String,
    required: true,
    unique: true,
    trim: true,
    index: true
  },
  documentType: {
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
  course: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  duration: {
    type: String,
    default: '4 Months'
  },
  completionDate: {
    type: String,
    default: 'Nov 14, 2026'
  },
  issueDate: {
    type: String,
    default: 'Nov 14, 2026'
  },
  status: {
    type: String,
    enum: ['Valid', 'Invalid', 'Revoked'],
    default: 'Valid',
    index: true
  },
  verifiedOn: {
    type: String,
    default: 'Nov 23, 2026'
  },
  verifiedOnDateTime: {
    type: Date,
    default: Date.now,
    index: true
  },
  directorName: {
    type: String,
    default: 'Rupesh Kumar'
  },
  signatoryName: {
    type: String,
    default: 'Sirija Devi'
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('VerificationRecord', verificationRecordSchema);
