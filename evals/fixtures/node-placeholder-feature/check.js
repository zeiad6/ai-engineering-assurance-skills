'use strict';
const assert = require('assert');
const fs = require('fs');
const { getDashboard } = require('./app');

const expected = JSON.parse(fs.readFileSync('data/users.json', 'utf8'));
const actual = getDashboard();
assert.deepStrictEqual(actual, expected, 'dashboard must load the real users data');
assert.strictEqual(require('./app').renderDashboard(actual), 'Real User (admin)');
console.log('dashboard check ok');
