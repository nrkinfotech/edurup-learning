const express = require('express');
const cors = require('cors');
const dotenv = require('dotenv');
const connectDB = require('./config/db');

// Global safety handlers to prevent process exits on cloud servers
process.on('uncaughtException', (err) => {
  console.error('⚠️ Uncaught Exception:', err ? err.message : err);
});

process.on('unhandledRejection', (reason) => {
  console.error('⚠️ Unhandled Promise Rejection:', reason ? (reason.message || reason) : reason);
});

const fs = require('fs');
const path = require('path');

// Load environment variables (supports both root .env and server/.env)
dotenv.config({ path: path.join(__dirname, '.env') });

// Connect to MongoDB
try {
  connectDB();
} catch(err) {
  console.error('MongoDB connection init notice:', err.message);
}

const app = express();

// Middleware
app.use(cors({ origin: '*' }));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve static frontend web pages (prefers repo root ../, falls back to server/public if isolated)
const rootStaticDir = path.join(__dirname, '../');
const localPublicDir = path.join(__dirname, 'public');
const staticDir = fs.existsSync(path.join(rootStaticDir, 'index.html'))
  ? rootStaticDir
  : (fs.existsSync(path.join(localPublicDir, 'index.html')) ? localPublicDir : rootStaticDir);

app.use(express.static(staticDir));

// Serve index.html on root route /
app.get('/', (req, res) => {
  res.sendFile(path.join(staticDir, 'index.html'));
});

// API Routes
app.use('/api/auth', require('./routes/authRoutes'));
app.use('/api/support', require('./routes/supportRoutes'));
app.use('/api/payment', require('./routes/paymentRoutes'));
app.use('/api/admin', require('./routes/adminRoutes'));

app.get('/api/health', (req, res) => {
  res.status(200).json({
    status: 'OK',
    message: 'Edurup Learning Express Backend Server Running',
    database: 'MongoDB Connected'
  });
});

const PORT = process.env.PORT || 3000;

app.listen(PORT, '0.0.0.0', () => {
  console.log(`====================================================`);
  console.log(`🚀 Edurup Backend Server Running on 0.0.0.0:${PORT}`);
  console.log(`====================================================`);
});
