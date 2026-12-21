const mongoose = require('mongoose');

const PlatformUserSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  email: { type: String, required: true },
  avatarCode: { type: String, default: 'US' },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#1D4ED8' },
  role: {
    type: String,
    enum: ['Super Admin', 'Admin', 'Trainer', 'Sales Executive', 'Mentor', 'Student', 'Company Partner'],
    default: 'Admin'
  },
  department: { type: String, default: 'Management' },
  status: { type: String, enum: ['Active', 'Inactive'], default: 'Active' },
  lastLoginDate: { type: String, default: 'Dec 07, 2026' },
  lastLoginTime: { type: String, default: '10:24 AM' }
}, { timestamps: true });

module.exports = mongoose.model('PlatformUser', PlatformUserSchema);
