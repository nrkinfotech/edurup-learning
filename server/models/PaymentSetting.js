const mongoose = require('mongoose');

const gatewaySchema = new mongoose.Schema({
  id: { type: String, required: true },
  name: { type: String, required: true },
  description: { type: String, required: true },
  enabled: { type: Boolean, default: true },
  apiKey: { type: String, default: '' },
  apiSecret: { type: String, default: '' },
  webhookUrl: { type: String, default: 'https://eduruplearning.com/api/payment/webhook' }
}, { _id: false });

const paymentMethodSchema = new mongoose.Schema({
  id: { type: String, required: true },
  name: { type: String, required: true },
  subtext: { type: String, required: true },
  enabled: { type: Boolean, default: true }
}, { _id: false });

const paymentSettingSchema = new mongoose.Schema({
  mode: { type: String, enum: ['live', 'test'], default: 'live' },
  gateways: [gatewaySchema],
  acceptedMethods: [paymentMethodSchema],
  defaults: {
    currency: { type: String, default: 'INR – Indian Rupee (₹)' },
    captureMode: { type: String, default: 'Automatic (Recommended)' },
    successRedirectUrl: { type: String, default: 'https://eduruplearning.com/payment/success' },
    failureRedirectUrl: { type: String, default: 'https://eduruplearning.com/payment/failed' }
  },
  planSettings: {
    allowFullPayment: { type: Boolean, default: true },
    allowInstallments: { type: Boolean, default: true },
    showPlanOnCoursePage: { type: Boolean, default: true },
    allowCustomAmount: { type: Boolean, default: false }
  },
  summaryMeta: {
    paymentPlansCount: { type: Number, default: 2 },
    installmentRulesCount: { type: Number, default: 1 },
    taxLabel: { type: String, default: 'GST (18%)' }
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('PaymentSetting', paymentSettingSchema);
