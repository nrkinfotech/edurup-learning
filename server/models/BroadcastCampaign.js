const mongoose = require('mongoose');

const broadcastCampaignSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  name: { type: String, required: true },
  channel: { type: String, enum: ['WhatsApp', 'Email', 'SMS', 'In-App'], default: 'WhatsApp' },
  audience: { type: String, default: 'Students (Data Analytics, Data Science)' },
  recipients: { type: Number, default: 1240 },
  delivered: { type: Number, default: 1182 },
  openRate: { type: String, default: '47.9%' },
  clickRate: { type: String, default: '10.4%' },
  messageBody: { type: String, default: '' },
  attachmentName: { type: String, default: '' },
  status: { type: String, enum: ['Completed', 'Draft', 'Scheduled'], default: 'Completed' },
  dateStr: { type: String, default: 'Nov 26, 2026' },
  timeStr: { type: String, default: '06:00 PM' }
}, {
  timestamps: true
});

module.exports = mongoose.model('BroadcastCampaign', broadcastCampaignSchema);
