/* 100% Client-Side ISO/IEC 18004 QR Code PNG Renderer (Versions 1-12, EC Level M, Byte Mode)
 * Zero network calls, zero external dependencies, instant Blob/DataURL PNG download.
 */
(function () {
  // Capacity table for Versions 1..12 at Error Correction Level M:
  // [totalCodewords, ecCodewordsPerBlock, numBlocksGroup1, dataCwGroup1, numBlocksGroup2, dataCwGroup2, alignCenters]
  const V_M = [
    null,
    [26, 10, 1, 16, 0, 0, []],
    [44, 16, 1, 28, 0, 0, [6, 18]],
    [70, 26, 1, 44, 0, 0, [6, 22]],
    [100, 18, 2, 32, 0, 0, [6, 26]],
    [134, 24, 2, 43, 0, 0, [6, 30]],
    [172, 16, 4, 27, 0, 0, [6, 34]],
    [196, 18, 4, 31, 0, 0, [6, 22, 38]],
    [242, 22, 2, 38, 2, 39, [6, 24, 42]],
    [292, 22, 3, 36, 2, 37, [6, 26, 46]],
    [346, 26, 4, 43, 1, 44, [6, 28, 50]],
    [404, 30, 1, 50, 4, 51, [6, 30, 54]],
    [466, 22, 6, 36, 2, 37, [6, 32, 58]],
  ];

  // GF(256) exp/log tables with primitive polynomial 0x11d
  const EXP = new Uint8Array(512);
  const LOG = new Uint8Array(256);
  (function initGF() {
    let x = 1;
    for (let i = 0; i < 255; i++) {
      EXP[i] = x;
      LOG[x] = i;
      x <<= 1;
      if (x & 0x100) x ^= 0x11d;
    }
    for (let i = 255; i < 512; i++) EXP[i] = EXP[i - 255];
  })();

  function gfMul(a, b) {
    return a === 0 || b === 0 ? 0 : EXP[LOG[a] + LOG[b]];
  }

  function rsGeneratorPoly(degree) {
    let poly = [1];
    for (let i = 0; i < degree; i++) {
      const next = new Array(poly.length + 1).fill(0);
      const root = EXP[i];
      for (let j = 0; j < poly.length; j++) {
        next[j] ^= poly[j];
        next[j + 1] ^= gfMul(poly[j], root);
      }
      poly = next;
    }
    return poly;
  }

  function rsEncode(data, ecLen) {
    const gen = rsGeneratorPoly(ecLen);
    const rem = new Uint8Array(ecLen);
    for (let i = 0; i < data.length; i++) {
      const factor = data[i] ^ rem[0];
      for (let j = 0; j < ecLen - 1; j++) rem[j] = rem[j + 1];
      rem[ecLen - 1] = 0;
      for (let j = 0; j < ecLen; j++) rem[j] ^= gfMul(gen[j + 1], factor);
    }
    return rem;
  }

  function encodeMatrix(text) {
    const bytes = new TextEncoder().encode(text);
    let ver = 0;
    for (let v = 1; v <= 12; v++) {
      const spec = V_M[v];
      const totalDataCw = spec[2] * spec[3] + spec[4] * spec[5];
      const hdrBits = 4 + (v >= 10 ? 16 : 8);
      const maxBytes = Math.floor((totalDataCw * 8 - hdrBits) / 8);
      if (bytes.length <= maxBytes) {
        ver = v;
        break;
      }
    }
    if (!ver) return null;

    const spec = V_M[ver];
    const totalDataCw = spec[2] * spec[3] + spec[4] * spec[5];
    const bits = [];
    const pushBits = (val, len) => {
      for (let i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1);
    };

    // Byte mode indicator (0100) + character count
    pushBits(0b0100, 4);
    pushBits(bytes.length, ver >= 10 ? 16 : 8);
    for (let i = 0; i < bytes.length; i++) pushBits(bytes[i], 8);

    const maxBits = totalDataCw * 8;
    const term = Math.min(4, maxBits - bits.length);
    pushBits(0, term);
    while (bits.length % 8 !== 0) bits.push(0);

    const dataCw = new Uint8Array(totalDataCw);
    for (let i = 0; i < bits.length / 8; i++) {
      let b = 0;
      for (let k = 0; k < 8; k++) b = (b << 1) | bits[i * 8 + k];
      dataCw[i] = b;
    }
    const pads = [0xec, 0x11];
    for (let i = bits.length / 8, p = 0; i < totalDataCw; i++, p ^= 1) {
      dataCw[i] = pads[p];
    }

    // Split into blocks & compute Reed-Solomon EC
    const ecLen = spec[1];
    const dataBlocks = [];
    const ecBlocks = [];
    let offset = 0;
    for (let b = 0; b < spec[2]; b++) {
      const blk = dataCw.slice(offset, offset + spec[3]);
      offset += spec[3];
      dataBlocks.push(blk);
      ecBlocks.push(rsEncode(blk, ecLen));
    }
    for (let b = 0; b < spec[4]; b++) {
      const blk = dataCw.slice(offset, offset + spec[5]);
      offset += spec[5];
      dataBlocks.push(blk);
      ecBlocks.push(rsEncode(blk, ecLen));
    }

    const finalCw = [];
    const maxBlkLen = Math.max(spec[3], spec[5]);
    for (let i = 0; i < maxBlkLen; i++) {
      for (let b = 0; b < dataBlocks.length; b++) {
        if (i < dataBlocks[b].length) finalCw.push(dataBlocks[b][i]);
      }
    }
    for (let i = 0; i < ecLen; i++) {
      for (let b = 0; b < ecBlocks.length; b++) finalCw.push(ecBlocks[b][i]);
    }

    const size = ver * 4 + 17;
    const mod = Array.from({ length: size }, () => new Uint8Array(size));
    const isFn = Array.from({ length: size }, () => new Uint8Array(size));

    const setFn = (r, c, dark) => {
      if (r < 0 || c < 0 || r >= size || c >= size) return;
      mod[r][c] = dark ? 1 : 0;
      isFn[r][c] = 1;
    };

    const drawFinder = (r0, c0) => {
      for (let dr = -1; dr <= 7; dr++) {
        for (let dc = -1; dc <= 7; dc++) {
          const d = Math.max(Math.abs(dr - 3), Math.abs(dc - 3));
          setFn(r0 + dr, c0 + dc, d !== 2 && d !== 4);
        }
      }
    };
    drawFinder(0, 0);
    drawFinder(0, size - 7);
    drawFinder(size - 7, 0);

    // Timing patterns
    for (let i = 8; i < size - 8; i++) {
      setFn(6, i, i % 2 === 0);
      setFn(i, 6, i % 2 === 0);
    }

    // Alignment patterns
    const centers = spec[6];
    for (let i = 0; i < centers.length; i++) {
      for (let j = 0; j < centers.length; j++) {
        if ((i === 0 && j === 0) || (i === 0 && j === centers.length - 1) || (i === centers.length - 1 && j === 0)) continue;
        const cr = centers[i], cc = centers[j];
        for (let dr = -2; dr <= 2; dr++) {
          for (let dc = -2; dc <= 2; dc++) {
            setFn(cr + dr, cc + dc, Math.max(Math.abs(dr), Math.abs(dc)) !== 1);
          }
        }
      }
    }

    // Reserve format info & dark module
    for (let i = 0; i <= 8; i++) {
      if (i !== 6) {
        if (!isFn[8][i]) setFn(8, i, false);
        if (!isFn[i][8]) setFn(i, 8, false);
      }
      if (i < 8) {
        setFn(8, size - 1 - i, false);
        if (i < 7) setFn(size - 1 - i, 8, false);
      }
    }
    setFn(size - 8, 8, true);

    // Version info for Version >= 7
    if (ver >= 7) {
      let rem = ver;
      for (let i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >>> 11) * 0x1f25);
      const vBits = (ver << 12) | rem;
      for (let i = 0; i < 18; i++) {
        const bit = ((vBits >>> i) & 1) !== 0;
        const a = size - 11 + (i % 3);
        const b = Math.floor(i / 3);
        setFn(b, a, bit);
        setFn(a, b, bit);
      }
    }

    // Place data bits in upward/downward 2-column zigzag
    let bitIdx = 0;
    const totalStreamBits = finalCw.length * 8;
    for (let right = size - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (let vert = 0; vert < size; vert++) {
        for (let j = 0; j < 2; j++) {
          const c = right - j;
          const upward = ((right + 1) & 2) === 0;
          const r = upward ? size - 1 - vert : vert;
          if (!isFn[r][c] && bitIdx < totalStreamBits) {
            const dark = ((finalCw[bitIdx >>> 3] >>> (7 - (bitIdx & 7))) & 1) !== 0;
            mod[r][c] = dark ? 1 : 0;
            bitIdx++;
          }
        }
      }
    }

    const writeFormatBits = (grid, mask) => {
      // EC Level M format indicator = 00
      const data = (0b00 << 3) | mask;
      let rem = data;
      for (let i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >>> 9) * 0x537);
      const bits15 = ((data << 10) | rem) ^ 0x5412;
      for (let i = 0; i <= 5; i++) grid[8][i] = (bits15 >>> i) & 1;
      grid[8][7] = (bits15 >>> 6) & 1;
      grid[8][8] = (bits15 >>> 7) & 1;
      grid[7][8] = (bits15 >>> 8) & 1;
      for (let i = 9; i < 15; i++) grid[14 - i][8] = (bits15 >>> i) & 1;

      for (let i = 0; i < 8; i++) grid[8][size - 1 - i] = (bits15 >>> i) & 1;
      for (let i = 8; i < 15; i++) grid[size - 15 + i][8] = (bits15 >>> i) & 1;
      grid[size - 8][8] = 1;
    };

    const maskFn = [
      (r, c) => (r + c) % 2 === 0,
      (r) => r % 2 === 0,
      (_, c) => c % 3 === 0,
      (r, c) => (r + c) % 3 === 0,
      (r, c) => (Math.floor(r / 2) + Math.floor(c / 3)) % 2 === 0,
      (r, c) => ((r * c) % 2) + ((r * c) % 3) === 0,
      (r, c) => (((r * c) % 2) + ((r * c) % 3)) % 2 === 0,
      (r, c) => (((r + c) % 2) + ((r * c) % 3)) % 2 === 0,
    ];

    const scorePenalty = (g) => {
      let pen = 0;
      for (let r = 0; r < size; r++) {
        let run = 1;
        for (let c = 1; c < size; c++) {
          if (g[r][c] === g[r][c - 1]) {
            run++;
            if (run === 5) pen += 3;
            else if (run > 5) pen += 1;
          } else run = 1;
        }
      }
      for (let c = 0; c < size; c++) {
        let run = 1;
        for (let r = 1; r < size; r++) {
          if (g[r][c] === g[r - 1][c]) {
            run++;
            if (run === 5) pen += 3;
            else if (run > 5) pen += 1;
          } else run = 1;
        }
      }
      for (let r = 0; r < size - 1; r++) {
        for (let c = 0; c < size - 1; c++) {
          const v = g[r][c];
          if (v === g[r][c + 1] && v === g[r + 1][c] && v === g[r + 1][c + 1]) pen += 3;
        }
      }
      return pen;
    };

    let bestGrid = null;
    let bestPen = Infinity;
    for (let m = 0; m < 8; m++) {
      const g = mod.map((row) => row.slice());
      for (let r = 0; r < size; r++) {
        for (let c = 0; c < size; c++) {
          if (!isFn[r][c] && maskFn[m](r, c)) g[r][c] ^= 1;
        }
      }
      writeFormatBits(g, m);
      const p = scorePenalty(g);
      if (p < bestPen) {
        bestPen = p;
        bestGrid = g;
      }
    }
    return bestGrid;
  }

  window.bilwinRenderQrDataUrl = function (text, pxSize) {
    const grid = encodeMatrix(text);
    if (!grid) return "";
    const quiet = 4;
    const modules = grid.length + quiet * 2;
    const targetPx = pxSize || 600;
    const cell = Math.max(4, Math.floor(targetPx / modules));
    const dim = modules * cell;
    const canvas = document.createElement("canvas");
    canvas.width = dim;
    canvas.height = dim;
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, dim, dim);
    ctx.fillStyle = "#0f172a";
    for (let r = 0; r < grid.length; r++) {
      for (let c = 0; c < grid.length; c++) {
        if (grid[r][c]) {
          ctx.fillRect((c + quiet) * cell, (r + quiet) * cell, cell, cell);
        }
      }
    }
    return canvas.toDataURL("image/png");
  };
})();
