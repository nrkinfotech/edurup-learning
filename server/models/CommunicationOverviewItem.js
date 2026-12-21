const mongoose = require('mongoose');

const CommunicationOverviewItemSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  kind: { type: String, enum: ['recent', 'scheduled'], default: 'recent' },
  title: { type: String, required: true },
  channelType: {
    type: String,
    enum: ['Message', 'Announcement', 'Email', 'Email Campaign', 'Notification'],
    default: 'Message'
  },
  audience: { type: String, default: 'All Students' },
  timestampLabel: { type: String, default: 'Dec 16, 10:30 AM' },
  monthShort: { type: String, default: 'Dec' },
  dayNum: { type: String, default: '17' },
  status: { type: String, enum: ['Sent', 'Read', 'Scheduled'], default: 'Sent' },
  body: { type: String, default: '' }
}, { timestamps: true });

module.exports = mongoose.model('CommunicationOverviewItem', CommunicationOverviewItemSchema);
