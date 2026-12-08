const mongoose = require('mongoose');

const OrganizationSettingSchema = new mongoose.Schema({
  profile: {
    organizationName: { type: String, default: 'Edurup Online Pvt Ltd' },
    brandName: { type: String, default: 'Edurup Learning' },
    organizationType: { type: String, default: 'EdTech / Training Institute' },
    cinNumber: { type: String, default: 'U80301KA2025PTC198765' },
    gstNumber: { type: String, default: '29AAECE1234F1ZP' },
    establishedYear: { type: String, default: '2025' },
    timezone: { type: String, default: '(GMT+05:30) India (IST)' },
    website: { type: String, default: 'https://eduruplearning.com' },
    about: {
      type: String,
      default: 'Edurup Learning (Edurup Online Pvt Ltd) is an EdTech company providing industry-focused training, internships and placement support in Data Analytics, Data Science, Digital Marketing, Full Stack Development and more.'
    }
  },
  branding: {
    primaryColor: { type: String, default: '#004F4E' },
    secondaryColor: { type: String, default: '#0B4F46' },
    accentColor: { type: String, default: '#F59E0B' },
    logoLabel: { type: String, default: 'Edurup Learning' }
  },
  contact: {
    officialEmail: { type: String, default: 'support@eduruplearning.com' },
    phoneWhatsapp: { type: String, default: '+91 87925 88387' },
    alternatePhone: { type: String, default: '+91 80885 44221' }
  },
  addresses: {
    headquarters: { type: String, default: 'HSR Layout Sector 2, Bengaluru, Karnataka 560102' },
    cityStateCountry: { type: String, default: 'Bengaluru, Karnataka, India' }
  },
  legal: {
    panNumber: { type: String, default: 'AAECE1234F' },
    invoicePrefix: { type: String, default: 'INV-EDU-2026' }
  },
  operational: {
    workingDays: { type: String, default: 'Monday – Saturday' },
    supportHours: { type: String, default: '09:30 AM – 07:30 PM IST' }
  }
}, { timestamps: true });

module.exports = mongoose.model('OrganizationSetting', OrganizationSettingSchema);
