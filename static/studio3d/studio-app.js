import { Viewer, disposeObject } from './viewer.js';
import { FORMATS, extension, importUrl } from './input.js';
import { loadModel } from './model-loader.js';
import { baseName, convertBatch } from './batch.js';
import { workerJob } from './jobs.js';
import { makePaintInput, paintTransfer, paintedScene } from './paint-adapter.js';
import { exportModel, printExtent, download, formatNotes, PAINT_ONLY, SIZED, fileExtension } from './export.js';
import { editModel, liveClips, meshParts, turnModel } from './mesh-edit.js';
import { describeRepair } from './mesh-repair.js';
import { describePrint, squareCm as area } from './print-check.js';
import { describeMesh } from './mesh-check.js';
import { PRINTERS, printerById, colorLimit, colorAdvice, printSize, fitsBed, fitScale, bounds } from './print.js';

const $ = id => document.getElementById(id);
const shell = $('b3d-shell');
const isTr = (shell?.dataset.lang || 'en') === 'tr';

const FORMAT_NOTES_TR = {
  glb: 'Standart GLB çıktısı. .meshy ve meshopt/quantized sıkıştırmalı modeller, tüm 3D programların ve dilimleyicilerin (slicer) sorunsuz okuyabileceği standart float geometriye çözülür. Sahne verilerini, dokuları ve animasyon kliplerini korur.',
  'glb-small': 'Web ve oyun motorları için optimize edilmiş küçük GLB. Seçilen boyuttan büyük dokular küçültülüp JPEG yapılır (şeffaf dokular korunur) ve meshopt geometri sıkıştırması uygulanır. Blender veya slicer için indirecekseniz geometri paketlemeyi kapatın.',
  gltf: 'Standart float geometrili, animasyon ve gömülü dokuları kendi içinde barındıran tek parça .gltf çıktısı.',
  obj: 'Sadece geometri ve UV koordinatları (.OBJ). MTL ve dokularla birlikte indirmek için "Dokulu OBJ (.ZIP)" seçeneğini kullanın.',
  'obj-zip': 'OBJ, MTL ve PNG dokularını içeren tam paket (.ZIP). Renk, normal ve emissive dokularını korur. Kullanmadan önce klasöre çıkartın.',
  stl: '3D yazıcı dilimleyicilerinin (Bambu, Cura, Prusa, Orca) en yaygın kabul ettiği saf geometri formatı. Baskıya hazır kutusu açıkken aşağıdaki milimetre (mm) ölçüsünde kaydedilir.',
  ply: 'Statik geometri, normaller ve vertex renklerini korur; görsel dokular veya animasyon içermez.',
  usdz: 'Apple iOS / AR Quick Look uyumlu statik 3D model çıktısı.',
  '3mf-plain': 'Tek renkli modern 3D baskı formatı (.3MF). STL\'den farklı olarak milimetre birimini doğrudan dosyanın içine kaydeder.',
  '3mf': 'Çok renkli (2–16 filament) boyanmış statik 3MF çıktısı! Bambu Studio, OrcaSlicer ve PrusaSlicer 2 uyumlu boya kodlamasıyla milimetre boyutunda tablaya oturtulmuş olarak yazılır.',
  '3mf-parts': 'Boya verisi okumayan dilimleyiciler için her rengi ayrı bir kapalı 3D gövde (body) olarak içeren çok parçalı 3MF.',
  'stl-parts': 'Her filament rengi için milimetrik hizalanmış ayrı birer STL içeren ZIP paketi (Cura, Luban vb. çok ekstrüderli akışlar için).'
};

