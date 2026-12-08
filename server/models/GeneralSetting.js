const mongoose = require('mongoose');

const GeneralSettingSchema = new mongoose.Schema({
  platform: {
    platformName: { type: String, default: 'Edurup Learning' },
    defaultLanguage: { type: String, default: 'English' },
    defaultTimezone: { type: String, default: '(GMT+05:30) India (IST)' },
    defaultCurrency: { type: String, default: 'INR (₹)' }
  },
  dateTime: {
    dateFormat: { type: String, default: 'DD MMM, YYYY (26 Nov, 2026)' },
    timeFormat: { type: String, default: '12-hour (06:00 PM)' }
  },
  academic: {
    defaultBatchDuration: { type: String, default: '4 Months' },
    defaultClassType: { type: String, default: 'Live (Online)' },
    enableClassRecording: { type: Boolean, default: true },
    autoEnrollAfterPayment: { type: Boolean, default: true }
  },
  communication: {
    fromEmail: { type: String, default: 'noreply@eduruplearning.com' },
    replyToEmail: { type: String, default: 'support@eduruplearning.com' },
    fromName: { type: String, default: 'Edurup Learning' },
    defaultSender: { type: String, default: 'Edurup Learning' }
  },
  notifications: {
    enrollment: { type: Boolean, default: true },
    payment: { type: Boolean, default: true },
    classReminders: { type: Boolean, default: true },
    assignmentReminders: { type: Boolean, default: true },
    internshipUpdates: { type: Boolean, default: true }
  },
  preferences: {
    defaultLandingPage: { type: String, default: 'Dashboard' },
    sessionTimeout: { type: String, default: '60 Minutes' },
    maxUploadSize: { type: String, default: '50 MB' },
    allowedFileTypes: { type: String, default: 'PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX, JPG, PNG' },
    allowStudentSignup: { type: Boolean, default: true },
    allowLeadCapture: { type: Boolean, default: true },
    showWhatsAppChat: { type: Boolean, default: true },
    enableDarkMode: { type: Boolean, default: false },
    showHelpTutorials: { type: Boolean, default: true }
  }
}, { timestamps: true });

module.exports = mongoose.model('GeneralSetting', GeneralSettingSchema);
