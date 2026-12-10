const mongoose = require('mongoose');

const PartnershipRecordSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  tabType: {
    type: String,
    enum: ['Company', 'Mentor', 'Request', 'MoU'],
    default: 'Company'
  },
  name: { type: String, required: true },
  subtitle: { type: String, default: 'Bengaluru, India' },
  logoCode: { type: String, default: 'CO' },
  logoBg: { type: String, default: '#EFF6FF' },
  logoColor: { type: String, default: '#2563EB' },
  industry: { type: String, default: 'IT Services' },
  partnershipType: { type: String, default: 'Hiring & Internship' },
  status: { type: String, enum: ['Active', 'In Progress', 'Pending', 'Signed'], default: 'Active' },
  opportunities: { type: String, default: 'Internships • Placements' },
  contactPerson: { type: String, default: 'Corporate HR Desk' },
  contactEmail: { type: String, default: 'partnerships@eduruplearning.com' }
}, { timestamps: true });

module.exports = mongoose.model('PartnershipRecord', PartnershipRecordSchema);