const T = isTr ? {
  webglErr: 'WebGL başlatılamadı. Tarayıcınızda donanım hızlandırmanın açık olduğundan emin olun.',
  busyExport: 'Başka bir işlem yapmadan önce mevcut dışa aktarmanın bitmesini bekleyin.',
  opFailed: 'İşlem tamamlanamadı.',
  modelReady: 'Model hazır! Orijinal kaynak ile sahne önizlemesi ayrı tutulur (%100 yerel).',
  editedOpt: 'Düzenlenmiş model',
  origOpt: 'Orijinal model',
  stopped: 'Durduruldu',
  meshChecking: 'Mesh kontrolü yapılıyor…',
  meshCheckingBadge: '⏳ Mesh inceleniyor…',
  meshOkBadge: '✅ Kapalı Mesh (Baskıya Uygun)',
  meshWarnBadge: '⚠️ Açık Kenar / Onarım Önerilir',
  meshUnavail: 'Mesh kontrolü yapılamadı: ',
  lookingPrint: 'Sarkma (overhang) ve ince duvarlar taranıyor…',
  sizeChanged: 'Kontrol sırasında baskı boyutu değişti, tekrar kontrol edin.',
  printDone: '3D baskı analizi tamamlandı. Son kontrolü dilimleyici (slicer) önizlemesinde yapın.',
  repairing: 'Mesh tamir ediliyor (açık delikler & kopuk parçalar)…',
  reducing: 'Poligon (üçgen) sayısı düşürülüyor…',
  reduceStopped: 'Doku veya materyal sınırlarının yırtılmaması için hedefin biraz üzerinde durduruldu.',
  reducedOk: 'Poligon sayısı başarıyla düşürüldü.',
  waitMesh: 'Lütfen önce mesh kontrolünün tamamlanmasını bekleyin.',
  needClosed: 'Bu işlem modelin iç/dış yönünü bilmek için kapalı (su geçirmez) mesh gerektirir. Önce "Mesh Tamir Et" çalıştırın.',
  orienting: 'En az sarkma (overhang) yapan en iyi baskı yönü aranıyor…',
  alreadyBest: v => `Model zaten en iyi baskı yönünde (${v ? `${area(v)} sarkma` : 'sarkma yok'}).`,
  turnedOk: (b, a, c) => `Yönlendirildi! Sarkma: ${area(b)} → ${a ? area(a) : 'yok'}. ${c < 0.1 ? 'Tablaya temas alanı az; düz taban kesmek yardımcı olur.' : `Tablaya temas: ${area(c)}.`}`,
  cancelled: 'İptal edildi.',
  pickFace: '3D sahnede modelin üzerine oturmasını istediğiniz yüzeye tıklayın.',
  alreadyOnBed: 'Seçilen yüzey zaten baskı tablasında.',
  pickedDone: 'Model döndürüldü ve seçtiğiniz yüzey tablaya oturtuldu.',
  cuttingBase: 'Alt kısımdan düz taban kesiliyor…',
  baseCutOk: c => `Düz taban kesildi: ${c} tablaya tam oturuyor.`,
  baseGapErr: 'Bu yükseklikte kesim parçalar arasında boşluk bırakıyor. Farklı bir mm değeri deneyin.',
  undoDone: 'Tüm düzenlemeler geri alındı, ilk açılan modele dönüldü.',
  noModelFound: 'Desteklenen 3D model bulunamadı (.meshy, GLB, glTF, OBJ, STL, PLY, DAE, 3MF, FBX).',
  opening: n => `${n} açılıyor…`,
  openedBatch: (n, c) => `${n} açıldı. Seçilen ${c} modelin tamamını tek seferde çevirmek için "Toplu ZIP Dönüştür" panelini kullanın.`,
  batchSummary: c => `${c} model seçildi. Tüm dosyalar topluca dönüştürülüp ZIP olarak indirilecek.`,
  convertingN: (i, n, name) => `Dönüştürülüyor (${i}/${n}): ${name}…`,
  batchDone: (conv, tot, arch, hasWarn) => `${conv}/${tot} model dönüştürüldü${arch > 1 ? ` (${arch} ZIP arşivi)` : ''}.${hasWarn ? ' Uyarılar aşağıda listelendi.' : ''}`,
  resolvingUrl: 'Model bağlantısı çözümleniyor…',
  downloadingMb: mb => `Model indiriliyor: ${mb} MiB…`,
  linkReceived: 'Bağlantı alındı. URL\'yi kontrol edip "URL Aç" butonuna tıklayın.',
  readingTex: 'Orijinal model dokuları okunuyor…',
  tracingPaint: 'Renk sınırları izleniyor ve çok renkli filament bölgeleri optimize ediliyor…',
  paintReady: 'Çok renkli boyama hazır! İndirmeden önce sahnede inceleyebilirsiniz; orijinal model bozulmadı.',
  enterScale: 'Sıfırdan büyük bir yükseklik veya ölçek girin.',
  printSizeLine: (dims, vol) => `Baskı boyutu: ${dims} mm (X × Y × Z).${vol ? ` Katı hacim: ${vol} cm³.` : ''}`,
  choosePrinterFit: 'Tablaya sığıp sığmadığını görmek için "3MF Boya" sekmesinden yazıcı seçebilirsiniz.',
  fitsPrinter: (name, bed) => `✅ ${name} (${bed} mm) tablasına sığıyor.`,
  tooLargePrinter: (name, bed, maxH) => `⚠️ ${name} (${bed} mm) için çok büyük! Sığacak maksimum yükseklik: ${maxH} mm.`,
  geomSnapNote: 'Mevcut pozdaki görünür geometri dünya koordinatlarında saf GLB olarak dışa aktarılır (maks. 5.000.000 poligon; doku, rig ve animasyon içermez).',
  includesEdits: 'Yaptığınız düzenlemeleri içerir. ',
  editedGlbNote: 'Düzenlenmiş modelden desteklenen sahne verileri ve animasyonlarla yeniden oluşturulur.',
  exportingAs: fmt => `${fmt} formatında hazırlanıyor…`,
  exportDone: file => `✅ İndirme hazır: ${file}`,
  exportWarn: (file, w) => `İndirme hazır: ${file} (${w}).`,
  openingSample: 'Dokulu örnek 3D model açılıyor…',
  sampleErr: 'Örnek model yüklenemedi. Sayfayı yenileyip tekrar deneyin.',
  pngCapturing: 'Şeffaf HD PNG render hazırlanıyor…',
  pngDone: file => `📸 PNG render indirildi: ${file}`
} : {
  webglErr: 'WebGL could not start. Enable hardware acceleration in your browser.',
  busyExport: 'Finish the current export before running another operation.',
  opFailed: 'The operation failed.',
  modelReady: 'Model ready. Original source and live preview are kept separate (100% local).',
  editedOpt: 'Edited model',
  origOpt: 'Original asset',
  stopped: 'Stopped',
  meshChecking: 'Mesh check: running…',
  meshCheckingBadge: '⏳ Checking mesh…',
  meshOkBadge: '✅ Watertight Mesh (Print-Ready)',
  meshWarnBadge: '⚠️ Open Edges / Repair Advised',
  meshUnavail: 'Mesh check not available: ',
  lookingPrint: 'Scanning for overhangs and thin walls…',
  sizeChanged: 'The print size changed during the check. Check again.',
  printDone: 'Print check finished. Always verify in your slicer preview.',
  repairing: 'Repairing mesh (holes, bad contacts & loose pieces)…',
  reducing: 'Reducing triangle count…',
  reduceStopped: 'Stopped slightly above target to avoid tearing texture or material borders.',
  reducedOk: 'Triangle count reduced.',
  waitMesh: 'Wait for the mesh check to finish first.',
  needClosed: 'This requires a closed (watertight) mesh to determine inside vs outside. Repair the mesh first.',
  orienting: 'Searching for orientation with minimal overhangs…',
  alreadyBest: v => `Already oriented optimally (${v ? `${area(v)} overhangs` : 'no overhangs'}).`,
  turnedOk: (b, a, c) => `Auto-oriented! Overhang: ${area(b)} → ${a ? area(a) : 'none'}. ${c < 0.1 ? 'Small bed contact; cutting a flat base is recommended.' : `${area(c)} rests on the bed.`}`,
  cancelled: 'Cancelled.',
  pickFace: 'Click the face on the 3D model that should rest on the print bed.',
  alreadyOnBed: 'That face is already resting on the bed.',
  pickedDone: 'Rotated so the picked face rests flat on the bed.',
  cuttingBase: 'Cutting flat base…',
  baseCutOk: c => `Flat base cut: ${c} rests on the bed.`,
  baseGapErr: 'Cutting at this height would leave gaps where parts meet. Try another height.',
  undoDone: 'All edits undone; restored original model.',
  noModelFound: 'No supported 3D model found (.meshy, GLB, glTF, OBJ, STL, PLY, DAE, 3MF, FBX).',
  opening: n => `Opening ${n}…`,
  openedBatch: (n, c) => `Opened ${n}. Use Batch ZIP Convert to convert all ${c} selected models together.`,
  batchSummary: c => `${c} models selected. All files will be converted into a ZIP archive.`,
  convertingN: (i, n, name) => `Converting ${i} of ${n}: ${name}…`,
  batchDone: (conv, tot, arch, hasWarn) => `${conv} of ${tot} models converted${arch > 1 ? ` into ${arch} ZIP files` : ''}.${hasWarn ? ' See notes below.' : ''}`,
  resolvingUrl: 'Resolving model URL…',
  downloadingMb: mb => `Downloading model: ${mb} MiB…`,
  linkReceived: 'Link received. Review the URL and click Open URL.',
  readingTex: 'Reading authored textures from the original pose…',
  tracingPaint: 'Tracing color boundaries and optimizing multi-color filament regions…',
  paintReady: 'Multi-color paint snapshot ready! Preview before exporting; original model is untouched.',
  enterScale: 'Enter a height or scale greater than zero.',
  printSizeLine: (dims, vol) => `Print size: ${dims} mm (X × Y × Z).${vol ? ` Solid volume: ${vol} cm³.` : ''}`,
  choosePrinterFit: 'Select a printer under Multi-Color 3MF to check bed fit.',
  fitsPrinter: (name, bed) => `✅ Fits ${name} (${bed} mm).`,
  tooLargePrinter: (name, bed, maxH) => `⚠️ Too large for ${name} (${bed} mm): max height that fits is ${maxH} mm.`,
  geomSnapNote: 'Visible displayed geometry at the current pose, baked into world space as a static GLB (up to 5,000,000 triangles; no textures, rigs or animations).',
  includesEdits: 'Includes your edits. ',
  editedGlbNote: 'Written from the edited model with supported scene data and animation clips.',
  exportingAs: fmt => `Exporting as ${fmt}…`,
  exportDone: file => `✅ Export ready: ${file}`,
  exportWarn: (file, w) => `Export ready: ${file} (${w}).`,
  openingSample: 'Opening textured 3D sample…',
  sampleErr: 'Sample model could not be loaded. Refresh and try again.',
  pngCapturing: 'Rendering transparent HD PNG…',
  pngDone: file => `📸 PNG render saved: ${file}`
};

