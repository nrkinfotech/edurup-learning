const mongoose = require('mongoose');

const IntegrationItemSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  key: { type: String, required: true, unique: true },
  name: { type: String, required: true },
  category: {
    type: String,
    enum: ['Communication', 'Payments', 'Marketing & Ads', 'CRM & Leads', 'Analytics & Reports', 'Productivity', 'Developer'],
    default: 'Productivity'
  },
  description: { type: String, default: '' },
  status: { type: String, enum: ['Connected', 'In Progress', 'Not Connected'], default: 'Not Connected' },
  secondaryAction: { type: String, default: 'Sync Now' },
  apiKey: { type: String, default: '' },
  webhookUrl: { type: String, default: '' },
  lastSyncedAt: { type: String, default: 'Just now' }
}, { timestamps: true });

module.exports = mongoose.model('IntegrationItem', IntegrationItemSchema);
