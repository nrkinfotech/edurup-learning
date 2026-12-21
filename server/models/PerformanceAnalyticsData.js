const mongoose = require('mongoose');

const PerformanceAnalyticsDataSchema = new mongoose.Schema({
  scopeKey: { type: String, required: true, unique: true },
  kpis: {
    totalStudents: Number,
    avgPerformance: Number,
    performanceDelta: String,
    avgAttendance: Number,
    attendanceDelta: String,
    avgCourseProgress: Number,
    progressDelta: String,
    avgAssessmentScore: Number,
    assessmentDelta: String,
    courseCompletion: Number
  },
  trend: {
    labels: [String],
    assessmentScores: [Number],
    courseProgress: [Number],
    attendance: [Number]
  },
  overallBreakdown: [
    {
      label: String,
      pct: Number,
      color: String
    }
  ],
  distribution: [
    {
      bucket: String,
      sublabel: String,
      pct: Number,
      color: String
    }
  ],
  coursePerformance: [
    {
      course: String,
      iconClass: String,
      iconBg: String,
      iconColor: String,
      students: Number,
      avgScore: Number,
      progress: Number
    }
  ],
  topBatches: [
    {
      rank: Number,
      batch: String,
      course: String,
      avgScore: Number,
      attendance: Number
    }
  ],
  insights: [String],
  supportCount: Number
}, { timestamps: true });

module.exports = mongoose.model('PerformanceAnalyticsData', PerformanceAnalyticsDataSchema);
