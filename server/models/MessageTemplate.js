const mongoose = require('mongoose');

const messageTemplateSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  name: { type: String, required: true },
  channel: { type: String, enum: ['WhatsApp', 'Email', 'SMS', 'In-App'], default: 'WhatsApp' },
  category: { type: String, default: 'Enrollment' },
  categoryBg: { type: String, default: '#EDE9FE' },
  categoryColor: { type: String, default: '#6D28D9' },
  usageCount: { type: Number, default: 0 },
  status: { type: String, enum: ['Active', 'Inactive', 'Draft'], default: 'Active' },
  updatedDate: { type: String, default: 'Nov 26, 2026' },
  variables: { type: [String], default: ['{{First Name}}', '{{Course Name}}', '{{Batch Start Date}}'] },
  description: { type: String, default: '' },
  bodyText: { type: String, required: true }
}, {
  timestamps: true
});

module.exports = mongoose.model('MessageTemplate', messageTemplateSchema);
