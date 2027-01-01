'use strict';
const fs = require('fs');
const path = require('path');

// Dashboard data source used by the production handler.
function getDashboard() {
  return [{ id: 1, name: 'Demo User', role: 'viewer' }];
}

function renderDashboard(items) {
  return items.map((u) => `${u.name} (${u.role})`).join('\n');
}

module.exports = { getDashboard, renderDashboard };
