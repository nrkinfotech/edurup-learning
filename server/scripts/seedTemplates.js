const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const Template = require('../models/Template');

const templatesData = [
  {
    order: 1,
    templateName: 'Course Completion Certificate',
    templateType: 'Certificate',
    lastUpdated: 'Nov 14, 2026',
    status: 'Active',
    icon: 'fa-graduation-cap',
    iconColor: '#2563EB',
    theme: 'Classic Gold',
    title: 'Certificate of Completion',
    sampleStudent: 'Ananya Kumar',
    sampleCourse: 'Data Analytics Course',
    sampleText: 'has successfully completed the',
    sampleSubtext: 'with distinction.',
    sampleDuration: 'Duration: 4 Months | Completed on: Nov 14, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Authorized Signatory'
  },
  {
    order: 2,
    templateName: 'Advanced Course Certificate',
    templateType: 'Certificate',
    lastUpdated: 'Nov 10, 2026',
    status: 'Active',
    icon: 'fa-graduation-cap',
    iconColor: '#2563EB',
    theme: 'Modern Minimal',
    title: 'Advanced Certificate of Mastery',
    sampleStudent: 'Rahul Sharma',
    sampleCourse: 'Full Stack Engineering Track',
    sampleText: 'has demonstrated exemplary mastery in',
    sampleSubtext: 'and achieved Grade A+.',
    sampleDuration: 'Duration: 6 Months | Completed on: Nov 10, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Academic Head'
  },
  {
    order: 3,
    templateName: 'Internship Completion Certificate',
    templateType: 'Internship',
    lastUpdated: 'Nov 08, 2026',
    status: 'Active',
    icon: 'fa-certificate',
    iconColor: '#8B5CF6',
    theme: 'Corporate Blue',
    title: 'Certificate of Internship',
    sampleStudent: 'Priya Verma',
    sampleCourse: 'Software Development Internship',
    sampleText: 'has satisfactorily completed an intensive internship program in',
    sampleSubtext: 'delivering impactful real-world client modules.',
    sampleDuration: 'Duration: 3 Months | Completed on: Nov 08, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Industry Mentor'
  },
  {
    order: 4,
    templateName: 'Internship Experience Letter',
    templateType: 'Experience',
    lastUpdated: 'Nov 08, 2026',
    status: 'Active',
    icon: 'fa-file-lines',
    iconColor: '#F59E0B',
    theme: 'Executive Letterhead',
    title: 'Internship Experience Letter',
    sampleStudent: 'Vikram Kumar',
    sampleCourse: 'Digital Marketing & Growth Associate',
    sampleText: 'has successfully served with our corporate technology division as an',
    sampleSubtext: 'demonstrating remarkable professional acumen and work ethics.',
    sampleDuration: 'Period: Aug 01, 2026 to Nov 08, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Managing Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Human Resources'
  },
  {
    order: 5,
    templateName: 'Letter of Recommendation (LOR)',
    templateType: 'LOR',
    lastUpdated: 'Nov 05, 2026',
    status: 'Active',
    icon: 'fa-star',
    iconColor: '#F59E0B',
    theme: 'Academic Seal',
    title: 'Letter of Recommendation',
    sampleStudent: 'Sneha Murthy',
    sampleCourse: 'Advanced Python & Data Architecture',
    sampleText: 'is hereby formally recommended for advanced academic and career pursuits in',
    sampleSubtext: 'ranking among the top 5% of student cohorts.',
    sampleDuration: 'Academic Cohort: Nov 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Academic Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Lead Research Faculty'
  },
  {
    order: 6,
    templateName: 'Project / Capstone LOR',
    templateType: 'LOR',
    lastUpdated: 'Nov 05, 2026',
    status: 'Active',
    icon: 'fa-star',
    iconColor: '#F59E0B',
    theme: 'Capstone Distinction',
    title: 'Capstone Project Recommendation',
    sampleStudent: 'Arjun Das',
    sampleCourse: 'Enterprise AI & Machine Learning Pipeline',
    sampleText: 'has architected and executed the end-to-end Capstone Project in',
    sampleSubtext: 'exhibiting senior-grade system design capabilities.',
    sampleDuration: 'Delivered on: Nov 05, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director of Technology',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Chief Project Evaluator'
  },
  {
    order: 7,
    templateName: 'Data Science Certificate (Branded)',
    templateType: 'Certificate',
    lastUpdated: 'Nov 01, 2026',
    status: 'Active',
    icon: 'fa-graduation-cap',
    iconColor: '#2563EB',
    theme: 'Data Prestige',
    title: 'Specialized Certificate in Data Science',
    sampleStudent: 'Neha Kulkarni',
    sampleCourse: 'Data Science & Predictive Modeling',
    sampleText: 'has fulfilled all theoretical and practicum credentials in',
    sampleSubtext: 'with highest distinction and honors.',
    sampleDuration: 'Duration: 5 Months | Completed on: Nov 01, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Chief Data Mentor'
  },
  {
    order: 8,
    templateName: 'Digital Marketing Certificate',
    templateType: 'Certificate',
    lastUpdated: 'Oct 28, 2026',
    status: 'Draft',
    icon: 'fa-graduation-cap',
    iconColor: '#2563EB',
    theme: 'Creative Modern',
    title: 'Certificate of Digital Marketing Mastery',
    sampleStudent: 'Rohit Singh',
    sampleCourse: 'Digital Marketing & Growth Strategies',
    sampleText: 'has completed the foundational and advanced curriculum for',
    sampleSubtext: 'pending final capstone audit.',
    sampleDuration: 'Draft Edition | Oct 28, 2026',
    directorName: 'Rupesh Kumar',
    directorTitle: 'Director',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Creative Director'
  }
];

async function seedTemplates() {
  try {
    await connectDB();
    console.log('MongoDB connected for templates seeding...');

    await Template.deleteMany({});
    console.log('Cleared existing templates');

    const created = await Template.insertMany(templatesData);
    console.log(`Successfully seeded ${created.length} templates:`);

    created.forEach(t => {
      console.log(` - [#${t.order}] ${t.templateName} (${t.templateType}) - Updated: ${t.lastUpdated}, Status: ${t.status}`);
    });

    const certCount = created.filter(t => t.templateType === 'Certificate' && t.status === 'Active').length;
    const lorCount = created.filter(t => t.templateType === 'LOR').length;
    const internCount = created.filter(t => t.templateType === 'Internship').length;
    const expCount = created.filter(t => t.templateType === 'Experience').length;

    console.log(`\nTotals: All Templates: ${created.length}, Certificate: ${certCount}, LOR: ${lorCount}, Internship: ${internCount}, Experience: ${expCount}`);
    process.exit(0);
  } catch (err) {
    console.error('Seeding templates error:', err);
    process.exit(1);
  }
}

seedTemplates();