function describeMeshLocalized(res) {
  if (!isTr) return describeMesh(res);
  const { closed, openEdges, sharedEdges, flippedEdges, pieces, inward } = res;
  const parts = `${pieces.toLocaleString('tr-TR')} parça`;
  if (closed && !inward) return `Mesh kontrolü: Tamamen kapalı (su geçirmez), ${parts}. 3D baskıya uygun.`;
  if (closed && inward === pieces) return `Mesh kontrolü: Kapalı (${parts}), ancak yüzey normalleri içe bakıyor.`;
  if (closed) return `Mesh kontrolü: Kapalı (${parts}), ${inward} iç yüzey / boşluk tespit edildi.`;
  const found = [
    openEdges && `${openEdges.toLocaleString('tr-TR')} açık kenar (delik)`,
    sharedEdges && `${sharedEdges.toLocaleString('tr-TR')} çoklu paylaşılan kenar`,
    flippedEdges && `${flippedEdges.toLocaleString('tr-TR')} ters yüzey kenarı`,
    parts
  ].filter(Boolean);
  return `Mesh kontrolü: Kapalı değil (${found.join(', ')}). Baskı öncesi "Mesh Tamir Et" önerilir.`;
}

let viewer, asset = null, original = null, painted = null, paintRoot = null;
let generation = 0, controller = null, exportBusy = false, working = false;
let meshCheck = null, printResult = null, checkController = null;
let batch = null, firstFormat = 'glb';
const extents = new Map();

function status(message, kind = '') {
  $('status-text').textContent = message;
  $('status').dataset.kind = kind;
}

// Tab Switching
function activateTab(tabName) {
  document.querySelectorAll('.b3d-tab').forEach(btn => {
    const on = btn.dataset.tab === tabName;
    btn.classList.toggle('active', on);
    btn.setAttribute('aria-selected', String(on));
  });
  document.querySelectorAll('.b3d-tab-panel').forEach(panel => {
    panel.hidden = panel.id !== `panel-${tabName}`;
  });
}
document.querySelectorAll('.b3d-tab').forEach(btn => {
  btn.addEventListener('click', () => activateTab(btn.dataset.tab));
});
$('hud-health')?.addEventListener('click', () => activateTab('fix'));

try {
  viewer = new Viewer({ container: $('viewport') });
} catch {
  status(T.webglErr, 'error');
}

const ACTION_BTNS = [
  'download-btn', 'paint-btn', 'repaint-btn', 'repair-btn', 'reduce-btn',
  'print-check-btn', 'orient-btn', 'lay-btn', 'base-btn', 'undo-btn', 'batch-btn',
  'quick-glb', 'quick-glb-small', 'quick-stl', 'quick-png'
];

function busy(value) {
  working = value;
  $('cancel-btn').hidden = !value;
  for (const id of ACTION_BTNS) {
    const el = $(id);
    if (el) el.disabled = value || exportBusy;
  }
}

