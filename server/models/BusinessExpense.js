const mongoose = require('mongoose');

const businessExpenseSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  date: { type: String, required: true },
  category: { type: String, required: true },
  categoryBg: { type: String, default: '#DBEAFE' },
  categoryColor: { type: String, default: '#1D4ED8' },
  description: { type: String, required: true },
  vendor: { type: String, required: true },
  amount: { type: Number, required: true },
  paymentMode: { type: String, default: 'Bank Transfer' },
  status: { type: String, enum: ['Paid', 'Pending'], default: 'Paid' }
}, {
  timestamps: true
});

module.exports = mongoose.model('BusinessExpense', businessExpenseSchema);
