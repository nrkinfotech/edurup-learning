const mongoose = require('mongoose');

const HiringDriveSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  company: { type: String, required: true },
  companySub: { type: String, default: '' },
  logoCode: { type: String, default: 'HD' },
  logoBg: { type: String, default: '#EFF6FF' },
  logoColor: { type: String, default: '#2563EB' },
  jobRoles: { type: String, required: true },
  eligiblePrograms: { type: String, default: 'Data Analytics' },
  driveDate: { type: String, default: 'Dec 28, 2026' },
  driveTime: { type: String, default: '10:00 AM' },
  mode: { type: String, enum: ['Virtual', 'Onsite', 'Hybrid'], default: 'Virtual' },
  status: { type: String, enum: ['Live', 'Upcoming', 'Completed'], default: 'Upcoming' },
  appliedCount: { type: Number, default: 0 },
  eligibleCount: { type: Number, default: 120 },
  shortlistedCount: { type: Number, default: 0 },
  selectedCount: { type: Number, default: 0 },
  packageLpa: { type: String, default: '6.5 LPA' },
  location: { type: String, default: 'Bengaluru / Remote' },
  notes: { type: String, default: '' }
}, { timestamps: true });

module.exports = mongoose.model('HiringDrive', HiringDriveSchema);
