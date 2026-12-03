const mongoose = require('mongoose');

const financeOverviewSchema = new mongoose.Schema({
  period: { type: String, default: 'Last 6 Months' },
  kpis: {
    totalRevenue: {
      amount: { type: Number, default: 13600000 },
      formatted: { type: String, default: '₹1,36,00,000' },
      growth: { type: String, default: '+28%' }
    },
    feesCollected: {
      amount: { type: Number, default: 10800000 },
      formatted: { type: String, default: '₹1,08,00,000' },
      growth: { type: String, default: '+25%' }
    },
    outstandingDues: {
      amount: { type: Number, default: 2800000 },
      formatted: { type: String, default: '₹28,00,000' },
      growth: { type: String, default: '-12%' }
    },
    totalEnrollments: {
      value: { type: Number, default: 3248 },
      growth: { type: String, default: '+18%' }
    },
    fullyPaidStudents: {
      value: { type: Number, default: 2862 },
      percentage: { type: String, default: '88%' }
    },
    pendingPayments: {
      value: { type: Number, default: 386 },
      percentage: { type: String, default: '12%' }
    }
  },
  revenueTrend: {
    growth: { type: String, default: '+28%' },
    periodLabel: { type: String, default: 'vs previous 6 months' },
    peakValue: { type: String, default: '₹26.0L' },
    peakMonth: { type: String, default: 'Nov' },
    labels: {
      type: [String],
      default: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov']
    },
    values: {
      type: [Number],
      default: [7.5, 13.0, 14.5, 17.0, 20.5, 26.0]
    }
  },
  feeCollectionStatus: {
    totalShort: { type: String, default: '₹1.36Cr' },
    collectedAmount: { type: String, default: '₹1,08,00,000' },
    collectedPercentage: { type: Number, default: 79 },
    outstandingAmount: { type: String, default: '₹28,00,000' },
    outstandingPercentage: { type: Number, default: 21 },
    collectionRate: { type: Number, default: 79 }
  },
  outstandingDuesByCourse: [{
    course: { type: String, required: true },
    amount: { type: Number, required: true },
    formatted: { type: String, required: true },
    percentage: { type: Number, required: true }
  }],
  recentTransactions: [{
    order: { type: Number },
    studentName: { type: String, required: true },
    course: { type: String, required: true },
    courseBg: { type: String, default: '#DBEAFE' },
    courseColor: { type: String, default: '#1D4ED8' },
    amount: { type: Number, required: true },
    formattedAmount: { type: String, required: true },
    type: { type: String, default: 'Payment' },
    paymentMode: { type: String, default: 'UPI' },
    status: { type: String, default: 'Success' },
    date: { type: String, required: true }
  }],
  financialSummary: {
    totalRevenue: { type: String, default: '₹1,36,00,000' },
    totalCollections: { type: String, default: '₹1,08,00,000' },
    totalDues: { type: String, default: '₹28,00,000' },
    totalExpenses: { type: String, default: '₹19,50,000' },
    netProfit: { type: String, default: '₹88,50,000' },
    totalExpensesAmount: { type: Number, default: 1950000 },
    netProfitAmount: { type: Number, default: 8850000 }
  },
  courseWiseRevenue: [{
    course: { type: String, required: true },
    amount: { type: Number, required: true },
    formatted: { type: String, required: true },
    percentage: { type: Number, required: true }
  }]
}, {
  timestamps: true
});

module.exports = mongoose.model('FinanceOverview', financeOverviewSchema);
