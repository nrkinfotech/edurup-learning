const mongoose = require('mongoose');

const LineItemSchema = new mongoose.Schema({
  label: { type: String, required: true },
  amount: { type: Number, required: true },
  pct: { type: String, required: true }
}, { _id: false });

const ProfitLossStatementSchema = new mongoose.Schema({
  periodKey: { type: String, required: true, unique: true },
  periodLabel: { type: String, required: true },
  revenueDelta: { type: String, default: '+18.4% vs previous period' },
  expenseDelta: { type: String, default: '+12.7% vs previous period' },
  roiPct: { type: String, default: '35.9%' },
  roiDelta: { type: String, default: '+4.8% vs previous period' },
  taxRateLabel: { type: String, default: 'Less: Taxes (Estimated @ 27%)' },
  taxAmount: { type: Number, default: 390000 },
  revenueItems: [LineItemSchema],
  expenseItems: [LineItemSchema],
  monthlyTrend: {
    labels: [String],
    revenueLakhs: [Number],
    expensesLakhs: [Number],
    netProfitLakhs: [Number]
  },
  insights: [String]
}, { timestamps: true });

module.exports = mongoose.model('ProfitLossStatement', ProfitLossStatementSchema);
