// Full export format 4 (docs/moving.md). Only authenticated records reach stdout on open.
import { createCipheriv, createDecipheriv, pbkdf2Sync, randomBytes } from 'node:crypto';
import { readSync, writeSync } from 'node:fs';

const magic = Buffer.from('TMEX0004');
const saltBytes = 16;
const chunk = 1 << 20;
const tagBytes = 16;
const cipherName = 'aes-256-gcm';

function read(bytes) {
  const buffer = Buffer.allocUnsafe(bytes);
  let size = 0;
  while (size < bytes) {
    const n = readSync(0, buffer, size, bytes - size, null);
    if (!n) break;
    size += n;
  }
  return buffer.subarray(0, size);
}

function write(buffer) {
  for (let offset = 0; offset < buffer.length;) {
    offset += writeSync(1, buffer, offset, buffer.length - offset);
  }
}

function archive(mode, passphrase) {
  const sealing = mode === 'seal';
  const header = sealing ? Buffer.concat([magic, randomBytes(saltBytes)]) : read(magic.length + saltBytes);
  if (header.length !== magic.length + saltBytes || !header.subarray(0, magic.length).equals(magic)) {
    throw new Error('Bad export header');
  }
  const key = pbkdf2Sync(passphrase, header.subarray(magic.length), 600_000, 32, 'sha256');
  if (sealing) write(header);
  const nonce = Buffer.alloc(12);
  const aad = Buffer.concat([header, Buffer.alloc(1)]);
  for (let index = 0;; index++) {
    nonce.writeUInt32BE(index, 8); // never reuse a nonce under this archive's key
    const full = sealing ? chunk : chunk + tagBytes;
    const block = read(full);
    const last = block.length < full;
    aad[header.length] = Number(last);
    if (sealing) {
      const cipher = createCipheriv(cipherName, key, nonce, { authTagLength: tagBytes });
      cipher.setAAD(aad);
      write(cipher.update(block));
      write(cipher.final());
      write(cipher.getAuthTag());
    } else {
      if (block.length < tagBytes) throw new Error('Missing export tag');
      const cipher = createDecipheriv(cipherName, key, nonce, { authTagLength: tagBytes });
      cipher.setAAD(aad);
      cipher.setAuthTag(block.subarray(-tagBytes));
      const plaintext = cipher.update(block.subarray(0, -tagBytes));
      const tail = cipher.final(); // authenticate before releasing any bytes of this record
      write(plaintext);
      write(tail);
    }
    if (last) return; // an exact multiple of chunk has a final record with an empty payload
  }
}

try {
  archive(process.argv[2], process.env.THE_MACHINE_EXPORT_PASSPHRASE);
} catch {
  process.exitCode = 1;
}
