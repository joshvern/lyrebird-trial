// Operator 2; independent implementation of the PREREG and drand v1.5.11 rules.
// No organizer implementation is imported or consulted.
import { readFileSync, readdirSync, lstatSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const VERSION = 'census-op2-noble-1.0.0';
const ROOT = dirname(fileURLToPath(import.meta.url));
const DST = 'BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_NUL_';
const SCHEME = 'pedersen-bls-chained';
const SHA = (bytes) => createHash('sha256').update(bytes).digest('hex');
const forbidden = new Set(['custody', 'grades', 'nonces', 'stage', 'peer']);
const requireThat = (ok, message) => { if (!ok) throw new Error(message); };
function permitted(path) {
  const absolute = resolve(path);
  requireThat(!absolute.split('/').some(x => forbidden.has(x)), 'forbidden path component');
  return absolute;
}
function read(path) { return readFileSync(permitted(path)); }

// Recursive JSON parser: detects duplicate decoded keys at every depth, including
// escaped aliases. Restricts numbers to canonical safe integers for this wire format.
function strictJSON(bytes) {
  const s = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(bytes);
  let i = 0;
  function ws() { while (i < s.length && /[ \t\r\n]/.test(s[i])) i++; }
  function string() {
    requireThat(s[i] === '"', 'expected JSON string');
    const start = i++;
    let closed = false;
    while (i < s.length) {
      const c = s[i++];
      if (c === '\\') { i++; continue; }
      if (c === '"') { closed = true; break; }
    }
    requireThat(closed, 'unterminated JSON string');
    return JSON.parse(s.slice(start, i));
  }
  function value(depth = 0) {
    requireThat(depth <= 64, 'JSON nesting exceeds 64');
    ws();
    if (s[i] === '{') {
      i++; ws();
      const obj = Object.create(null);
      const keys = new Set();
      if (s[i] === '}') { i++; return obj; }
      while (true) {
        ws(); const key = string();
        requireThat(!keys.has(key), `duplicate JSON key: ${key}`);
        keys.add(key); ws(); requireThat(s[i++] === ':', 'expected JSON colon');
        obj[key] = value(depth + 1); ws();
        if (s[i] === '}') { i++; return obj; }
        requireThat(s[i++] === ',', 'expected JSON comma');
      }
    }
    if (s[i] === '[') {
      i++; ws(); const a = [];
      if (s[i] === ']') { i++; return a; }
      while (true) {
        a.push(value(depth + 1)); ws();
        if (s[i] === ']') { i++; return a; }
        requireThat(s[i++] === ',', 'expected JSON comma');
      }
    }
    if (s[i] === '"') return string();
    for (const [token, val] of [['true', true], ['false', false], ['null', null]]) {
      if (s.startsWith(token, i)) { i += token.length; return val; }
    }
    const match = /^-?(?:0|[1-9][0-9]*)/.exec(s.slice(i));
    requireThat(match !== null, 'invalid JSON value');
    const token = match[0]; i += token.length;
    const n = Number(token);
    requireThat(Number.isSafeInteger(n) && token !== '-0', 'noncanonical or unsafe JSON integer');
    return n;
  }
  const result = value(); ws();
  requireThat(i === s.length, 'trailing or noncanonical JSON data');
  return result;
}
function object(x, name) {
  requireThat(x !== null && typeof x === 'object' && !Array.isArray(x), `${name} must be an object`);
  return x;
}
function hex(value, length, name) {
  requireThat(typeof value === 'string' && new RegExp(`^[0-9a-f]{${length * 2}}$`).test(value),
    `${name} must be ${length} bytes of lowercase hex`);
  return Buffer.from(value, 'hex');
}
function integer(value, min, max, name) {
  requireThat(Number.isSafeInteger(value) && value >= min && value <= max, `${name} out of integer range`);
  return value;
}
function options(args) {
  const names = ['--chain-info', '--round-response', '--registered-chain-hash',
    '--registered-public-key', '--registered-scheme', '--expected-round'];
  const result = Object.create(null);
  for (let i = 0; i < args.length; i += 2) {
    const key = args[i];
    requireThat(names.includes(key) && !(key in result), `unknown or repeated option: ${key}`);
    requireThat(i + 1 < args.length, `missing value: ${key}`);
    result[key] = args[i + 1];
  }
  for (const name of names) requireThat(name in result, `required option: ${name}`);
  return result;
}
function tree(base) {
  const files = Object.create(null);
  function walk(dir, prefix = '') {
    for (const e of readdirSync(permitted(dir), { withFileTypes: true }).sort((a,b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0)) {
      const path = permitted(join(dir, e.name));
      const rel = prefix + e.name;
      requireThat(!e.isSymbolicLink(), 'package symlink rejected');
      if (e.isDirectory()) walk(path, rel + '/');
      else { requireThat(e.isFile(), 'non-regular package entry'); files[rel] = SHA(read(path)); }
    }
  }
  requireThat(lstatSync(permitted(base)).isDirectory(), 'package root must be a directory');
  walk(base);
  return Object.fromEntries(Object.keys(files).sort().map(k => [k, files[k]]));
}
function libraryCheck() {
  const lockBytes = read(join(ROOT, 'LIBRARY-LOCK.json'));
  const lock = strictJSON(lockBytes);
  const result = {};
  for (const name of ['curves', 'hashes']) {
    const base = join(ROOT, 'node/node_modules/@noble', name);
    const actual = tree(base);
    const meta = strictJSON(read(join(base, 'package.json')));
    const expected = lock.packages[name];
    requireThat(meta.version === '2.5.0' && expected.version === '2.5.0', `unpinned ${name} version`);
    requireThat(JSON.stringify(actual) === JSON.stringify(expected.files), `modified ${name} package tree`);
    const digest = SHA(Buffer.from(JSON.stringify(actual), 'utf8'));
    requireThat(digest === expected.tree_sha256 && Object.keys(actual).length === expected.file_count,
      `${name} tree digest/count mismatch`);
    result[name] = { version: meta.version, tree_sha256: digest, file_count: expected.file_count };
  }
  requireThat(SHA(read(join(ROOT, 'node/package-lock.json'))) === lock.package_lock_sha256, 'modified npm lockfile');
  return { packages: result, library_lock_sha256: SHA(lockBytes), package_lock_sha256: lock.package_lock_sha256 };
}

const started = process.hrtime.bigint();
try {
  const opt = options(process.argv.slice(2));
  requireThat(/^22\./.test(process.versions.node), 'requires pinned Node major 22');
  const library = libraryCheck();
  // Import only after checking every package file; no network or global resolver.
  const { bls12_381: bls } = await import(pathToFileURL(join(ROOT, 'node/node_modules/@noble/curves/bls12-381.js')).href);
  const chainBytes = read(opt['--chain-info']);
  const roundBytes = read(opt['--round-response']);
  const chain = object(strictJSON(chainBytes), 'chain info');
  const round = object(strictJSON(roundBytes), 'round response');
  const registeredHash = opt['--registered-chain-hash'];
  const registeredKey = opt['--registered-public-key'];
  hex(registeredHash, 32, 'registered chain hash');
  hex(registeredKey, 48, 'registered public key');
  requireThat(opt['--registered-scheme'] === SCHEME, 'unsupported registered scheme');
  requireThat(chain.schemeID === opt['--registered-scheme'], 'scheme differs from registration');
  requireThat(chain.public_key === registeredKey, 'public key differs from registration');
  requireThat(chain.hash === registeredHash, 'reported chain hash differs from registration');
  requireThat(object(chain.metadata, 'metadata').beaconID === 'default', 'only explicitly identified default beacon supported');
  const pk = hex(chain.public_key, 48, 'public key');
  const group = hex(chain.groupHash, 32, 'groupHash');
  const prefix = Buffer.alloc(12);
  prefix.writeUInt32BE(integer(chain.period, 1, 0xffffffff, 'period'), 0);
  prefix.writeBigInt64BE(BigInt(integer(chain.genesis_time, Number.MIN_SAFE_INTEGER, Number.MAX_SAFE_INTEGER, 'genesis time')), 4);
  const calculatedHash = SHA(Buffer.concat([prefix, pk, group]));
  requireThat(calculatedHash === registeredHash, 'recomputed chain hash differs from registration');
  const expectedText = opt['--expected-round'];
  requireThat(/^[1-9][0-9]*$/.test(expectedText), 'expected round must be a positive canonical integer');
  const expectedRound = integer(Number(expectedText), 1, Number.MAX_SAFE_INTEGER, 'expected round');
  requireThat(String(expectedRound) === expectedText, 'noncanonical expected round');
  integer(round.round, 1, Number.MAX_SAFE_INTEGER, 'response round');
  requireThat(round.round === expectedRound, 'round differs from expected round');
  const signature = hex(round.signature, 96, 'signature');
  const previous = hex(round.previous_signature, expectedRound === 1 ? 32 : 96, 'previous signature');
  if (expectedRound === 1) requireThat(previous.equals(group), 'first-round predecessor differs from genesis seed');
  const roundNumber = Buffer.alloc(8); roundNumber.writeBigUInt64BE(BigInt(expectedRound));
  const message = Buffer.from(SHA(Buffer.concat([previous, roundNumber])), 'hex');
  const publicPoint = bls.G1.Point.fromBytes(pk);
  const signaturePoint = bls.longSignatures.Signature.fromBytes(signature);
  publicPoint.assertValidity(); signaturePoint.assertValidity();
  requireThat(!publicPoint.is0() && !signaturePoint.is0(), 'identity public key/signature rejected');
  requireThat(Buffer.from(publicPoint.toBytes(true)).equals(pk), 'noncanonical G1 encoding');
  requireThat(Buffer.from(bls.longSignatures.Signature.toBytes(signaturePoint)).equals(signature), 'noncanonical G2 encoding');
  const hashed = bls.longSignatures.hash(message, DST);
  requireThat(bls.longSignatures.verify(signaturePoint, hashed, publicPoint), 'BLS pairing verification failed');
  const randomness = SHA(signature);
  if (Object.hasOwn(round, 'randomness')) {
    hex(round.randomness, 32, 'randomness');
    requireThat(round.randomness === randomness, 'randomness differs from SHA256(signature)');
  }
  // Confirm that the exact authenticated bytes are still present at completion.
  requireThat(read(opt['--chain-info']).equals(chainBytes) && read(opt['--round-response']).equals(roundBytes), 'input changed during verification');
  const record = {
    verdict: 'PASS', verifier: VERSION, verifier_sha256: SHA(read(fileURLToPath(import.meta.url))),
    node_version: process.version, node_executable: process.execPath, node_executable_sha256: SHA(read(process.execPath)),
    ...library, argv: process.argv, cwd: process.cwd(),
    chain_info_path: resolve(opt['--chain-info']), chain_info_sha256: SHA(chainBytes),
    round_response_path: resolve(opt['--round-response']), round_response_sha256: SHA(roundBytes),
    registered_chain_hash: registeredHash, recomputed_chain_hash: calculatedHash,
    registered_public_key: registeredKey, scheme: SCHEME, dst: DST,
    round: expectedRound, chained_message_sha256: message.toString('hex'),
    signature: round.signature, previous_signature: round.previous_signature,
    randomness, randomness_supplied: Object.hasOwn(round, 'randomness'),
    checks: { registration: 'PASS', reported_chain_hash: 'PASS', recomputed_chain_hash: 'PASS',
      expected_round: 'PASS', bls_pairing: 'PASS', randomness_derivation: 'PASS',
      signed_predecessor_binding: 'PASS', full_chain_walk: 'NOT RUN' },
    utc: new Date().toISOString(), wall_seconds: Number(process.hrtime.bigint() - started) / 1e9,
  };
  process.stdout.write(JSON.stringify(record) + '\n');
} catch (error) {
  process.stdout.write(JSON.stringify({ verdict: 'FAIL', verifier: VERSION, error: error.message,
    utc: new Date().toISOString(), wall_seconds: Number(process.hrtime.bigint() - started) / 1e9 }) + '\n');
  process.exitCode = 1;
}
