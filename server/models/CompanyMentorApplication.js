const mongoose = require('mongoose');

const CompanyMentorApplicationSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  email: { type: String, required: true },
  phone: { type: String, default: '+91 98765 43210' },
  location: { type: String, default: 'Bengaluru, Karnataka' },
  profileUrl: { type: String, default: 'linkedin.com/in/profile' },
  type: { type: String, enum: ['Company', 'Mentor'], default: 'Mentor' },
  industryOrExpertise: { type: String, default: 'Data Science, AI' },
  appliedOn: { type: String, default: 'Dec 15, 2026' },
  status: {
    type: String,
    enum: ['Approved', 'Under Review', 'Shortlisted', 'Rejected'],
    default: 'Under Review'
  },
  avatarCode: { type: String, default: 'AP' },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#1D4ED8' },
  designation: { type: String, default: 'Senior Data Scientist' },
  company: { type: String, default: 'Flipkart' },
  experience: { type: String, default: '4 Years' },
  expertiseTags: [String],
  availability: { type: String, default: 'Weekend (Sat – Sun), 2–4 Hours / Week' },
  proposal: { type: String, default: '' },
  documents: [String],
  internalNotes: { type: String, default: 'Profile verified by Partnerships team.' }
}, { timestamps: true });

module.exports = mongoose.model('CompanyMentorApplication', CompanyMentorApplicationSchema);
