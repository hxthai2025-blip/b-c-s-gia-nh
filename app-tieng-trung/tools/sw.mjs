import fs from 'node:fs'; import crypto from 'node:crypto';
const at = p => new URL('../' + p, import.meta.url);
const files = ['index.html', 'app.css', 'js/core.js', 'js/quiz.js', 'js/tone.js', 'js/app.js', 'data/data.js', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-512.png'];
const h = crypto.createHash('sha256'); for (const f of [...files, 'sw.src.js']) h.update(fs.readFileSync(at(f)));
fs.writeFileSync(at('sw.js'), fs.readFileSync(at('sw.src.js'), 'utf8').replace('VERSION\',', h.digest('hex').slice(0, 10) + '\',').replace('FILELIST', JSON.stringify(['./', ...files])));
