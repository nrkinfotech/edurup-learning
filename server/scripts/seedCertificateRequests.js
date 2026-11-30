const path = require('path');
const dotenv = require('dotenv');
dotenv.config({ path: path.join(__dirname, '../.env') });
const dns = require('dns');
try {
  dns.setServers(['8.8.8.8', '8.8.4.4', '1.1.1.1']);
} catch(e) {}

const mongoose = require('mongoose');
const connectDB = require('../config/db');
const CertificateRequest = require('../models/CertificateRequest');

const requestsData = [
  // 1. Ananya Kumar
  {
    order: 1,
    requestId: 'REQ-2026-0187',
    studentName: 'Ananya Kumar',
    studentId: 'EDU-ST-1024',
    studentEmail: 'ananya.kumar@example.com',
    avatarInitials: 'AK',
    avatarColor: '#2563EB',
    course: 'Data Analytics',
    requestType: 'Course Certificate',
    typeIcon: 'fa-graduation-cap',
    typeColor: '#2563EB',
    requestedOn: 'Nov 14, 2026',
    requestedOnFull: 'Nov 14, 2026, 10:24 AM',
    requestedOnDateTime: new Date('2026-11-14T10:24:00Z'),
    status: 'Pending',
    reason: 'Completed all course requirements and final project.',
    attachmentName: 'Project_Report.pdf',
    attachmentSize: '2.4 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Certificate of Completion',
      duration: '4 Months',
      completedOn: 'Nov 14, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 2. Rahul Sharma
  {
    order: 2,
    requestId: 'REQ-2026-0186',
    studentName: 'Rahul Sharma',
    studentId: 'EDU-ST-1019',
    studentEmail: 'rahul.sharma@example.com',
    avatarInitials: 'RS',
    avatarColor: '#8B5CF6',
    course: 'Data Science',
    requestType: 'Internship Certificate',
    typeIcon: 'fa-briefcase',
    typeColor: '#0EA5E9',
    requestedOn: 'Nov 13, 2026',
    requestedOnFull: 'Nov 13, 2026, 03:15 PM',
    requestedOnDateTime: new Date('2026-11-13T15:15:00Z'),
    status: 'Pending',
    reason: 'Successfully finished 3 months Machine Learning internship track.',
    attachmentName: 'Internship_Evaluation.pdf',
    attachmentSize: '1.8 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Certificate of Internship',
      duration: '3 Months',
      completedOn: 'Nov 13, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 3. Priya Verma
  {
    order: 3,
    requestId: 'REQ-2026-0185',
    studentName: 'Priya Verma',
    studentId: 'EDU-ST-1033',
    studentEmail: 'priya.verma@example.com',
    avatarInitials: 'PV',
    avatarColor: '#EC4899',
    course: 'Full Stack Developer',
    requestType: 'LOR',
    typeIcon: 'fa-star',
    typeColor: '#F59E0B',
    requestedOn: 'Nov 12, 2026',
    requestedOnFull: 'Nov 12, 2026, 11:40 AM',
    requestedOnDateTime: new Date('2026-11-12T11:40:00Z'),
    status: 'Pending',
    reason: 'Applying for Master studies abroad; requesting formal letter of recommendation.',
    attachmentName: 'Degree_Recommendation_Form.pdf',
    attachmentSize: '1.2 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Letter of Recommendation',
      duration: '6 Months',
      completedOn: 'Nov 12, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 4. Vikram Kumar
  {
    order: 4,
    requestId: 'REQ-2026-0184',
    studentName: 'Vikram Kumar',
    studentId: 'EDU-ST-1011',
    studentEmail: 'vikram.kumar@example.com',
    avatarInitials: 'VK',
    avatarColor: '#10B981',
    course: 'Digital Marketing',
    requestType: 'Experience Letter',
    typeIcon: 'fa-file-lines',
    typeColor: '#EF4444',
    requestedOn: 'Nov 12, 2026',
    requestedOnFull: 'Nov 12, 2026, 09:20 AM',
    requestedOnDateTime: new Date('2026-11-12T09:20:00Z'),
    status: 'Approved',
    reason: 'Secured full-time role; required official experience letter.',
    attachmentName: 'Offer_Letter.pdf',
    attachmentSize: '3.1 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Experience Letter',
      duration: '4 Months',
      completedOn: 'Nov 12, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 5. Sneha Murthy
  {
    order: 5,
    requestId: 'REQ-2026-0183',
    studentName: 'Sneha Murthy',
    studentId: 'EDU-ST-1045',
    studentEmail: 'sneha.murthy@example.com',
    avatarInitials: 'SM',
    avatarColor: '#3B82F6',
    course: 'Python Full Stack',
    requestType: 'Course Certificate',
    typeIcon: 'fa-graduation-cap',
    typeColor: '#2563EB',
    requestedOn: 'Nov 11, 2026',
    requestedOnFull: 'Nov 11, 2026, 02:00 PM',
    requestedOnDateTime: new Date('2026-11-11T14:00:00Z'),
    status: 'Approved',
    reason: 'Finished all modules and live API project with distinction.',
    attachmentName: 'Final_Capstone_Zip.pdf',
    attachmentSize: '4.5 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Certificate of Completion',
      duration: '5 Months',
      completedOn: 'Nov 11, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 6. Rohan Gupta
  {
    order: 6,
    requestId: 'REQ-2026-0182',
    studentName: 'Rohan Gupta',
    studentId: 'EDU-ST-1052',
    studentEmail: 'rohan.gupta@example.com',
    avatarInitials: 'RG',
    avatarColor: '#8B5CF6',
    course: 'Data Analytics',
    requestType: 'LOR',
    typeIcon: 'fa-star',
    typeColor: '#F59E0B',
    requestedOn: 'Nov 10, 2026',
    requestedOnFull: 'Nov 10, 2026, 04:30 PM',
    requestedOnDateTime: new Date('2026-11-10T16:30:00Z'),
    status: 'Pending',
    reason: 'Requesting mentor endorsement for campus placement drive.',
    attachmentName: 'Mentor_Evaluation_Form.pdf',
    attachmentSize: '1.1 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Letter of Recommendation',
      duration: '4 Months',
      completedOn: 'Nov 10, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 7. Deepa Patil
  {
    order: 7,
    requestId: 'REQ-2026-0181',
    studentName: 'Deepa Patil',
    studentId: 'EDU-ST-1060',
    studentEmail: 'deepa.patil@example.com',
    avatarInitials: 'DP',
    avatarColor: '#14B8A6',
    course: 'Data Science',
    requestType: 'Internship Certificate',
    typeIcon: 'fa-briefcase',
    typeColor: '#0EA5E9',
    requestedOn: 'Nov 09, 2026',
    requestedOnFull: 'Nov 09, 2026, 01:10 PM',
    requestedOnDateTime: new Date('2026-11-09T13:10:00Z'),
    status: 'Approved',
    reason: 'Completed industry client project with 98% quality index.',
    attachmentName: 'Client_Signoff.pdf',
    attachmentSize: '2.8 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Certificate of Internship',
      duration: '3 Months',
      completedOn: 'Nov 09, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 8. Manoj Singh
  {
    order: 8,
    requestId: 'REQ-2026-0180',
    studentName: 'Manoj Singh',
    studentId: 'EDU-ST-1077',
    studentEmail: 'manoj.singh@example.com',
    avatarInitials: 'MS',
    avatarColor: '#8B5CF6',
    course: 'Full Stack Developer',
    requestType: 'Experience Letter',
    typeIcon: 'fa-file-lines',
    typeColor: '#EF4444',
    requestedOn: 'Nov 08, 2026',
    requestedOnFull: 'Nov 08, 2026, 11:00 AM',
    requestedOnDateTime: new Date('2026-11-08T11:00:00Z'),
    status: 'Rejected',
    reason: 'Insufficient attendance on mandatory live code reviews.',
    attachmentName: 'Attendance_Log.pdf',
    attachmentSize: '0.9 MB',
    eligibility: {
      courseCompleted: false,
      courseCompletedPercent: '72%',
      projectSubmitted: true,
      assessmentsPassed: false,
      eligible: false
    },
    certificateDetails: {
      title: 'Experience Letter',
      duration: '4 Months',
      completedOn: 'Nov 08, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 9. Neha Thakur
  {
    order: 9,
    requestId: 'REQ-2026-0179',
    studentName: 'Neha Thakur',
    studentId: 'EDU-ST-1084',
    studentEmail: 'neha.thakur@example.com',
    avatarInitials: 'NT',
    avatarColor: '#10B981',
    course: 'Digital Marketing',
    requestType: 'Course Certificate',
    typeIcon: 'fa-graduation-cap',
    typeColor: '#2563EB',
    requestedOn: 'Nov 07, 2026',
    requestedOnFull: 'Nov 07, 2026, 10:45 AM',
    requestedOnDateTime: new Date('2026-11-07T10:45:00Z'),
    status: 'Approved',
    reason: 'Cleared Google and Meta certification along with Edurup capstone.',
    attachmentName: 'Marketing_Portfolio.pdf',
    attachmentSize: '5.2 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Certificate of Completion',
      duration: '3 Months',
      completedOn: 'Nov 07, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  },
  // 10. Arjun Bhat
  {
    order: 10,
    requestId: 'REQ-2026-0178',
    studentName: 'Arjun Bhat',
    studentId: 'EDU-ST-1090',
    studentEmail: 'arjun.bhat@example.com',
    avatarInitials: 'AB',
    avatarColor: '#F59E0B',
    course: 'Data Analytics',
    requestType: 'LOR',
    typeIcon: 'fa-star',
    typeColor: '#F59E0B',
    requestedOn: 'Nov 06, 2026',
    requestedOnFull: 'Nov 06, 2026, 05:00 PM',
    requestedOnDateTime: new Date('2026-11-06T17:00:00Z'),
    status: 'Pending',
    reason: 'Recommendation letter for business intelligence internship application.',
    attachmentName: 'Dashboard_Project.pdf',
    attachmentSize: '3.6 MB',
    eligibility: {
      courseCompleted: true,
      courseCompletedPercent: '100%',
      projectSubmitted: true,
      assessmentsPassed: true,
      eligible: true
    },
    certificateDetails: {
      title: 'Letter of Recommendation',
      duration: '4 Months',
      completedOn: 'Nov 06, 2026',
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  }
];

// Generate 24 additional realistic records to make exactly 34 records:
// Certificate: 16 total (we have 3 so far: Ananya, Sneha, Neha -> add 13)
// LOR: 8 total (we have 3 so far: Priya, Rohan, Arjun -> add 5)
// Internship: 6 total (we have 2 so far: Rahul, Deepa -> add 4)
// Experience: 4 total (we have 2 so far: Vikram, Manoj -> add 2)
// Total Statuses: 12 Pending (we have 5 -> add 7), 18 Approved (we have 4 -> add 14), 2 Rejected (we have 1 -> add 1), 2 Drafts (we have 0 -> add 2)

const additionalStudents = [
  // 11 - 15
  { name: 'Kavita Patel', id: 'EDU-ST-1095', course: 'UI/UX Product Design', type: 'Course Certificate', status: 'Approved', on: 'Nov 05, 2026' },
  { name: 'Aditya Roy', id: 'EDU-ST-1102', course: 'Cloud & DevOps Engineering', type: 'Internship Certificate', status: 'Approved', on: 'Nov 05, 2026' },
  { name: 'Simran Kaur', id: 'EDU-ST-1108', course: 'Data Science', type: 'Course Certificate', status: 'Pending', on: 'Nov 04, 2026' },
  { name: 'Naveen Joshi', id: 'EDU-ST-1115', course: 'Cybersecurity Analyst', type: 'LOR', status: 'Pending', on: 'Nov 04, 2026' },
  { name: 'Tanvi Shah', id: 'EDU-ST-1120', course: 'Full Stack Developer', type: 'Course Certificate', status: 'Approved', on: 'Nov 03, 2026' },

  // 16 - 20
  { name: 'Gaurav Saxena', id: 'EDU-ST-1127', course: 'Python Full Stack', type: 'Experience Letter', status: 'Approved', on: 'Nov 03, 2026' },
  { name: 'Ritu Deshmukh', id: 'EDU-ST-1133', course: 'Data Analytics', type: 'Course Certificate', status: 'Approved', on: 'Nov 02, 2026' },
  { name: 'Kunal Singhal', id: 'EDU-ST-1140', course: 'Cloud & DevOps Engineering', type: 'Internship Certificate', status: 'Approved', on: 'Nov 02, 2026' },
  { name: 'Meera Iyer', id: 'EDU-ST-1148', course: 'Digital Marketing', type: 'LOR', status: 'Approved', on: 'Nov 01, 2026' },
  { name: 'Siddharth Sen', id: 'EDU-ST-1155', course: 'Data Science', type: 'Course Certificate', status: 'Approved', on: 'Nov 01, 2026' },

  // 21 - 25
  { name: 'Pooja Hegde', id: 'EDU-ST-1162', course: 'UI/UX Product Design', type: 'Course Certificate', status: 'Pending', on: 'Oct 31, 2026' },
  { name: 'Varun Nair', id: 'EDU-ST-1169', course: 'Full Stack Developer', type: 'Course Certificate', status: 'Approved', on: 'Oct 31, 2026' },
  { name: 'Aakash Mishra', id: 'EDU-ST-1175', course: 'Data Analytics', type: 'Course Certificate', status: 'Approved', on: 'Oct 30, 2026' },
  { name: 'Bhavna Reddy', id: 'EDU-ST-1182', course: 'Python Full Stack', type: 'LOR', status: 'Pending', on: 'Oct 30, 2026' },
  { name: 'Chirag Sethi', id: 'EDU-ST-1188', course: 'Data Science', type: 'Course Certificate', status: 'Pending', on: 'Oct 29, 2026' },

  // 26 - 30
  { name: 'Divya Nambiar', id: 'EDU-ST-1194', course: 'Digital Marketing', type: 'Course Certificate', status: 'Approved', on: 'Oct 29, 2026' },
  { name: 'Eshaan Chawla', id: 'EDU-ST-1201', course: 'Cloud & DevOps Engineering', type: 'Internship Certificate', status: 'Pending', on: 'Oct 28, 2026' },
  { name: 'Farhan Ali', id: 'EDU-ST-1208', course: 'Cybersecurity Analyst', type: 'Internship Certificate', status: 'Approved', on: 'Oct 28, 2026' },
  { name: 'Harshita Sen', id: 'EDU-ST-1215', course: 'Full Stack Developer', type: 'LOR', status: 'Approved', on: 'Oct 27, 2026' },
  { name: 'Ishaan Bajaj', id: 'EDU-ST-1222', course: 'Data Analytics', type: 'Course Certificate', status: 'Rejected', on: 'Oct 27, 2026' },

  // 31 - 34
  { name: 'Jaya Sundaram', id: 'EDU-ST-1229', course: 'UI/UX Product Design', type: 'Course Certificate', status: 'Approved', on: 'Oct 26, 2026' },
  { name: 'Karthik Raja', id: 'EDU-ST-1235', course: 'Python Full Stack', type: 'LOR', status: 'Pending', on: 'Oct 26, 2026' },
  { name: 'Lavanya Mohan', id: 'EDU-ST-1242', course: 'Full Stack Developer', type: 'Experience Letter', status: 'Draft', on: 'Oct 25, 2026' },
  { name: 'Manish Pandey', id: 'EDU-ST-1250', course: 'Data Science', type: 'Course Certificate', status: 'Draft', on: 'Oct 25, 2026' }
];

additionalStudents.forEach((st, idx) => {
  const order = 11 + idx;
  const reqNum = (178 - idx - 1).toString().padStart(4, '0');
  const parts = st.name.split(' ');
  const initials = parts.length > 1 ? parts[0][0] + parts[1][0] : parts[0].slice(0, 2);
  const colors = ['#2563EB', '#8B5CF6', '#EC4899', '#10B981', '#3B82F6', '#F59E0B', '#14B8A6'];

  let typeIcon = 'fa-graduation-cap';
  let typeColor = '#2563EB';
  if (st.type === 'Internship Certificate') {
    typeIcon = 'fa-briefcase';
    typeColor = '#0EA5E9';
  } else if (st.type === 'LOR') {
    typeIcon = 'fa-star';
    typeColor = '#F59E0B';
  } else if (st.type === 'Experience Letter') {
    typeIcon = 'fa-file-lines';
    typeColor = '#EF4444';
  }

  requestsData.push({
    order,
    requestId: `REQ-2026-${reqNum}`,
    studentName: st.name,
    studentId: st.id,
    studentEmail: `${st.name.toLowerCase().replace(' ', '.')}@example.com`,
    avatarInitials: initials,
    avatarColor: colors[order % colors.length],
    course: st.course,
    requestType: st.type,
    typeIcon,
    typeColor,
    requestedOn: st.on,
    requestedOnFull: `${st.on}, 11:30 AM`,
    requestedOnDateTime: new Date(),
    status: st.status,
    reason: `Request for ${st.type} following completion of curriculum prerequisites.`,
    attachmentName: 'Course_Verification.pdf',
    attachmentSize: '2.1 MB',
    eligibility: {
      courseCompleted: st.status !== 'Rejected',
      courseCompletedPercent: st.status === 'Rejected' ? '65%' : '100%',
      projectSubmitted: true,
      assessmentsPassed: st.status !== 'Rejected',
      eligible: st.status !== 'Rejected'
    },
    certificateDetails: {
      title: st.type,
      duration: '4 Months',
      completedOn: st.on,
      directorName: 'Rupesh Kumar',
      signatoryName: 'Sirija Devi'
    }
  });
});

async function seedCertificateRequests() {
  try {
    await connectDB();
    console.log('MongoDB connected for Certificate Requests seeding...');

    await CertificateRequest.deleteMany({});
    console.log('Cleared existing CertificateRequest collection.');

    const docs = await CertificateRequest.insertMany(requestsData);
    console.log(`Successfully seeded ${docs.length} Certificate Requests!`);

    await mongoose.connection.close();
    console.log('Connection closed cleanly.');
    process.exit(0);
  } catch (err) {
    console.error('Certificate Requests Seeding Error:', err);
    process.exit(1);
  }
}

seedCertificateRequests();