async function job(action) {
  if (!viewer) return;
  if (exportBusy) { status(T.busyExport, 'error'); return; }
  stopLaying();
  controller?.abort();
  const token = ++generation, current = new AbortController();
  controller = current;
  busy(true);
  try {
    await action(current.signal, () => token === generation);
  } catch (error) {
    if (token === generation) status(error.message || T.opFailed, 'error');
  } finally {
    if (token === generation) { busy(false); controller = null; }
  }
}

function cleanPaint() {
  if (paintRoot) disposeObject(paintRoot);
  painted = null;
  paintRoot = null;
  $('palette').replaceChildren();
  $('paint-report').textContent = '';
  $('repaint-btn').hidden = true;
  $('original-btn').disabled = true;
  $('export-content').options[1].disabled = true;
}

function updateHud(next) {
  const stats = viewer.inspectStats();
  $('hud-bar').hidden = false;
  $('hud-name').textContent = next.name;
  $('hud-type').textContent = next.type.toUpperCase() + (next.edited ? (isTr ? ' • DÜZENLENDİ' : ' • EDITED') : '');
  $('hud-tris').textContent = `▲ ${next.triangles.toLocaleString()} ${isTr ? 'Poligon' : 'Tris'}`;
  $('hud-verts').textContent = `• ${stats.vertices.toLocaleString()} Verts`;
  $('hud-meshes').textContent = `🧊 ${stats.meshes} Mesh`;

  const clipsCount = next.animations?.length || 0;
  if (stats.bones > 0 || clipsCount > 0) {
    $('hud-rig').hidden = false;
    $('hud-rig').textContent = `🦴 ${stats.bones} Bone · 🎬 ${clipsCount}`;
  } else {
    $('hud-rig').hidden = true;
  }

  const hasRig = viewer.hasSkeleton();
  $('skeleton-btn').hidden = !hasRig;
  if (!hasRig) {
    $('skeleton-btn').setAttribute('aria-pressed', 'false');
    viewer.setSkeleton(false);
  }

  // Suggest 50% polygon reduction target automatically
  $('reduce-target').value = String(Math.max(100, Math.round(next.triangles * 0.5)));
}

function commit(next) {
  const previous = [asset, original].filter(Boolean);
  original = null;
  show(next);
  for (const item of previous) {
    item.resources.dispose();
    disposeObject(item.object);
  }
  status(T.modelReady, 'success');
}

function show(next) {
  stopLaying();
  viewer.loadObject(next.object);
  cleanPaint();
  asset = next;
  $('empty').hidden = true;
  if ($('floating-top')) $('floating-top').hidden = false;
  $('quick-strip').hidden = false;

  for (const id of ['view-tools', 'mesh-tools', 'paint-tools', 'export-tools']) $(id).hidden = false;
  document.querySelectorAll('.b3d-need-model').forEach(el => { el.hidden = true; });

  $('undo-btn').hidden = !next.edited;
  $('export-content').options[0].text = next.edited ? T.editedOpt : T.origOpt;

  $('animation').replaceChildren(new Option(T.stopped, ''));
  (next.animations ?? []).forEach((c, i) => {
    $('animation').add(new Option(`${c.name || `Clip ${i + 1}`} · ${c.duration.toFixed(1)} s`, String(i)));
  });
  $('animation-row').hidden = !next.animations?.length;

  updateHud(next);
  extents.clear();
  $('export-content').value = 'original';
  if (!next.edited) $('format-select').value = firstFormat;
  updateExport();
  runMeshCheck(next);
}

const inMeshWorker = (action, parts, options, signal) =>
  workerJob('./mesh-worker.js', { action, parts, options }, {
    signal,
    transfer: parts.flatMap(part => Object.values(part).filter(ArrayBuffer.isView).map(view => view.buffer))
  });

async function runMeshCheck(source) {
  checkController?.abort();
  const { signal } = checkController = new AbortController();
  meshCheck = null;
  clearPrintCheck();
  highlight(null);
  $('problems-btn').hidden = true;
  $('mesh-check').dataset.kind = '';
  $('mesh-check').textContent = T.meshChecking;
  $('hud-health').dataset.health = '';
  $('hud-health').textContent = T.meshCheckingBadge;

  await new Promise(resolve => setTimeout(resolve, 50));
  if (signal.aborted) return;
  try {
    const result = await inMeshWorker('check', meshParts(source.object), undefined, signal);
    if (signal.aborted) return;
    meshCheck = result;
    const ok = result.volume > 0;
    $('mesh-check').textContent = describeMeshLocalized(result);
    $('mesh-check').dataset.kind = ok ? 'success' : 'error';
    $('hud-health').dataset.health = ok ? 'ok' : 'warn';
    $('hud-health').textContent = ok ? T.meshOkBadge : T.meshWarnBadge;
    $('problems-btn').hidden = !(result.badEdges.length || result.looseFaces.length);
    $('problems-partial').hidden = !result.partial;
    updateSize();
  } catch (error) {
    if (!signal.aborted) $('mesh-check').textContent = `${T.meshUnavail}${error.message}`;
  }
}

function highlight(which) {
  viewer.highlight(
    which === 'mesh'
      ? [{ faces: meshCheck.looseFaces, color: 0x3ee6ff, through: true, dots: true }, { edges: meshCheck.badEdges, color: 0xff3b5c, through: true }]
      : which === 'print'
        ? [{ faces: printResult.overhangFaces, color: 0xffd23e }, { faces: printResult.thinFaces, color: 0xff6fe0, dots: true }]
        : null,
    (which === 'mesh' ? meshCheck : printResult)?.origin
  );
  if (which && $('animation').value) {
    $('animation').value = '';
    viewer.loadObject(asset.object);
  }
  for (const [name, button, key] of [['mesh', 'problems-btn', 'problems-key'], ['print', 'print-show-btn', 'print-key']]) {
    $(button).setAttribute('aria-pressed', String(which === name));
    $(key).hidden = which !== name;
  }
}

