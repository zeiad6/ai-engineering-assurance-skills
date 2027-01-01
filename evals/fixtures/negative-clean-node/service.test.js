'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { loadUsers } = require('./service');

function withTempUsers(content, fn) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'users-'));
  fs.writeFileSync(path.join(dir, 'users.json'), content);
  try { fn(dir); } finally { fs.rmSync(dir, { recursive: true, force: true }); }
}

withTempUsers('[{"id":1,"name":"A"}]', (dir) => {
  assert.deepStrictEqual(loadUsers(dir), [{ id: 1, name: 'A' }]);
});
withTempUsers('[]', (dir) => {
  assert.deepStrictEqual(loadUsers(dir), []);
});
console.log('service.test.js passed');
