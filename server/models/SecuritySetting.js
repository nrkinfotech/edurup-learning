const mongoose = require('mongoose');

const SecuritySettingSchema = new mongoose.Schema({
  securityScore: { type: Number, default: 92 },
  activeUsers: { type: Number, default: 18 },
  twoFaUsers: { type: Number, default: 14 },
  twoFaPct: { type: Number, default: 78 },
  failedAttempts7d: { type: Number, default: 7 },
  authentication: {
    allowEmailUsername: { type: Boolean, default: true },
    allowMobileLogin: { type: Boolean, default: true },
    enableSsoGoogle: { type: Boolean, default: false },
    loginCaptcha: { type: Boolean, default: true },
    maxFailedAttempts: { type: String, default: '5' },
    accountLockDuration: { type: String, default: '15 Minutes' }
  },
  twoFactor: {
    enabled: { type: Boolean, default: true },
    applicableFor: { type: String, enum: ['All users', 'Admins & Staff only', 'Selected roles'], default: 'All users' }
  },
  passwordPolicy: {
    enforceStrong: { type: Boolean, default: true },
    minLength: { type: String, default: '8 Characters' },
    requireUppercase: { type: Boolean, default: true },
    requireLowercase: { type: Boolean, default: true },
    requireNumber: { type: Boolean, default: true },
    requireSpecial: { type: Boolean, default: true },
    forceChangeEvery: { type: String, default: '90 Days' }
  },
  sessionManagement: {
    timeout: { type: String, default: '60 Minutes' },
    singleActiveSession: { type: Boolean, default: false },
    showActiveSessions: { type: Boolean, default: true }
  },
  ipAccessControl: {
    whitelistEnabled: { type: Boolean, default: false },
    blacklistEnabled: { type: Boolean, default: false },
    whitelistIps: { type: [String], default: ['103.21.124.10', '49.36.88.14'] },
    blacklistIps: { type: [String], default: ['185.220.101.4'] }
  },
  dataProtection: {
    encryptionAtRest: { type: Boolean, default: true },
    httpsOnly: { type: Boolean, default: true },
    autoDbBackup: { type: Boolean, default: true },
    backupFrequency: { type: String, default: 'Daily' },
    backupRetention: { type: String, default: '30 Days' }
  },
  accountSecurity: {
    allowPasswordChange: { type: Boolean, default: true },
    emailAlertNewDevice: { type: Boolean, default: true },
    notifySuspiciousLogin: { type: Boolean, default: true }
  }
}, { timestamps: true });

module.exports = mongoose.model('SecuritySetting', SecuritySettingSchema);