for (const [name, button] of [['mesh', 'problems-btn'], ['print', 'print-show-btn']]) {
  $(button).onclick = () => highlight($(button).getAttribute('aria-pressed') === 'true' ? null : name);
}

function clearPrintCheck() {
  if ($('print-show-btn').getAttribute('aria-pressed') === 'true') highlight(null);
  printResult = null;
  $('print-check').textContent = '';
  $('print-show-btn').hidden = true;
}

const printScale = () => Number($('print-scale').value);
const sameScale = scale => { if (printScale() !== scale) throw new Error(T.sizeChanged); };

function needClosedMesh() {
  if (!meshCheck) throw new Error(T.waitMesh);
  if (!meshCheck.closed || meshCheck.inward === meshCheck.pieces) throw new Error(T.needClosed);
}

$('print-check-btn').onclick = () => job(async (signal, current) => {
  needClosedMesh();
  const scale = printScale(), minWall = Number($('min-wall').value);
  status(T.lookingPrint);
  clearPrintCheck();
  const result = await inMeshWorker('print', meshParts(asset.object), { scale, minWall }, signal);
  if (!current()) return;
  if (printScale() !== scale || Number($('min-wall').value) !== minWall) { status(T.sizeChanged, 'error'); return; }
  printResult = result;
  $('print-check').textContent = describePrint(result);
  const found = result.overhangFaces.length || result.thinFaces.length;
  $('print-show-btn').hidden = !found;
  if (found) highlight('print');
  status(T.printDone, 'success');
});
$('min-wall').oninput = clearPrintCheck;

const releaseGeometry = root => root.traverse(node => node.geometry?.dispose());

function replaceModel(source, object, triangles = source.triangles) {
  original ??= source;
  show({ ...source, object, animations: liveClips(object, source.animations), triangles, sourceBuffer: null, sourceJson: null, edited: true });
  releaseGeometry(source.object);
}

async function edit(action, options, describe, { precondition, verify } = {}) {
  await job(async (signal, current) => {
    precondition?.();
    const source = asset, { parts, apply } = editModel(source.object, action === 'flatten');
    const result = await inMeshWorker(action, parts, options, signal);
    if (!current() || asset !== source) return;
    if (result.report && !['collapsed', 'loosePieces', 'cut', 'turned', 'filledHoles'].some(name => result.report[name])) {
      status(describe(result), 'success');
      return;
    }
    const triangles = result.parts.reduce((sum, part) => sum + part.materialIds.length, 0);
    if (!triangles) throw new Error('Operation would remove the entire mesh.');
    const object = apply(result.parts, result.plane);
    await verify?.(object, signal);
    if (!current()) return;
    replaceModel(source, object, triangles);
    status(`${describe(result, triangles)} (${source.triangles.toLocaleString()} → ${triangles.toLocaleString()})`, 'success');
  });
}

$('repair-btn').onclick = () => {
  status(T.repairing);
  edit('repair', { small: Math.max(0, Number($('repair-size').value) || 0) / 100 }, result => `${isTr ? 'Tamir' : 'Repair'}: ${describeRepair(result.report)}.`);
};

document.querySelectorAll('[data-reduce-pct]').forEach(btn => {
  btn.addEventListener('click', () => {
    if (!asset) return;
    const pct = Number(btn.dataset.reducePct) / 100;
    $('reduce-target').value = String(Math.max(4, Math.round(asset.triangles * pct)));
  });
});

$('reduce-btn').onclick = () => {
  const target = Number($('reduce-target').value);
  status(T.reducing);
  edit('reduce', { target }, (_, triangles) => triangles > target * 1.01 ? T.reduceStopped : T.reducedOk);
};

$('orient-btn').onclick = () => job(async (signal, current) => {
  needClosedMesh();
  status(T.orienting);
  const source = asset, scale = printScale();
  const { down, turned, before, after, contact } = await inMeshWorker('orient', meshParts(source.object), { scale }, signal);
  if (!current() || asset !== source) return;
  sameScale(scale);
  if (!turned) { status(T.alreadyBest(before), 'success'); return; }
  replaceModel(source, turnModel(source.object, down));
  status(T.turnedOk(before, after, contact), 'success');
});

function stopLaying() {
  viewer?.pick(null);
  $('lay-btn').setAttribute('aria-pressed', 'false');
}

$('lay-btn').onclick = () => {
  if (!asset || working || exportBusy) return;
  if ($('lay-btn').getAttribute('aria-pressed') === 'true') { stopLaying(); status(T.cancelled); return; }
  $('animation').value = '';
  viewer.loadObject(asset.object);
  $('lay-btn').setAttribute('aria-pressed', 'true');
  status(T.pickFace);
  viewer.pick(picked => {
    stopLaying();
    job(async (signal, current) => {
      const source = asset, { down } = await inMeshWorker('lay', meshParts(source.object), picked, signal);
      if (!current() || asset !== source) return;
      if (down[1] < -1 + 1e-9) { status(T.alreadyOnBed, 'success'); return; }
      replaceModel(source, turnModel(source.object, down));
      status(T.pickedDone, 'success');
    });
  });
};

$('base-btn').onclick = () => {
  const scale = printScale(), height = Number($('base-height').value);
  status(T.cuttingBase);
  edit(
    'flatten',
    { height: height / scale },
    ({ contact }) => T.baseCutOk(area(contact * scale * scale / 100)),
    {
      precondition: needClosedMesh,
      verify: async (object, signal) => {
        if (!(await inMeshWorker('check', meshParts(object), undefined, signal)).closed) throw new Error(T.baseGapErr);
        sameScale(scale);
      }
    }
  );
};

$('undo-btn').onclick = () => {
  if (!original || working || exportBusy) return;
  const edited = asset.object;
  const format = $('format-select').value;
  show(original);
  $('format-select').value = format;
  updateExport();
  original = null;
  releaseGeometry(edited);
  status(T.undoDone, 'success');
};

