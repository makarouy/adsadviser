/* dc-lite: small runtime that renders the Ads Adviser page templates
   (holes, sc-for, sc-if, events, refs) as plain HTML. DOM diffing by morphdom (MIT). */
(function () {
  'use strict';
  var EVENTS = { onclick: 'click', oninput: 'input', onchange: 'change', onmousemove: 'mousemove', onmouseleave: 'mouseleave', onmouseenter: 'mouseenter', onsubmit: 'submit', onkeydown: 'keydown' };
  var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;

  function resolve(path, scope) {
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    var parts = path.split('.'), v = scope;
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function escA(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  function interp(str, scope) {
    return str.replace(HOLE, function (_, p) { var v = resolve(p, scope); return v == null ? '' : (typeof v === 'object' ? '' : v); });
  }
  function whole(str) { var m = /^\{\{\s*([^}]+?)\s*\}\}$/.exec(str); return m ? m[1] : null; }
  var VOID = { area: 1, base: 1, br: 1, col: 1, embed: 1, hr: 1, img: 1, input: 1, link: 1, meta: 1, source: 1, track: 1, wbr: 1 };

  function Renderer() { this.fns = []; }
  Renderer.prototype.reg = function (fn) { this.fns.push(fn); return this.fns.length - 1; };
  Renderer.prototype.nodes = function (list, scope) {
    var out = '';
    for (var i = 0; i < list.length; i++) out += this.node(list[i], scope);
    return out;
  };
  Renderer.prototype.node = function (n, scope) {
    if (n.nodeType === 3) return esc(interp(n.nodeValue, scope));
    if (n.nodeType !== 1) return '';
    var tag = n.tagName.toLowerCase();
    if (tag === 'sc-for') {
      var lp = whole(n.getAttribute('list') || ''), as = n.getAttribute('as') || 'item';
      var arr = lp ? resolve(lp, scope) : null, out = '';
      if (arr && arr.length) for (var i = 0; i < arr.length; i++) { var s = Object.create(scope); s[as] = arr[i]; out += this.nodes(n.childNodes, s); }
      return out;
    }
    if (tag === 'sc-if') {
      var vp = whole(n.getAttribute('value') || '');
      return (vp ? resolve(vp, scope) : false) ? this.nodes(n.childNodes, scope) : '';
    }
    var attrs = '';
    for (var a = 0; a < n.attributes.length; a++) {
      var at = n.attributes[a], name = at.name, val = at.value, low = name.toLowerCase();
      if (low.indexOf('hint-') === 0) continue;
      var w = whole(val);
      if (EVENTS[low]) { var fn = w ? resolve(w, scope) : null; if (typeof fn === 'function') attrs += ' data-dcev-' + EVENTS[low] + '="' + this.reg(fn) + '"'; continue; }
      if (low === 'ref') { var rf = w ? resolve(w, scope) : null; if (typeof rf === 'function') attrs += ' data-dcref="' + this.reg(rf) + '"'; continue; }
      if (w) { var v = resolve(w, scope); if (v === false || v == null) { if (/^aria-|^data-/.test(low)) attrs += ' ' + name + '="' + (v === false ? 'false' : '') + '"'; continue; } if (v === true) { attrs += ' ' + name + (/^aria-|^data-/.test(low) ? '="true"' : ''); continue; } attrs += ' ' + name + '="' + escA(v) + '"'; continue; }
      attrs += ' ' + name + '="' + escA(val.indexOf('{{') > -1 ? interp(val, scope) : val) + '"';
    }
    var inner = this.nodes(n.childNodes, scope);
    return '<' + tag + attrs + '>' + (VOID[tag] ? '' : inner + '</' + tag + '>');
  };

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (u, cb) {
    var prev = this.state, upd = typeof u === 'function' ? u(prev, this.props) : u;
    if (!upd) return;
    var next = {}; for (var k in prev) next[k] = prev[k]; for (var k2 in upd) next[k2] = upd[k2];
    this.state = next; this.__prev = this.__prev || prev;
    var self = this;
    if (!this.__q) { this.__q = true; Promise.resolve().then(function () { self.__q = false; var p = self.__prev; self.__prev = null; self.__render(); if (self.componentDidUpdate) self.componentDidUpdate(self.props, p); if (cb) cb(); }); }
  };
  window.DCLogic = DCLogic;

  function keepLive(from, to) {
    if (from.style && from.style.length) for (var i = 0; i < from.style.length; i++) { var p = from.style[i]; if (p.indexOf('--') === 0 && !to.style.getPropertyValue(p)) to.style.setProperty(p, from.style.getPropertyValue(p)); }
    if (from.style && from.style.colorScheme && !to.style.colorScheme) to.style.colorScheme = from.style.colorScheme;
    if (from.tagName === 'CANVAS') { ['width', 'height'].forEach(function (a) { if (from.hasAttribute(a)) to.setAttribute(a, from.getAttribute(a)); }); }
    if (from.tagName === 'INPUT' && from === document.activeElement) to.value = from.value;
  }

  window.DCLite = {
    start: function (Component, props) {
      var tpl = document.getElementById('dc-tpl'), root = document.getElementById('dc-root');
      var inst = new Component(props || {}), refs = new WeakMap(), first = true;
      inst.__render = function () {
        var r = new Renderer(), vals = inst.renderVals ? inst.renderVals() : {};
        var html = r.nodes(tpl.content.childNodes, vals);
        var next = document.createElement('div'); next.id = 'dc-root'; next.innerHTML = html;
        if (first && !root.firstElementChild) { root.innerHTML = html; first = false; }
        else { first = false; morphdom(root, next, { childrenOnly: true, onBeforeElUpdated: function (f, t) { if (f.isEqualNode(t)) return false; keepLive(f, t); return true; } }); }
        var evs = root.querySelectorAll('*');
        for (var i = 0; i < evs.length; i++) {
          var el = evs[i], at = el.attributes;
          for (var j = 0; j < at.length; j++) {
            var nm = at[j].name;
            if (nm.indexOf('data-dcev-') === 0) el['on' + nm.slice(10)] = r.fns[+at[j].value];
            else if (nm === 'data-dcref') { var fn = r.fns[+at[j].value]; if (refs.get(el) !== true) { refs.set(el, true); fn(el); } }
          }
        }
      };
      inst.__render();
      if (inst.componentDidMount) inst.componentDidMount();
      return inst;
    }
  };
})();
