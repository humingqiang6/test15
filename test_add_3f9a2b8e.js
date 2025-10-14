const { add } = require('./utils.js');

const assert = require('assert');

describe('add function', function() {
  it('should add two numbers correctly', function() {
    assert.strictEqual(add(1, 2), 3);
    assert.strictEqual(add(-1, 1), 0);
    assert.strictEqual(add(0, 0), 0);
  });
});