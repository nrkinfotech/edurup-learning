const mongoose = require('mongoose');

const reportScheduleSchema = new mongoose.Schema({
  title: { type: String, required: true },
  frequency: { type: String, required: true },
  recipients: { type: String, default: 'finance@edurup.in' },
  status: { type: String, enum: ['Active', 'Paused'], default: 'Active' }
}, { _id: true });

const financialReportDataSchema = new mongoose.Schema({
  period: { type: String, default: 'Last 6 Months' },
  kpis: {
    totalRevenue: { value: { type: String, default: '₹1,36,00,000' }, delta: { type: String, default: '+28%' } },
    totalCollections: { value: { type: String, default: '₹1,08,00,000' }, delta: { type: String, default: '+25%' } },
    outstandingDues: { value: { type: String, default: '₹28,00,000' }, delta: { type: String, default: '-12%' } },
    totalExpenses: { value: { type: String, default: '₹88,50,000' }, delta: { type: String, default: '+18%' } },
    netProfit: { value: { type: String, default: '₹47,50,000' }, delta: { type: String, default: '+32%' } },
    profitMargin: { value: { type: String, default: '35%' }, delta: { type: String, default: '+3.5 pp' } }
  },
  trend: {
    labels: { type: [String], default: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'] },
    revenue: { type: [Number], default: [12.4, 13.8, 15.2, 16.9, 17.8, 14.8] },
    expenses: { type: [Number], default: [8.5, 9.2, 10.1, 11.0, 11.8, 10.0] },
    profit: { type: [Number], default: [3.9, 4.6, 5.1, 5.9, 6.0, 4.8] }
  },
  incomeBreakdown: [{
    name: { type: String, required: true },
    amount: { type: String, required: true },
    percentage: { type: Number, required: true },
    color: { type: String, required: true }
  }],
  expenseBreakdown: [{
    name: { type: String, required: true },
    percentage: { type: Number, required: true },
    color: { type: String, required: true }
  }],
  pnlSummary: [{
    particulars: { type: String, required: true },
    amount: { type: String, required: true },
    pctOfRevenue: { type: String, required: true },
    rowStyle: { type: String, default: '' }
  }],
  courseRevenue: [{
    course: { type: String, required: true },
    revenue: { type: String, required: true },
    share: { type: Number, required: true }
  }],
  insights: { type: [String], default: [] },
  schedules: [reportScheduleSchema]
}, {
  timestamps: true
});

module.exports = mongoose.model('FinancialReportData', financialReportDataSchema);