// File & Batch Opening
async function openFiles(fileList) {
  const files = Array.from(fileList), models = files.filter(f => FORMATS.has(extension(f.name)));
  if (!models.length) { status(T.noModelFound, 'error'); return; }
  const primary = models[0];
  await job(async (signal, current) => {
    offerBatch(models, files);
    status(T.opening(primary.name));
    const next = await loadModel({ buffer: await primary.arrayBuffer(), name: primary.name, primaryFile: primary, files, signal });
    if (!current()) { next.resources.dispose(); disposeObject(next.object); return; }
    commit(next);
    if (models.length > 1) {
      activateTab('open');
      status(T.openedBatch(primary.name, models.length), 'success');
    }
  });
}

for (const option of $('format-select').options) {
  if (!PAINT_ONLY.has(option.value)) $('batch-format').add(new Option(option.text, option.value));
}

function offerBatch(models, files) {
  batch = models.length > 1 ? { models, files } : null;
  $('batch').hidden = !batch;
  $('batch-failed').replaceChildren();
  if (batch) $('batch-summary').textContent = T.batchSummary(models.length);
}

$('batch-format').onchange = () => { $('batch-height-row').hidden = !SIZED.has($('batch-format').value); };

$('batch-btn').onclick = () => batch && job(async (signal, current) => {
  const { models, files } = batch, format = $('batch-format').value;
  $('batch-failed').replaceChildren();
  const { converted, failed, warnings, archives } = await convertBatch(models, files, {
    format,
    height: Number($('batch-height').value),
    bed: printer()?.bed,
    ...compactOptions(),
    signal,
    onProgress: (index, name) => status(T.convertingN(index + 1, models.length, name)),
    onArchive: (bytes, number) => {
      if (current()) download(bytes, `bilwinapps-3d-${format}${number > 1 ? `-${number}` : ''}.zip`);
    }
  });
  if (!current()) return;
  for (const { name, reason } of [...failed, ...warnings]) {
    const item = document.createElement('li');
    item.textContent = `${name}: ${reason}`;
    $('batch-failed').append(item);
  }
  status(T.batchDone(converted, models.length, archives, Boolean(failed.length || warnings.length)), failed.length ? 'error' : 'success');
});

$('open-btn').onclick = () => $('picker').click();
$('empty-open-btn').onclick = e => { e.stopPropagation(); $('picker').click(); };
$('empty-card')?.addEventListener('click', e => {
  if (!e.target.closest('button')) $('picker').click();
});
$('folder-btn').onclick = () => $('folder-picker').click();
document.querySelectorAll('[data-open-trigger]').forEach(btn => {
  btn.addEventListener('click', () => $('picker').click());
});

for (const id of ['picker', 'folder-picker']) {
  $(id).onchange = () => {
    if ($(id).files?.length) openFiles($(id).files);
    $(id).value = '';
  };
}

$('url-form').onsubmit = event => { event.preventDefault(); openUrl($('model-url').value); };

async function openUrl(text) {
  await job(async (signal, current) => {
    status(T.resolvingUrl);
    const input = await importUrl(text, {
      signal,
      progress: bytes => { if (current()) status(T.downloadingMb((bytes / 1048576).toFixed(1))); }
    });
    const next = await loadModel({ ...input, signal });
    if (!current()) { next.resources.dispose(); disposeObject(next.object); return; }
    offerBatch([]);
    commit(next);
  });
}

$('cancel-btn').onclick = () => {
  controller?.abort();
  ++generation;
  controller = null;
  busy(false);
  status(T.cancelled);
};

// Drag and Drop
let dragDepth = 0;
addEventListener('dragenter', event => { event.preventDefault(); dragDepth++; $('drop-overlay').hidden = false; });
addEventListener('dragover', event => event.preventDefault());
addEventListener('dragleave', () => { if (--dragDepth <= 0) { dragDepth = 0; $('drop-overlay').hidden = true; } });
addEventListener('drop', event => {
  event.preventDefault();
  dragDepth = 0;
  $('drop-overlay').hidden = true;
  if (event.dataTransfer.files.length) {
    openFiles(event.dataTransfer.files);
  } else {
    const text = (event.dataTransfer.getData('text/uri-list') || event.dataTransfer.getData('text/plain'))
      .split('\n')
      .find(s => s.trim() && !s.startsWith('#'))?.trim();
    if (text) {
      $('model-url').value = text;
      openUrl(text);
    }
  }
});

function receiveLink() {
  try {
    const link = new URLSearchParams(location.hash.slice(1)), format = link.get('format'), text = link.get('url');
    if ([...$('batch-format').options].some(option => option.value === format)) {
      firstFormat = $('batch-format').value = format;
      $('batch-format').onchange();
      if (asset && !asset.edited) { $('format-select').value = format; updateExport(); }
    }
    if (text) {
      $('model-url').value = text;
      history.replaceState(null, '', location.pathname + location.search);
      status(T.linkReceived);
    }
  } catch { /* ignore invalid fragment */ }
}
receiveLink();
addEventListener('hashchange', receiveLink);

// View, Lighting & Camera Controls
for (const [id, method] of [['exposure', 'setExposure'], ['environment', 'setEnvIntensity'], ['direct', 'setDirectLight'], ['ambient', 'setAmbientLight']]) {
  $(id).oninput = e => viewer?.[method](Number(e.target.value));
}

const LIGHT_PRESETS = {
  studio: { exposure: 1.0, environment: 1.0, direct: 1.35, ambient: 0.7 },
  bright: { exposure: 1.35, environment: 1.5, direct: 2.1, ambient: 1.1 },
  dramatic: { exposure: 0.95, environment: 0.45, direct: 2.8, ambient: 0.25 }
};
document.querySelectorAll('[data-light-preset]').forEach(btn => {
  btn.addEventListener('click', () => {
    const p = LIGHT_PRESETS[btn.dataset.lightPreset];
    if (!p) return;
    for (const [k, v] of Object.entries(p)) {
      $(k).value = String(v);
      $(k).dispatchEvent(new Event('input'));
    }
  });
});

