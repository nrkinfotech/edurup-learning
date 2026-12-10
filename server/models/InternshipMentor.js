const mongoose = require('mongoose');

const InternshipMentorSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  email: { type: String, required: true },
  initials: { type: String, default: 'RV' },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#1D4ED8' },
  domain: { type: String, default: 'Data Analytics' },
  assignedInterns: { type: Number, default: 12 },
  activeProjects: { type: Number, default: 3 },
  status: { type: String, enum: ['Active', 'On Leave', 'Inactive'], default: 'Active' },
  phone: { type: String, default: '+91 98450 11223' },
  designation: { type: String, default: 'Lead Industry Mentor' },
  nextSession: { type: String, default: 'Tomorrow, 05:00 PM' },
  evaluationScore: { type: String, default: '4.8 / 5.0' }
}, { timestamps: true });

module.exports = mongoose.model('InternshipMentor', InternshipMentorSchema);
