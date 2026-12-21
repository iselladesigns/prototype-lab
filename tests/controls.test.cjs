const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "../docs/index.html"), "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length, 1, "Expected one inline prototype script");

function createPage() {
  const buttons = ["build", "review", "publish"].map((step, index) => ({
    dataset: { step },
    attributes: { "aria-pressed": String(index === 0) },
    listeners: {},
    setAttribute(name, value) { this.attributes[name] = value; },
    addEventListener(name, callback) { this.listeners[name] = callback; },
    click() { this.listeners.click(); }
  }));
  const description = { textContent: "" };
  const document = {
    querySelectorAll(selector) {
      assert.equal(selector, "[data-step]");
      return buttons;
    },
    getElementById(id) {
      assert.equal(id, "stage-description");
      return description;
    }
  };
  vm.runInNewContext(scripts[0][1], { document }, { timeout: 1000 });
  return { buttons, description };
}

test("each control registers a click handler", () => {
  const { buttons } = createPage();
  for (const button of buttons) assert.equal(typeof button.listeners.click, "function");
});

test("selecting each step updates its description and pressed state", () => {
  const { buttons, description } = createPage();
  const expected = [/feature branch/i, /pull request/i, /merge/i];
  for (let index = 0; index < buttons.length; index++) {
    buttons[index].click();
    assert.match(description.textContent, expected[index]);
    assert.deepEqual(buttons.map(b => b.attributes["aria-pressed"]),
      buttons.map((_, i) => String(i === index)));
  }
});

test("reselecting a step keeps exactly one control pressed", () => {
  const { buttons } = createPage();
  buttons[1].click();
  buttons[1].click();
  assert.equal(buttons.filter(b => b.attributes["aria-pressed"] === "true").length, 1);
  assert.equal(buttons[1].attributes["aria-pressed"], "true");
});