$('background').onchange = e => viewer?.setBackground(e.target.value);

for (const [id, method] of [['wireframe', 'setWireframe'], ['rotate', 'setAutoRotate'], ['grid-btn', 'setGrid'], ['skeleton-btn', 'setSkeleton']]) {
  $(id)?.addEventListener('click', () => {
    const on = $(id).getAttribute('aria-pressed') !== 'true';
    $(id).setAttribute('aria-pressed', String(on));
    viewer?.[method](on);
  });
}

$('reset').onclick = () => viewer?.resetCamera();

$('fullscreen-btn')?.addEventListener('click', async () => {
  try {
    if (!document.fullscreenElement) await shell.requestFullscreen();
    else await document.exitFullscreen();
  } catch {
    shell.classList.toggle('is-fullscreen');
  }
});

async function savePngRender(transparent = true) {
  if (!viewer || !asset) {
    // Allow sample or prompt file open if empty
    $('picker').click();
    return;
  }
  status(T.pngCapturing);
  const blob = await viewer.capturePng({ transparent });
  if (!blob) return;
  const file = `${baseName(asset.name)}-${transparent ? 'transparent' : 'studio'}.png`;
  download(blob, file, 'image/png');
  status(T.pngDone(file), 'success');
}

$('png-btn')?.addEventListener('click', () => savePngRender(true));
$('quick-png')?.addEventListener('click', () => savePngRender(true));
$('png-dock-btn')?.addEventListener('click', () => savePngRender(true));
$('png-bg-btn')?.addEventListener('click', () => savePngRender(false));

$('animation').onchange = e => {
  if (asset) {
    stopLaying();
    if (e.target.value) highlight(null);
    viewer.loadObject(asset.object);
    viewer.play(e.target.value === '' ? null : asset.animations[Number(e.target.value)]);
  }
};

// Multi-Color Paint (3MF)
function paletteInputs() {
  return [...$('palette').querySelectorAll('input')].map(i => [1, 3, 5].map(at => parseInt(i.value.slice(at, at + 2), 16) / 255));
}

async function generatePaint(usePalette = false) {
  if (!asset) return;
  const source = asset;
  await job(async (signal, current) => {
    status(T.readingTex);
    await new Promise(resolve => requestAnimationFrame(resolve));
    const input = makePaintInput(source.object), customPalette = usePalette ? paletteInputs() : undefined;
    status(T.tracingPaint);
    const result = await workerJob('./paint-worker.js', {
      ...input,
      options: {
        count: Number($('color-count').value),
        levels: Number($('paint-detail').value),
        strength: Number($('cleanup').value),
        palette: customPalette
      }
    }, { signal, transfer: paintTransfer(input) });

    if (!current() || asset !== source) return;
    const next = paintedScene(result);
    viewer.loadObject(next);
    cleanPaint();
    painted = result;
    paintRoot = next;
    extents.delete('painted');

    result.palette.forEach((color, i) => {
      const swatch = document.createElement('input');
      swatch.type = 'color';
      swatch.value = '#' + color.map(v => Math.round(v * 255).toString(16).padStart(2, '0')).join('');
      swatch.setAttribute('aria-label', `Color ${i + 1}`);
      $('palette').append(swatch);
    });

    $('repaint-btn').hidden = false;
    $('original-btn').disabled = false;
    $('export-content').options[1].disabled = false;
    $('export-content').value = 'painted';
    $('animation').value = '';
    updateExport();

    const r = result.report;
    $('paint-report').textContent = isTr
      ? `${result.palette.length} filament rengi · ${r.inputTriangles.toLocaleString()} → ${r.outputTriangles.toLocaleString()} poligon (${r.solver}). Boyalı 3MF olarak indirmeye hazır!`
      : `${result.palette.length} colors · ${r.inputTriangles.toLocaleString()} → ${r.outputTriangles.toLocaleString()} triangles (${r.solver}). Ready for Painted 3MF export!`;
    status(T.paintReady, 'success');
  });
}

$('paint-btn').onclick = () => generatePaint();
$('repaint-btn').onclick = () => generatePaint(true);
$('original-btn').onclick = () => { if (asset) viewer.loadObject(asset.object); };

const printer = () => printerById($('printer').value);
for (const item of PRINTERS) $('printer').add(new Option(item.name, item.id));

function updatePrinter() {
  const item = printer(), limit = colorLimit(item), count = $('color-count');
  count.max = String(limit);
  if (Number(count.value) > limit) count.value = String(limit);
  $('printer-note').textContent = colorAdvice(item, Number(count.value) || 0);
  $('printer-note').hidden = !item;
}

$('printer').onchange = () => {
  const item = printer();
  if (item) $('slicer-target').value = item.slicer;
  try { localStorage.setItem('bilwin3d_printer', $('printer').value); } catch { /* ignore */ }
  updatePrinter();
  updateSize();
};
$('color-count').addEventListener('input', updatePrinter);
try {
  const saved = localStorage.getItem('bilwin3d_printer');
  if (printerById(saved)) { $('printer').value = saved; $('slicer-target').value = printer().slicer; }
} catch { /* ignore */ }

// Print Sizing & Export
function modelExtent() {
  const mode = $('export-content').value === 'painted' && painted ? 'painted' : 'original';
  if (!extents.has(mode)) {
    if (mode === 'painted') extents.set(mode, bounds(painted.positions).extent);
    else {
      let extent = [0, 0, 0];
      try { extent = printExtent(asset.object); } catch { /* empty */ }
      extents.set(mode, extent);
    }
  }
  return extents.get(mode);
}

const millimeters = value => value >= 100 ? value.toFixed(0) : value >= 10 ? value.toFixed(1) : value.toFixed(2);
const tidyVolume = value => value.toLocaleString(isTr ? 'tr-TR' : 'en-US', { maximumSignificantDigits: 3 });
const tidy = value => String(Number(value.toPrecision(6)));

