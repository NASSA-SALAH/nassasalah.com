/* Mini moteur d'affichage du site NASSA SALAH (sans dépendance). */
(function () {
  var root, tpl, comp, EXTRA;
  function get(scope, path) {
    var parts = path.split('.'), v = scope;
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  var RE = /\{\{\s*([\w.$]+)\s*\}\}/g, ONE = /^\{\{\s*([\w.$]+)\s*\}\}$/;
  function interp(str, scope) {
    return str.replace(RE, function (_, p) { var v = get(scope, p); return v == null ? '' : String(v); });
  }
  function build(node, scope, out) {
    if (node.nodeType === 3) { out.push(document.createTextNode(node.nodeValue.indexOf('{{') < 0 ? node.nodeValue : interp(node.nodeValue, scope))); return; }
    if (node.nodeType !== 1) return;
    var tag = node.localName;
    if (tag === 'sc-for') {
      var m = ONE.exec(node.getAttribute('list') || ''), list = m ? get(scope, m[1]) : null, as = node.getAttribute('as') || 'item';
      (list || []).forEach(function (item) {
        var s = Object.create(scope); s[as] = item;
        node.childNodes.forEach(function (c) { build(c, s, out); });
      });
      return;
    }
    if (tag === 'sc-if') {
      var m2 = ONE.exec(node.getAttribute('value') || '');
      if (m2 && get(scope, m2[1])) node.childNodes.forEach(function (c) { build(c, scope, out); });
      return;
    }
    var el = node.cloneNode(false);
    Array.prototype.slice.call(el.attributes).forEach(function (a) {
      var n = a.name, v = a.value;
      if (n.indexOf('hint-') === 0) { el.removeAttribute(n); return; }
      if (n.indexOf('on') === 0 && ONE.test(v)) {
        el.removeAttribute(n);
        var fn = get(scope, ONE.exec(v)[1]);
        if (typeof fn === 'function') el.addEventListener(n.slice(2), function (e) { fn(e); });
        return;
      }
      if (v.indexOf('{{') >= 0) el.setAttribute(n, interp(v, scope));
    });
    var kids = [];
    node.childNodes.forEach(function (c) { build(c, scope, kids); });
    kids.forEach(function (k) { el.appendChild(k); });
    out.push(el);
  }
  function render() {
    var vals = comp.renderVals();
    var L = comp.state.lang === 'en' ? 'en' : 'fr';
    var x = EXTRA[L]; for (var k in x) vals[k] = x[k];
    var open = [];
    root.querySelectorAll('details').forEach(function (d, i) { if (d.open) open.push(i); });
    var out = [];
    tpl.content.childNodes.forEach(function (c) { build(c, vals, out); });
    root.textContent = '';
    out.forEach(function (n) { root.appendChild(n); });
    var ds = root.querySelectorAll('details'); open.forEach(function (i) { if (ds[i]) ds[i].open = true; });
    if (document.documentElement.lang !== L) {
      document.documentElement.lang = L;
      document.title = x.pageTitle;
      var md = document.querySelector('meta[name="description"]'); if (md) md.setAttribute('content', x.pageDesc);
      try { history.replaceState(null, '', x.path + location.hash); } catch (e) {}
    }
  }
  window.DCLogic = function DCLogic(props) { this.props = props || {}; this.state = {}; };
  window.DCLogic.prototype.setState = function (p) { for (var k in p) this.state[k] = p[k]; render(); };
  window.dcStart = function (Component, extra) {
    EXTRA = extra;
    root = document.getElementById('dc-root');
    tpl = document.getElementById('dc-tpl');
    comp = new Component({});
    comp.state.lang = document.documentElement.getAttribute('data-lang') || 'fr';
    render();
  };
})();
