const mongoose = require('mongoose');

const lorSchema = new mongoose.Schema({
  order: {
    type: Number,
    required: true,
    index: true
  },
  studentName: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  studentEmail: {
    type: String,
    trim: true
  },
  avatarInitials: {
    type: String,
    default: 'AK'
  },
  avatarColor: {
    type: String,
    default: '#2563EB'
  },
  course: {
    type: String,
    required: true,
    trim: true,
    index: true
  },
  lorPurpose: {
    type: String,
    enum: ['Internship Performance', 'Project / Capstone', 'Academic & Skills'],
    default: 'Internship Performance',
    index: true
  },
  purposeIcon: {
    type: String,
    default: 'fa-briefcase'
  },
  purposeColor: {
    type: String,
    default: '#8B5CF6'
  },
  lorId: {
    type: String,
    required: true,
    unique: true,
    trim: true,
    index: true
  },
  issueDate: {
    type: String,
    default: 'Nov 14, 2026'
  },
  issueDateTime: {
    type: Date,
    default: Date.now,
    index: true
  },
  status: {
    type: String,
    enum: ['Issued', 'Pending', 'Draft'],
    default: 'Issued',
    index: true
  },
  recommendationText: {
    type: String,
    default: 'This is to strongly recommend Ananya Kumar for her outstanding performance during her internship at Edurup Learning. She has consistently shown strong analytical skills, ownership, and a problem-solving mindset.'
  },
  signatoryName: {
    type: String,
    default: 'Sirija Devi'
  },
  signatoryTitle: {
    type: String,
    default: 'Director'
  },
  template: {
    type: String,
    default: 'Modern Executive'
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('LOR', lorSchema);
