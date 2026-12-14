import { cp, mkdir, readFile, rm } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const source = path.resolve(root, '..', 'site_data');
const destination = path.join(root, 'public', 'data');
const meta = JSON.parse(await readFile(path.join(source, 'meta.json'), 'utf8'));
if (meta.mode !== 'public') {
  throw new Error(`Refusing to sync export with mode ${JSON.stringify(meta.mode)}; expected "public".`);
}
await rm(destination, { recursive: true, force: true });
await mkdir(path.dirname(destination), { recursive: true });
await cp(source, destination, { recursive: true });
console.log(`Synced public export (${meta.generated_from_run.slice(0, 12)}) to public/data.`);
