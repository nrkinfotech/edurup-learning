const mongoose = require('mongoose');

const certificateSettingSchema = new mongoose.Schema({
  organization: {
    instituteName: { type: String, default: 'Edurup Learning' },
    shortName: { type: String, default: 'Edurup' },
    website: { type: String, default: 'https://www.eduruplearning.com' },
    email: { type: String, default: 'info@eduruplearning.com' },
    phone: { type: String, default: '+91 99000 12345' },
    address: { type: String, default: '3rd Floor, Mfar, Silver Line Tech Park, EPIP Zone, Whitefield, Bengaluru - 560066' },
    logoUrl: { type: String, default: 'assets/logo.png' }
  },
  documentConfiguration: {
    enableCourseCertificates: { type: Boolean, default: true },
    enableInternshipCertificates: { type: Boolean, default: true },
    enableExperienceLetters: { type: Boolean, default: true },
    enableLOR: { type: Boolean, default: true },
    autoGenerateCertificateId: { type: Boolean, default: true }
  },
  numberingFormat: {
    certificateIdFormat: { type: String, default: 'EDU-CC-{YEAR}-{SEQ}' },
    internshipIdFormat: { type: String, default: 'EDU-IC-{YEAR}-{SEQ}' },
    experienceLetterIdFormat: { type: String, default: 'EDU-EL-{YEAR}-{SEQ}' },
    lorIdFormat: { type: String, default: 'EDU-LOR-{YEAR}-{SEQ}' }
  },
  approvalWorkflow: {
    courseCertificate: { type: String, default: 'Auto (on completion)' },
    internshipCertificate: { type: String, default: 'Trainer Review → Admin Approval' },
    experienceLetter: { type: String, default: 'Admin Approval' },
    lor: { type: String, default: 'Trainer Recommendation → Admin Approval' }
  },
  verificationSettings: {
    enablePublicVerificationPortal: { type: Boolean, default: true },
    showQrCodeOnDocuments: { type: Boolean, default: true },
    verificationUrl: { type: String, default: 'https://verify.eduruplearning.com' },
    allowDownloadFromVerificationPage: { type: Boolean, default: true }
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('CertificateSetting', certificateSettingSchema);
