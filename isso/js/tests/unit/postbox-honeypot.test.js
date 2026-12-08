/**
 * @jest-environment jsdom
 */

/* Keep the above exactly as-is!
 * https://jestjs.io/docs/configuration#testenvironment-string
 * https://jestjs.io/docs/configuration#testenvironmentoptions-object
 */

"use strict";

beforeEach(() => {
  jest.resetModules();
  document.body.innerHTML = '';
});

test('Honeypot field rendered when honeypot-field is set', () => {
  document.body.innerHTML =
    '<div id="isso-thread"></div>' +
    '<script src="http://isso.api/js/embed.min.js" data-isso="/"></script>';

  const isso = require("app/isso");
  const $ = require("app/dom");

  const config = Object.assign({}, require("app/config"), {'honeypot-field': 'company'});

  const i18n = require("app/i18n");
  const svg = require("app/svg");
  const template = require("app/template");

  template.set("conf", config);
  template.set("i18n", i18n.translate);
  template.set("pluralize", i18n.pluralize);
  template.set("svg", svg);

  const isso_thread = $('#isso-thread');
  isso_thread.append('<div id="isso-root"></div>');
  isso_thread.append(new isso.Postbox(null));

  const hp = document.querySelector("input[name=company]");
  expect(hp).not.toBeNull();
  // must not be type=hidden: naive bots fill those too, defeating the trap
  expect(hp.getAttribute("type")).toBe("text");
  expect(hp.classList.contains("isso-hp")).toBe(true);
});

test('Honeypot field absent when honeypot-field is empty', () => {
  document.body.innerHTML =
    '<div id="isso-thread"></div>' +
    '<script src="http://isso.api/js/embed.min.js" data-isso="/"></script>';

  const isso = require("app/isso");
  const $ = require("app/dom");

  const config = Object.assign({}, require("app/config"), {'honeypot-field': ''});

  const i18n = require("app/i18n");
  const svg = require("app/svg");
  const template = require("app/template");

  template.set("conf", config);
  template.set("i18n", i18n.translate);
  template.set("pluralize", i18n.pluralize);
  template.set("svg", svg);

  const isso_thread = $('#isso-thread');
  isso_thread.append('<div id="isso-root"></div>');
  isso_thread.append(new isso.Postbox(null));

  expect(document.querySelector("input[name=company]")).toBeNull();
});
