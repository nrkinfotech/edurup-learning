const mongoose = require('mongoose');

const AuditLogSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  dateLabel: { type: String, default: 'Dec 07, 2026' },
  timeLabel: { type: String, default: '10:24 AM' },
  userName: { type: String, required: true },
  userEmail: { type: String, required: true },
  avatarCode: { type: String, default: 'AD' },
  avatarBg: { type: String, default: '#DBEAFE' },
  avatarColor: { type: String, default: '#1D4ED8' },
  action: {
    type: String,
    enum: ['Create', 'Update', 'Permission', 'Delete', 'Login', 'System'],
    default: 'Update'
  },
  category: {
    type: String,
    enum: ['Login Activity', 'Data Changes', 'User & Access', 'Permission Changes', 'System Activity'],
    default: 'Data Changes'
  },
  module: { type: String, default: 'System' },
  details: { type: String, required: true },
  ipAddress: { type: String, default: '106.51.23.90' },
  device: { type: String, default: 'Desktop (Windows 11)' },
  browser: { type: String, default: 'Chrome 120.0' },
  status: { type: String, enum: ['Success', 'Failed'], default: 'Success' }
}, { timestamps: true });

module.exports = mongoose.model('AuditLog', AuditLogSchema);
