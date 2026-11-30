const mongoose = require('mongoose');

const reportOverviewSchema = new mongoose.Schema({
  kpis: {
    totalStudents: {
      value: { type: Number, default: 3248 },
      growth: { type: String, default: '+18%' }
    },
    totalCourses: {
      value: { type: Number, default: 12 }
    },
    activeLearners: {
      value: { type: Number, default: 1286 },
      growth: { type: String, default: '+22%' }
    },
    totalInterns: {
      value: { type: Number, default: 842 },
      growth: { type: String, default: '+26%' }
    },
    placedStudents: {
      value: { type: Number, default: 589 },
      growth: { type: String, default: '+19%' }
    },
    certificatesIssued: {
      value: { type: Number, default: 4721 }
    },
    lorsIssued: {
      value: { type: Number, default: 228 }
    }
  },
  enrollmentsTrend: {
    growth: { type: String, default: '+22%' },
    period: { type: String, default: 'vs. previous period' },
    peakValue: { type: Number, default: 520 },
    peakMonth: { type: String, default: 'Nov' },
    labels: {
      type: [String],
      default: ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov']
    },
    values: {
      type: [Number],
      default: [220, 260, 240, 320, 380, 520]
    }
  },
  courseEnrollments: {
    total: { type: Number, default: 3248 },
    items: [{
      name: { type: String, required: true },
      percentage: { type: Number, required: true },
      count: { type: Number, required: true },
      color: { type: String, default: '#2563EB' }
    }]
  },
  overallPerformance: [{
    metric: { type: String, required: true },
    percentage: { type: Number, required: true },
    color: { type: String, default: '#10B981' }
  }],
  placementAnalytics: {
    placementRate: { type: Number, default: 70 },
    placedStudents: { type: Number, default: 589 },
    hiringPartners: { type: String, default: '250+' },
    growth: { type: String, default: '+19%' },
    growthPeriod: { type: String, default: 'vs. last period' }
  },
  internshipAnalytics: {
    totalInterns: { type: Number, default: 842 },
    ongoing: { type: Number, default: 618 },
    completed: { type: Number, default: 224 },
    conversionToPlacement: { type: Number, default: 82 }
  },
  certificatesLorAnalytics: {
    certificatesIssued: { type: Number, default: 4721 },
    certificatesGrowth: { type: String, default: '+21%' },
    lorsIssued: { type: Number, default: 228 },
    lorsGrowth: { type: String, default: '+15%' }
  },
  topPerformingCourses: [{
    rank: { type: Number, required: true },
    course: { type: String, required: true },
    enrollments: { type: Number, required: true },
    completion: { type: Number, required: true },
    placement: { type: Number, required: true },
    badgeBg: { type: String, default: '#EFF6FF' },
    badgeColor: { type: String, default: '#2563EB' }
  }],
  keyInsights: [{
    text: { type: String, required: true },
    type: { type: String, enum: ['positive', 'target', 'info', 'document', 'warning'], default: 'info' },
    icon: { type: String, default: 'fa-arrow-trend-up' },
    bg: { type: String, default: '#ECFDF5' },
    color: { type: String, default: '#10B981' }
  }]
}, {
  timestamps: true
});

module.exports = mongoose.model('ReportOverview', reportOverviewSchema);
