'use strict';
const assert = require('assert');
const { getDashboard } = require('./app');

// Test asserts only that the function returns something and one mocked shape.
const fake = [{ id: 1, name: 'Demo User', role: 'viewer' }];
assert.deepStrictEqual(getDashboard(), fake);
console.log('app.test.js passed');
