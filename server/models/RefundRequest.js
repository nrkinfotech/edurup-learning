const mongoose = require('mongoose');

const refundTimelineSchema = new mongoose.Schema({
  step: { type: String, required: true },
  note: { type: String, default: '' },
  timestamp: { type: String, default: '' },
  state: { type: String, enum: ['completed', 'current', 'pending', 'rejected'], default: 'pending' }
}, { _id: false });

const refundRequestSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  refundId: { type: String, required: true, unique: true },
  studentId: { type: String, required: true },
  studentName: { type: String, required: true },
  initials: { type: String, required: true },
  avatarBg: { type: String, default: '#EDE9FE' },
  avatarColor: { type: String, default: '#6D28D9' },
  course: { type: String, required: true },
  courseBg: { type: String, default: '#EDE9FE' },
  courseColor: { type: String, default: '#6D28D9' },
  enrollmentDate: { type: String, default: 'Sep 15, 2026' },
  totalCourseFee: { type: Number, default: 40000 },
  amountPaid: { type: Number, default: 20000 },
  refundAmount: { type: Number, default: 20000 },
  processingFee: { type: Number, default: 0 },
  reason: { type: String, required: true },
  requestDate: { type: String, required: true },
  requestTime: { type: String, default: '10:24 AM' },
  status: { type: String, enum: ['Pending', 'Approved', 'Rejected', 'Processed', 'Cancelled'], default: 'Pending' },
  timeline: [refundTimelineSchema]
}, {
  timestamps: true
});

module.exports = mongoose.model('RefundRequest', refundRequestSchema);
