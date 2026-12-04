const mongoose = require('mongoose');

const communicationLogSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  dateStr: { type: String, required: true },
  timeStr: { type: String, required: true },
  channel: { type: String, enum: ['WhatsApp', 'Email', 'SMS', 'In-App'], required: true },
  recipientName: { type: String, default: '' },
  recipientContact: { type: String, required: true },
  messageType: { type: String, required: true },
  typeBg: { type: String, default: '#EDE9FE' },
  typeColor: { type: String, default: '#6D28D9' },
  preview: { type: String, required: true },
  status: { type: String, enum: ['Delivered', 'Opened', 'Clicked', 'Failed'], default: 'Delivered' }
}, {
  timestamps: true
});

module.exports = mongoose.model('CommunicationLog', communicationLogSchema);
