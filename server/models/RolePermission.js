const mongoose = require('mongoose');

const ModulePermSchema = new mongoose.Schema({
  module: { type: String, required: true },
  view: { type: Boolean, default: false },
  create: { type: Boolean, default: false },
  edit: { type: Boolean, default: false },
  delete: { type: Boolean, default: false },
  approve: { type: Boolean, default: false },
  export: { type: Boolean, default: false }
}, { _id: false });

const RolePermissionSchema = new mongoose.Schema({
  order: { type: Number, default: 1 },
  key: { type: String, required: true, unique: true },
  name: { type: String, required: true },
  description: { type: String, default: '' },
  usersCount: { type: Number, default: 0 },
  assignedUsers: { type: [String], default: [] },
  status: { type: String, enum: ['Active', 'Inactive'], default: 'Active' },
  icon: { type: String, default: 'fa-user-shield' },
  iconBg: { type: String, default: '#EFF6FF' },
  iconColor: { type: String, default: '#2563EB' },
  modulePermissions: [ModulePermSchema]
}, { timestamps: true });

module.exports = mongoose.model('RolePermission', RolePermissionSchema);
