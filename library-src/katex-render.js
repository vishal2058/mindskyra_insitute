// Renders $...$ (inline) and $$...$$ (display) math in a JSON array of strings read from stdin.
// Used by build.py so pages ship ready-made math (no flicker, works without JavaScript).
const katex = require('katex');
require('katex/contrib/mhchem'); // \ce{...} for chemical equations
const input = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const r = (tex, display) => katex.renderToString(tex, { displayMode: display, throwOnError: true, output: 'html', strict: 'ignore' });
const out = input.map(s => s
  .replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => r(t, true))
  .replace(/\$([^$]+?)\$/g, (_, t) => r(t, false)));
process.stdout.write(JSON.stringify(out));
