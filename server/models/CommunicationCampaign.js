const mongoose = require('mongoose');

const CommunicationCampaignSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  description: { type: String, default: '' },
  channel: { type: String, enum: ['WhatsApp', 'Email', 'SMS', 'In-App'], default: 'WhatsApp' },
  audience: { type: String, default: 'Students' },
  course: { type: String, default: 'All Courses' },
  sent: { type: Number, default: 0 },
  delivered: { type: Number, default: 0 },
  opened: { type: Number, default: 0 },
  clicked: { type: Number, default: 0 },
  openRate: { type: String, default: '0.0%' },
  clickRate: { type: String, default: '0.0%' },
  status: { type: String, enum: ['Completed', 'Scheduled', 'Draft'], default: 'Completed' },
  dateStr: { type: String, default: '' },
  timeStr: { type: String, default: '' },
  completedOn: { type: String, default: '' },
  messagePreview: { type: String, default: '' }
}, { timestamps: true });

module.exports = mongoose.model('CommunicationCampaign', CommunicationCampaignSchema);
