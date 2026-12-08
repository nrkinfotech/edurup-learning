const mongoose = require('mongoose');

const InternshipCertificateSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  studentName: { type: String, required: true },
  studentEmail: { type: String, required: true },
  initials: { type: String, default: 'RS' },
  avatarColor: { type: String, default: '#2563EB' },
  program: { type: String, required: true },
  trackLabel: { type: String, default: 'Data Analytics' },
  duration: { type: String, default: '6 Months' },
  completionDate: { type: String, default: '30 Apr 2026' },
  certificateNo: { type: String, required: true },
  status: { type: String, enum: ['Issued', 'Pending', 'Not Eligible'], default: 'Issued' },
  remarks: { type: String, default: '' }
}, { timestamps: true });

module.exports = mongoose.model('InternshipCertificate', InternshipCertificateSchema);
