const mongoose = require('mongoose');

const ChecklistItemSchema = new mongoose.Schema({
  text: { type: String, required: true },
  done: { type: Boolean, default: false }
}, { _id: false });

const TaskTemplateSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  name: { type: String, required: true },
  category: { type: String, default: 'Data Analytics' },
  type: { type: String, enum: ['Task', 'Project'], default: 'Task' },
  scope: { type: String, enum: ['Course', 'Project', 'Internship'], default: 'Course' },
  estimatedTime: { type: String, default: '4 Hours' },
  usage: { type: Number, default: 0 },
  status: { type: String, enum: ['Active', 'Draft'], default: 'Active' },
  description: { type: String, default: '' },
  difficulty: { type: String, enum: ['Beginner', 'Intermediate', 'Advanced'], default: 'Intermediate' },
  tags: { type: [String], default: [] },
  checklist: [ChecklistItemSchema]
}, { timestamps: true });

module.exports = mongoose.model('TaskTemplate', TaskTemplateSchema);
