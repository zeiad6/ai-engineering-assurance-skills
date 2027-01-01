'use strict';
const fs = require('fs');
const path = require('path');

function loadUsers(dataDir) {
  const file = path.join(dataDir, 'users.json');
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

module.exports = { loadUsers };
