const mongoose = require('mongoose');

const installmentSchema = new mongoose.Schema({
  number: { type: Number, required: true },
  label: { type: String, required: true },
  amount: { type: Number, required: true },
  formattedAmount: { type: String, required: true },
  paidOn: { type: String, default: '—' },
  status: { type: String, enum: ['Paid', 'Pending', 'Due'], default: 'Pending' }
}, { _id: false });

const studentFeePaymentSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  studentId: { type: String, required: true, unique: true },
  studentName: { type: String, required: true },
  email: { type: String, default: '' },
  initials: { type: String, required: true },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#2563EB' },
  course: { type: String, required: true },
  courseBg: { type: String, default: '#DBEAFE' },
  courseColor: { type: String, default: '#1D4ED8' },
  enrolledOn: { type: String, default: 'Sep 15, 2026' },
  courseFee: { type: Number, default: 40000 },
  paidAmount: { type: Number, default: 0 },
  outstandingAmount: { type: Number, default: 40000 },
  installmentsCompleted: { type: Number, default: 0 },
  installmentsTotal: { type: Number, default: 2 },
  paymentPlan: { type: String, default: '2 Installments (₹20,000 + ₹20,000)' },
  paymentStatus: { type: String, enum: ['Fully Paid', 'Partial', 'Pending', 'Failed'], default: 'Pending' },
  lastPaymentDate: { type: String, default: '—' },
  subscriptionMonth: { type: String, default: 'Sep 2026' },
  installments: [installmentSchema]
}, {
  timestamps: true
});

module.exports = mongoose.model('StudentFeePayment', studentFeePaymentSchema);
