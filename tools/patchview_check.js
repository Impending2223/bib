// Every merged patch through the engine of tools/patchview.html, against this clone (full history): errors, and the
// calendar patches whose commit holds none of their changes (candidates for the page's LANDED table).
//
// STYLE
//  1. The engine and its YAML parser are read out of the page's own scripts, so what runs here is what the page runs.
//  2. A source reads files and commits from git, in place of the page's GitHub one.
//  3. Arguments: patch file names (each printed with its counts), or none for every patch (about half an hour: git runs several times for each).
//     Exit 1 on any error.
'use strict';
const fs = require('fs'), path = require('path'), {execFileSync} = require('child_process');
const ROOT = path.dirname(__dirname);
const html = fs.readFileSync(path.join(__dirname, 'patchview.html'), 'utf8');
const script = id => html.split(`<script id="${id}">`)[1].split('</script>')[0];
const y = {exports: {}};
new Function('module', 'exports', script('yaml'))(y, y.exports);
const m = {exports: {}};
new Function('module', 'require', 'jsyaml', script('engine'))(m, require, y.exports);
const PV = m.exports;
const git = (...a) => execFileSync('git', ['-C', ROOT, ...a], {encoding: 'utf8', maxBuffer: 1e9, stdio: ['ignore', 'pipe', 'ignore']});
const source = {
  read: async (sha, p) => { try { return git('show', (sha || 'HEAD') + ':' + p); } catch (e) { return null; } },
  addingCommit: async p => git('log', '--format=%H', '--no-renames', '--', p).trim().split('\n').pop(),
  commit: async sha => {
    const [full, parent, date, message] = git('log', '-1', '--format=%H%x00%P%x00%ad%x00%s', '--date=short', sha).trim().split('\0');
    const files = git('diff', '--name-status', '--no-renames', sha + '^', sha, '--', 'lists/cal', 'inbox/merged').trim().split('\n')
      .filter(Boolean).map(l => { const [s, p] = l.split('\t'); return {path: p, status: s === 'A' ? 'added' : s === 'D' ? 'removed' : 'modified'}; });
    return {sha: full, parent: parent.split(' ')[0], date, message, files};
  }
};

(async () => {
  const named = process.argv.slice(2);
  const names = named.length ? named : fs.readdirSync(path.join(ROOT, 'inbox', 'merged')).filter(n => n.endsWith('.yaml')).sort();
  let errors = 0, none = [];
  for (const name of names) {
    try {
      const got = await PV.loadPatch(source, name, () => {});
      if (got.rows.length) PV.pageHtml(got.rows, got.ctx, 0, Infinity);
      if (got.info.named && !got.info.touched) none.push(name);
      if (named.length) console.log(name, JSON.stringify(got.info.counts), 'named', got.info.named, 'not shown', got.info.silent);
    } catch (e) { errors++; console.log('ERROR', name, String(e.message || e).slice(0, 200)); }
  }
  console.log(`${names.length} patches, ${errors} errors, ${none.length} whose commit holds none of their changes`);
  none.forEach(n => console.log('  ' + n));
  process.exit(errors ? 1 : 0);
})();