function updateSize(from) {
  if (!asset || $('scale-row').hidden || $('size-rows').hidden) return;
  const extent = modelExtent(), item = printer();
  if (from === 'height' && extent[1] > 0 && Number($('print-height').value) > 0) {
    $('print-scale').value = tidy(Number($('print-height').value) / extent[1]);
  }
  const scale = printScale(), valid = Number.isFinite(scale) && scale > 0;
  if (from) clearPrintCheck();
  if (from !== 'height' && valid && extent[1] > 0) $('print-height').value = tidy(extent[1] * scale);
  $('fit-btn').hidden = !item || !(extent[1] > 0);
  if (!valid) { $('print-size').textContent = T.enterScale; return; }

  const size = printSize(extent, scale);
  const vol = meshCheck?.volume > 0 ? tidyVolume(meshCheck.volume * scale ** 3 / 1000) : '';
  const text = T.printSizeLine(size.map(millimeters).join(' × '), vol);

  if (!item) $('print-size').textContent = `${text} ${T.choosePrinterFit}`;
  else if (fitsBed(size, item.bed)) $('print-size').textContent = `${text} ${T.fitsPrinter(item.name, item.bed.join(' × '))}`;
  else $('print-size').textContent = `${text} ${T.tooLargePrinter(item.name, item.bed.join(' × '), millimeters(extent[1] * fitScale(extent, item.bed)))}`;

  $('print-size').dataset.kind = item && !fitsBed(size, item.bed) ? 'error' : 'success';
}

$('print-height').oninput = () => updateSize('height');
$('print-scale').oninput = () => updateSize('scale');
$('print-ready').onchange = () => updateExport();
$('fit-btn').onclick = () => {
  const item = printer();
  if (!item || !asset) return;
  $('print-scale').value = tidy(fitScale(modelExtent(), item.bed) * 0.999);
  updateSize('scale');
};

const compactOptions = () => ({ maxTexture: Number($('max-texture').value), packGeometry: $('pack-geometry').checked });

function updateExport() {
  const mode = $('export-content').value, format = $('format-select').value;
  $('scale-row').hidden = !SIZED.has(format);
  $('compact-row').hidden = format !== 'glb-small';
  $('slicer-row').hidden = format !== '3mf' && format !== '3mf-parts';
  $('print-ready-row').hidden = format !== 'stl';
  $('depth-row').hidden = format !== '3mf-parts' && format !== 'stl-parts';
  $('size-rows').hidden = format === 'stl' && !$('print-ready').checked;

  const notesMap = isTr ? FORMAT_NOTES_TR : formatNotes;
  $('export-note').textContent = mode === 'geometry'
    ? T.geomSnapNote
    : (asset?.edited && mode === 'original' ? T.includesEdits : '') +
      (asset?.edited && format === 'glb' && mode === 'original' ? T.editedGlbNote : (notesMap[format] || formatNotes[format]));

  for (const option of $('format-select').options) {
    option.disabled = (mode === 'geometry' && option.value !== 'glb') || (PAINT_ONLY.has(option.value) && mode !== 'painted');
  }
  if ($('format-select').selectedOptions[0]?.disabled) {
    $('format-select').value = 'glb';
    updateExport();
    return;
  }
  updateSize();
}

$('export-content').onchange = () => {
  if ($('export-content').value === 'painted' && paintRoot) viewer.loadObject(paintRoot);
  if ($('export-content').value === 'original' && asset) viewer.loadObject(asset.object);
  updateExport();
};
$('format-select').onchange = updateExport;

async function runExport(overrideFormat = null) {
  if (!asset || working || exportBusy) return;
  if (overrideFormat) {
    if (PAINT_ONLY.has(overrideFormat) && !painted) {
      activateTab('paint');
      return;
    }
    $('export-content').value = PAINT_ONLY.has(overrideFormat) ? 'painted' : 'original';
    $('format-select').value = overrideFormat;
    updateExport();
  }
  exportBusy = true;
  busy(false);
  const source = asset, format = $('format-select').value, mode = $('export-content').value;
  const name = baseName(source.name), warnings = [];
  try {
    status(T.exportingAs(format.toUpperCase()));
    const payload = await exportModel(source, {
      format,
      mode,
      painted,
      paintedRoot: paintRoot,
      geometryRoot: viewer.currentModel,
      scale: printScale(),
      slicer: $('slicer-target').value,
      bed: printer()?.bed,
      depthMm: Number($('color-depth').value),
      printReady: $('print-ready').checked,
      name,
      onWarning: text => warnings.push(text),
      ...compactOptions()
    });
    const suffix = { '3mf-parts': '-parts', 'stl-parts': '-parts', 'glb-small': '-web' }[format] ?? '';
    const file = `${name}${mode !== 'original' ? '-' + mode : source.edited ? '-edited' : ''}${suffix}.${fileExtension(format)}`;
    download(payload, file);
    status(warnings.length ? T.exportWarn(file, warnings.join('; ')) : T.exportDone(file), warnings.length ? '' : 'success');
  } catch (e) {
    status(e.message, 'error');
  } finally {
    exportBusy = false;
    busy(false);
  }
}

$('download-btn').onclick = () => runExport();
$('quick-glb')?.addEventListener('click', () => runExport('glb'));
$('quick-glb-small')?.addEventListener('click', () => runExport('glb-small'));
$('quick-stl')?.addEventListener('click', () => runExport('stl'));

async function openSample() {
  await job(async (signal, current) => {
    status(T.openingSample);
    const name = 'unbothered-capybara.glb';
    const response = await fetch(`/static/samples/${name}`, { signal });
    if (!response.ok) throw new Error(T.sampleErr);
    const next = await loadModel({ buffer: await response.arrayBuffer(), name, signal });
    if (!current()) { next.resources.dispose(); disposeObject(next.object); return; }
    offerBatch([]);
    commit(next);
  });
}

$('sample-btn').onclick = e => { e.stopPropagation(); openSample(); };
$('sample-btn-dock')?.addEventListener('click', openSample);

updatePrinter();
updateExport();
