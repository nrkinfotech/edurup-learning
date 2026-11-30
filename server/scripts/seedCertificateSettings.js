const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const CertificateSetting = require('../models/CertificateSetting');

const defaultSettings = {
  organization: {
    instituteName: 'Edurup Learning',
    shortName: 'Edurup',
    website: 'https://www.eduruplearning.com',
    email: 'info@eduruplearning.com',
    phone: '+91 99000 12345',
    address: '3rd Floor, Mfar, Silver Line Tech Park, EPIP Zone, Whitefield, Bengaluru - 560066',
    logoUrl: 'assets/logo.png'
  },
  documentConfiguration: {
    enableCourseCertificates: true,
    enableInternshipCertificates: true,
    enableExperienceLetters: true,
    enableLOR: true,
    autoGenerateCertificateId: true
  },
  numberingFormat: {
    certificateIdFormat: 'EDU-CC-{YEAR}-{SEQ}',
    internshipIdFormat: 'EDU-IC-{YEAR}-{SEQ}',
    experienceLetterIdFormat: 'EDU-EL-{YEAR}-{SEQ}',
    lorIdFormat: 'EDU-LOR-{YEAR}-{SEQ}'
  },
  approvalWorkflow: {
    courseCertificate: 'Auto (on completion)',
    internshipCertificate: 'Trainer Review → Admin Approval',
    experienceLetter: 'Admin Approval',
    lor: 'Trainer Recommendation → Admin Approval'
  },
  verificationSettings: {
    enablePublicVerificationPortal: true,
    showQrCodeOnDocuments: true,
    verificationUrl: 'https://verify.eduruplearning.com',
    allowDownloadFromVerificationPage: true
  }
};

async function seedCertificateSettings() {
  try {
    await connectDB();
    console.log('MongoDB connected for Certificate Settings seeding...');

    await CertificateSetting.deleteMany({});
    console.log('Cleared existing CertificateSetting collection.');

    const doc = await CertificateSetting.create(defaultSettings);
    console.log('Successfully seeded default Certificate Settings:', doc._id);

    await mongoose.connection.close();
    console.log('Connection closed cleanly.');
    process.exit(0);
  } catch (err) {
    console.error('Certificate Settings Seeding Error:', err);
    process.exit(1);
  }
}

seedCertificateSettings();
