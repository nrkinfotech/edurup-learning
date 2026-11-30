const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const VerificationRecord = require('../models/VerificationRecord');

const recordsData = [
  {
    order: 1,
    verificationId: 'EDU-CC-2026-0891',
    documentType: 'Course Certificate',
    typeIcon: 'fa-graduation-cap',
    typeColor: '#2563EB',
    studentName: 'Ananya Kumar',
    studentId: 'EDU-ST-1024',
    course: 'Data Analytics',
    duration: '4 Months',
    completionDate: 'Nov 14, 2026',
    issueDate: 'Nov 14, 2026',
    status: 'Valid',
    verifiedOn: 'Nov 23, 2026',
    verifiedOnDateTime: new Date('2026-11-23T10:30:00Z'),
    directorName: 'Rupesh Kumar',
    signatoryName: 'Sirija Devi'
  },
  {
    order: 2,
    verificationId: 'EDU-IC-2026-0312',
    documentType: 'Internship Certificate',
    typeIcon: 'fa-briefcase',
    typeColor: '#10B981',
    studentName: 'Rahul Sharma',
    studentId: 'EDU-ST-1019',
    course: 'Data Science',
    duration: '3 Months',
    completionDate: 'Nov 13, 2026',
    issueDate: 'Nov 13, 2026',
    status: 'Valid',
    verifiedOn: 'Nov 22, 2026',
    verifiedOnDateTime: new Date('2026-11-22T14:15:00Z'),
    directorName: 'Rupesh Kumar',
    signatoryName: 'Sirija Devi'
  },
  {
    order: 3,
    verificationId: 'EDU-LOR-2026-0261',
    documentType: 'LOR',
    typeIcon: 'fa-star',
    typeColor: '#8B5CF6',
    studentName: 'Priya Verma',
    studentId: 'EDU-ST-1033',
    course: 'Full Stack Developer',
    duration: '6 Months',
    completionDate: 'Nov 12, 2026',
    issueDate: 'Nov 12, 2026',
    status: 'Valid',
    verifiedOn: 'Nov 22, 2026',
    verifiedOnDateTime: new Date('2026-11-22T09:40:00Z'),
    directorName: 'Rupesh Kumar',
    signatoryName: 'Sirija Devi'
  },
  {
    order: 4,
    verificationId: 'EDU-EL-2026-0118',
    documentType: 'Experience Letter',
    typeIcon: 'fa-file-lines',
    typeColor: '#F59E0B',
    studentName: 'Vikram Kumar',
    studentId: 'EDU-ST-1011',
    course: 'Digital Marketing',
    duration: '4 Months',
    completionDate: 'Nov 12, 2026',
    issueDate: 'Nov 12, 2026',
    status: 'Valid',
    verifiedOn: 'Nov 21, 2026',
    verifiedOnDateTime: new Date('2026-11-21T16:20:00Z'),
    directorName: 'Rupesh Kumar',
    signatoryName: 'Sirija Devi'
  },
  {
    order: 5,
    verificationId: 'EDU-CC-2026-0890',
    documentType: 'Course Certificate',
    typeIcon: 'fa-graduation-cap',
    typeColor: '#2563EB',
    studentName: 'Sneha Murthy',
    studentId: 'EDU-ST-1045',
    course: 'Python Full Stack',
    duration: '5 Months',
    completionDate: 'Nov 11, 2026',
    issueDate: 'Nov 11, 2026',
    status: 'Valid',
    verifiedOn: 'Nov 21, 2026',
    verifiedOnDateTime: new Date('2026-11-21T11:05:00Z'),
    directorName: 'Rupesh Kumar',
    signatoryName: 'Sirija Devi'
  }
];

async function seedVerificationRecords() {
  try {
    await connectDB();
    console.log('MongoDB connected for Verification Records seeding...');

    await VerificationRecord.deleteMany({});
    console.log('Cleared existing VerificationRecord collection.');

    const docs = await VerificationRecord.insertMany(recordsData);
    console.log(`Successfully seeded ${docs.length} Verification Records!`);

    await mongoose.connection.close();
    console.log('Connection closed cleanly.');
    process.exit(0);
  } catch (err) {
    console.error('Verification Records Seeding Error:', err);
    process.exit(1);
  }
}

seedVerificationRecords();
