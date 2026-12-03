const mongoose = require('mongoose');

const invoiceInstallmentSchema = new mongoose.Schema({
  number: { type: Number, required: true },
  label: { type: String, required: true },
  amount: { type: Number, required: true },
  dateNote: { type: String, default: '' },
  status: { type: String, enum: ['Paid', 'Pending', 'Due'], default: 'Pending' }
}, { _id: false });

const studentInvoiceSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  invoiceNo: { type: String, required: true, unique: true },
  studentId: { type: String, required: true },
  studentName: { type: String, required: true },
  email: { type: String, default: 'student@gmail.com' },
  phone: { type: String, default: '+91 98765 43210' },
  initials: { type: String, required: true },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#2563EB' },
  course: { type: String, required: true },
  courseBg: { type: String, default: '#DBEAFE' },
  courseColor: { type: String, default: '#1D4ED8' },
  amount: { type: Number, default: 40000 },
  paidAmount: { type: Number, default: 0 },
  dueAmount: { type: Number, default: 40000 },
  issueDate: { type: String, default: 'Nov 22, 2026' },
  subscriptionMonth: { type: String, default: 'Nov 2026' },
  paymentPlan: { type: String, default: '2 Installments' },
  particulars: { type: String, default: 'Course - Training + Internship' },
  status: { type: String, enum: ['Paid', 'Pending', 'Overdue', 'Cancelled', 'Draft'], default: 'Pending' },
  installments: [invoiceInstallmentSchema]
}, {
  timestamps: true
});

module.exports = mongoose.model('StudentInvoice', studentInvoiceSchema);
