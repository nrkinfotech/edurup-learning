const mongoose = require('mongoose');

const workflowStepSchema = new mongoose.Schema({
  stepNumber: { type: Number, required: true },
  delayLabel: { type: String, required: true },
  channel: { type: String, enum: ['WhatsApp', 'Email', 'SMS', 'In-App'], default: 'WhatsApp' },
  title: { type: String, required: true },
  preview: { type: String, required: true }
}, { _id: false });

const automationWorkflowSchema = new mongoose.Schema({
  order: { type: Number, required: true },
  name: { type: String, required: true },
  category: { type: String, enum: ['Enrollment', 'Payments', 'Learning', 'Internship', 'Others'], default: 'Enrollment' },
  trigger: { type: String, required: true },
  triggerIcon: { type: String, default: 'fa-graduation-cap' },
  triggerColor: { type: String, default: '#2563EB' },
  channels: { type: [String], default: ['WhatsApp', 'Email'] },
  audience: { type: String, default: 'Students (All Courses)' },
  status: { type: String, enum: ['Active', 'Paused', 'Draft'], default: 'Active' },
  description: { type: String, default: '' },
  createdOn: { type: String, default: 'Oct 10, 2026' },
  lastUpdated: { type: String, default: 'Nov 26, 2026' },
  steps: [workflowStepSchema]
}, {
  timestamps: true
});

module.exports = mongoose.model('AutomationWorkflow', automationWorkflowSchema);
