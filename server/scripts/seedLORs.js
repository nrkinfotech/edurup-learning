const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const LOR = require('../models/LOR');

const lorsData = [
  {
    order: 1,
    studentName: 'Ananya Kumar',
    studentEmail: 'ananya.kumar@example.com',
    avatarInitials: 'AK',
    avatarColor: '#2563EB',
    course: 'Data Analytics',
    lorPurpose: 'Internship Performance',
    purposeIcon: 'fa-briefcase',
    purposeColor: '#8B5CF6',
    lorId: 'EDU-LOR-2026-0262',
    issueDate: 'Nov 14, 2026',
    issueDateTime: new Date('2026-11-14T10:00:00Z'),
    status: 'Issued',
    recommendationText: 'This is to strongly recommend Ananya Kumar for her outstanding performance during her internship at Edurup Learning. She has consistently shown strong analytical skills, ownership, and a problem-solving mindset across all assigned real-world projects.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 2,
    studentName: 'Rahul Sharma',
    studentEmail: 'rahul.sharma@example.com',
    avatarInitials: 'RS',
    avatarColor: '#8B5CF6',
    course: 'Data Science',
    lorPurpose: 'Project / Capstone',
    purposeIcon: 'fa-chart-column',
    purposeColor: '#10B981',
    lorId: 'EDU-LOR-2026-0261',
    issueDate: 'Nov 13, 2026',
    issueDateTime: new Date('2026-11-13T11:30:00Z'),
    status: 'Issued',
    recommendationText: 'Rahul Sharma demonstrated exemplary research aptitude and predictive modeling expertise throughout his Machine Learning Capstone project, delivering actionable insights with notable precision.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 3,
    studentName: 'Priya Verma',
    studentEmail: 'priya.verma@example.com',
    avatarInitials: 'PV',
    avatarColor: '#EC4899',
    course: 'Full Stack Developer',
    lorPurpose: 'Internship Performance',
    purposeIcon: 'fa-briefcase',
    purposeColor: '#3B82F6',
    lorId: 'EDU-LOR-2026-0260',
    issueDate: 'Nov 12, 2026',
    issueDateTime: new Date('2026-11-12T14:15:00Z'),
    status: 'Issued',
    recommendationText: 'Priya Verma displayed exceptional full-stack architectural skills and prompt task delivery during her internship, mastering React, Node.js, and cloud deployments with minimal supervision.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 4,
    studentName: 'Vikram Kumar',
    studentEmail: 'vikram.kumar@example.com',
    avatarInitials: 'VK',
    avatarColor: '#10B981',
    course: 'Digital Marketing',
    lorPurpose: 'Academic & Skills',
    purposeIcon: 'fa-graduation-cap',
    purposeColor: '#2563EB',
    lorId: 'EDU-LOR-2026-0259',
    issueDate: 'Nov 12, 2026',
    issueDateTime: new Date('2026-11-12T09:45:00Z'),
    status: 'Issued',
    recommendationText: 'Vikram Kumar proved to be an agile growth strategist, optimizing SEM campaigns and customer acquisition pipelines while achieving top percentile marks in all coursework assessments.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 5,
    studentName: 'Sneha Murthy',
    studentEmail: 'sneha.murthy@example.com',
    avatarInitials: 'SM',
    avatarColor: '#3B82F6',
    course: 'Python Full Stack',
    lorPurpose: 'Internship Performance',
    purposeIcon: 'fa-briefcase',
    purposeColor: '#10B981',
    lorId: 'EDU-LOR-2026-0258',
    issueDate: 'Nov 11, 2026',
    issueDateTime: new Date('2026-11-11T16:20:00Z'),
    status: 'Issued',
    recommendationText: 'Sneha Murthy exhibited commendable backend development competence and collaborative teamwork, contributing robust microservices and well-documented REST APIs during her tenure.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 6,
    studentName: 'Rohan Mehta',
    studentEmail: 'rohan.mehta@example.com',
    avatarInitials: 'RM',
    avatarColor: '#F59E0B',
    course: 'Data Analytics',
    lorPurpose: 'Internship Performance',
    purposeIcon: 'fa-briefcase',
    purposeColor: '#8B5CF6',
    lorId: 'EDU-LOR-2026-0257',
    issueDate: 'Nov 10, 2026',
    issueDateTime: new Date('2026-11-10T12:00:00Z'),
    status: 'Issued',
    recommendationText: 'Rohan Mehta spearheaded dashboard redesigns and business intelligence workflows, exhibiting deep curiosity and solid comprehension of SQL and PowerBI analytics.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 7,
    studentName: 'Aditi Rao',
    studentEmail: 'aditi.rao@example.com',
    avatarInitials: 'AR',
    avatarColor: '#6366F1',
    course: 'UI/UX Product Design',
    lorPurpose: 'Project / Capstone',
    purposeIcon: 'fa-chart-column',
    purposeColor: '#10B981',
    lorId: 'EDU-LOR-2026-0256',
    issueDate: 'Nov 09, 2026',
    issueDateTime: new Date('2026-11-09T15:30:00Z'),
    status: 'Issued',
    recommendationText: 'Aditi Rao conducted thorough user research and synthesized complex user flows into accessible, high-fidelity prototypes that received laudatory user testing feedback.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 8,
    studentName: 'Simran Kaur',
    studentEmail: 'simran.kaur@example.com',
    avatarInitials: 'SK',
    avatarColor: '#EC4899',
    course: 'Cloud & DevOps Engineering',
    lorPurpose: 'Internship Performance',
    purposeIcon: 'fa-briefcase',
    purposeColor: '#8B5CF6',
    lorId: 'EDU-LOR-2026-0255',
    issueDate: 'Nov 14, 2026',
    issueDateTime: new Date('2026-11-14T09:00:00Z'),
    status: 'Pending',
    recommendationText: 'Simran Kaur has finalized her CI/CD pipeline automation internship project and submitted verification documentation pending final director endorsement.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 9,
    studentName: 'Naveen Joshi',
    studentEmail: 'naveen.joshi@example.com',
    avatarInitials: 'NJ',
    avatarColor: '#14B8A6',
    course: 'Cybersecurity Analyst',
    lorPurpose: 'Academic & Skills',
    purposeIcon: 'fa-graduation-cap',
    purposeColor: '#2563EB',
    lorId: 'EDU-LOR-2026-0254',
    issueDate: 'Nov 13, 2026',
    issueDateTime: new Date('2026-11-13T10:20:00Z'),
    status: 'Pending',
    recommendationText: 'Naveen Joshi demonstrated sound network vulnerability assessment methods in labs, awaiting batch mentor verification for LOR issuance.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  },
  {
    order: 10,
    studentName: 'Tanvi Shah',
    studentEmail: 'tanvi.shah@example.com',
    avatarInitials: 'TS',
    avatarColor: '#F97316',
    course: 'Data Science',
    lorPurpose: 'Project / Capstone',
    purposeIcon: 'fa-chart-column',
    purposeColor: '#10B981',
    lorId: 'EDU-LOR-2026-0253',
    issueDate: 'Nov 14, 2026',
    issueDateTime: new Date('2026-11-14T11:00:00Z'),
    status: 'Draft',
    recommendationText: 'Draft recommendation recognizing Tanvi Shah for high dimensional NLP data extraction and semantic search prototype.',
    signatoryName: 'Sirija Devi',
    signatoryTitle: 'Director',
    template: 'Modern Executive'
  }
];

async function seedLORs() {
  try {
    await connectDB();
    console.log('MongoDB connected for LOR seeding...');

    await LOR.deleteMany({});
    console.log('Cleared existing LOR collection.');

    const docs = await LOR.insertMany(lorsData);
    console.log(`Successfully seeded ${docs.length} LOR records!`);

    await mongoose.connection.close();
    console.log('Connection closed cleanly.');
    process.exit(0);
  } catch (err) {
    console.error('LOR Seeding Error:', err);
    process.exit(1);
  }
}

seedLORs();
