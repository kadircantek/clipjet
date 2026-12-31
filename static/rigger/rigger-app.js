// Bilwin Apps — Interactive Mixamo-Style 3D Auto-Rigger & Animation Studio Controller
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

import { loadModel } from '../studio3d/model-loader.js';
import { FORMATS, extension } from '../studio3d/input.js';
import { download } from '../studio3d/export.js';
import { RIG_TEMPLATES, BONE_LABELS_TR } from './rig-catalog.js';
import {
  boneListFromHierarchy,
  isLeafBone,
  applyHandPreset,
  findMirrorBone,
  IndependentJointMover,
  computeSkinWeights,
  createWeightHeatmapData
} from './skin-solver.js';
import {
  processAnimationClip,
  loadLibraryAnimation,
  loadCustomAnimationFile,
  exportRiggedGlb
} from './anim-export.js';

const $ = id => document.getElementById(id);
const shell = $('rig-shell');
const langCode = shell?.dataset.lang || 'en';
const isTr = langCode === 'tr';

const UI_15 = {
  es: { s1: '1. Personaje', s2: '2. Huesos', s3: '3. Animación', dropH2: 'Arrastra tu Personaje 3D para Auto-Rig', openBtn: '📂 Elegir Personaje (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig en 1 Clic', bindBtn: '⚡ Auto-Riggear y Animar →', dlBtn: '⬇ Descargar .GLB Animado' },
  pt: { s1: '1. Personagem', s2: '2. Ossos', s3: '3. Animação', dropH2: 'Arraste seu Personagem 3D para Auto-Rig', openBtn: '📂 Escolher Personagem (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig em 1 Clique', bindBtn: '⚡ Criar Auto-Rig e Animar →', dlBtn: '⬇ Baixar .GLB Animado' },
  de: { s1: '1. Charakter', s2: '2. Gelenke', s3: '3. Animation', dropH2: '3D-Charakter hier ablegen zum Auto-Riggen', openBtn: '📂 Charakter wählen (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 1-Klick Auto-Rig', bindBtn: '⚡ Charakter Riggen & Animieren →', dlBtn: '⬇ Animiertes .GLB Laden' },
  fr: { s1: '1. Modèle', s2: '2. Os', s3: '3. Animation', dropH2: 'Déposez votre Personnage 3D pour Auto-Rig', openBtn: '📂 Choisir un Modèle (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig en 1 Clic', bindBtn: '⚡ Rigger & Animer →', dlBtn: '⬇ Télécharger .GLB Animé' },
  id: { s1: '1. Karakter', s2: '2. Sendi', s3: '3. Animasi', dropH2: 'Tarik Karakter 3D ke Sini untuk Auto-Rig', openBtn: '📂 Pilih File Karakter (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig 1 Klik', bindBtn: '⚡ Auto-Rig & Animasi →', dlBtn: '⬇ Unduh .GLB Beranimasi' },
  ru: { s1: '1. Персонаж', s2: '2. Суставы', s3: '3. Анимация', dropH2: 'Перетащите 3D-персонажа для Авто-Рига', openBtn: '📂 Выбрать Персонажа (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Авто-Риг в 1 клик', bindBtn: '⚡ Создать Риг и Анимацию →', dlBtn: '⬇ Скачать .GLB с Анимацией' },
  ar: { s1: '1. الشخصية', s2: '2. المفاصل', s3: '3. الحركة', dropH2: 'اسحب شخصيتك ثلاثية الأبعاد هنا للتحريك التلقائي', openBtn: '📂 اختر ملف الشخصية (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 تحريك بنقرة واحدة', bindBtn: '⚡ ربط الهيكل العظمي والتحريك ←', dlBtn: '⬇ تحميل ملف .GLB المتحرك' },
  it: { s1: '1. Modello', s2: '2. Giunti', s3: '3. Animazione', dropH2: 'Trascina il tuo Personaggio 3D per Auto-Rig', openBtn: '📂 Scegli Personaggio (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig in 1 Clic', bindBtn: '⚡ Auto-Rig e Anima →', dlBtn: '⬇ Scarica .GLB Animato' },
  ja: { s1: '1. モデル', s2: '2. 関節配置', s3: '3. モーション', dropH2: '3Dキャラクターをドロップして自動リギング', openBtn: '📂 モデルを選択 (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 ワンクリック自動リグ', bindBtn: '⚡ 自動リグ＆アニメーションへ →', dlBtn: '⬇ アニメ付き .GLB を保存' },
  ko: { s1: '1. 캐릭터', s2: '2. 관절 정렬', s3: '3. 애니메이션', dropH2: '3D 캐릭터를 드롭하여 자동 리깅 시작', openBtn: '📂 캐릭터 파일 선택 (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 원클릭 자동 리깅', bindBtn: '⚡ 자동 리깅 및 애니메이션 →', dlBtn: '⬇ 애니메이션 .GLB 다운로드' },
  th: { s1: '1. ตัวละคร', s2: '2. ข้อต่อ', s3: '3. อนิเมชัน', dropH2: 'ลากไฟล์ตัวละคร 3D มาวางเพื่อผูกกระดูกอัตโนมัติ', openBtn: '📂 เลือกไฟล์ตัวละคร (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 ผูกกระดูกในคลิกเดียว', bindBtn: '⚡ ผูกกระดูกและเล่นอนิเมชัน →', dlBtn: '⬇ ดาวน์โหลด .GLB พร้อมท่าทาง' },
  vi: { s1: '1. Nhân vật', s2: '2. Khớp xương', s3: '3. Hoạt hình', dropH2: 'Kéo thả Nhân vật 3D vào đây để Auto-Rig', openBtn: '📂 Chọn Tệp Nhân Vật (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig 1 Nhấp', bindBtn: '⚡ Gắn Xương & Diễn Hoạt →', dlBtn: '⬇ Tải .GLB Đã Gắn Xương' },
  pl: { s1: '1. Postać', s2: '2. Stawy', s3: '3. Animacja', dropH2: 'Upuść Postać 3D tutaj, aby wykonać Auto-Rig', openBtn: '📂 Wybierz Postać (.meshy, GLB, FBX, OBJ)', quickBtn: '🦴 Auto-Rig 1 Kliknięciem', bindBtn: '⚡ Rigguj i Animuj →', dlBtn: '⬇ Pobierz Animowany .GLB' }
};
if (UI_15[langCode]) {
  const L = UI_15[langCode];
  const t1 = document.querySelector('.rig-tab[data-step="model"] span'); if (t1) t1.textContent = L.s1;
  const t2 = document.querySelector('.rig-tab[data-step="joints"] span'); if (t2) t2.textContent = L.s2;
  const t3 = document.querySelector('.rig-tab[data-step="animate"] span'); if (t3) t3.textContent = L.s3;
  const h2 = document.querySelector('#rig-empty-card h2'); if (h2) h2.textContent = L.dropH2;
  if ($('rig-open-btn')) $('rig-open-btn').textContent = L.openBtn;
  if ($('rig-empty-open-btn')) $('rig-empty-open-btn').textContent = L.openBtn;
  if ($('quick-rig-btn')) $('quick-rig-btn').textContent = L.quickBtn;
  if ($('bind-rig-btn')) $('bind-rig-btn').textContent = L.bindBtn;
  if ($('export-rigged-glb-btn')) $('export-rigged-glb-btn').textContent = L.dlBtn;
}

const T = isTr ? {
  ready: 'Karakter (.meshy, GLB, FBX, OBJ) yüklemeye veya örnek karakter seçmeye hazır.',
  opening: n => `${n} yükleniyor…`,
  loadingSample: n => `${n} örnek karakteri açılıyor…`,
  loadingRig: 'İskelet şablonu hizalanıyor…',
  modelLoaded: 'Karakter sahneye yerleştirildi! Eklemleri sürükleyip ayarlayabilir veya doğrudan "Karakteri Rigle" diyebilirsiniz.',
  rigging: 'Kemik ağırlıkları (skin weights) hesaplanıyor ve iskelet bağlanıyor…',
  riggedOk: (bones, verts) => `✅ Rigleme tamamlandı! (${bones} kemik, ${verts.toLocaleString('tr-TR')} vertex). Animasyon oynatılıyor!`,
  loadingAnim: n => `Animasyon yükleniyor: ${n}…`,
  playingAnim: n => `🎬 Oynatılıyor: ${n}`,
  importingAnim: n => `Dış animasyon okunuyor: ${n}…`,
  importedAnimOk: n => `✅ Dış animasyon eklendi ve oynatılıyor: ${n}`,
  exportingGlb: c => `${c} animasyonlu Rigli .GLB paketi hazırlanıyor…`,
  exportedOk: f => `✅ İndirildi: ${f} (Unity, Unreal, Blender & Godot uyumlu)`,
  noClipsSelected: 'Lütfen dışa aktarmak için en az 1 animasyon işaretleyin.',
  noModelErr: 'Desteklenen 3D karakter dosyası bulunamadı (.meshy, GLB, glTF, FBX, OBJ, DAE, STL, PLY).',
  jointHover: name => `Eklem: ${BONE_LABELS_TR[name] || name} (Sürükleyerek taşı)`,
  undoOk: 'Son eklem değişikliği geri alındı.',
  resetJointsOk: 'İskelet eklemleri varsayılan konuma sıfırlandı.',
  autoFitOk: 'İskelet karakter boyuna otomatik hizalandı.',
  pngDone: f => `📸 Şeffaf PNG indirildi: ${f}`
} : {
  ready: 'Ready to open a 3D character (.meshy, GLB, FBX, OBJ) or load a sample.',
  opening: n => `Loading ${n}…`,
  loadingSample: n => `Loading ${n} sample character…`,
  loadingRig: 'Aligning skeleton template…',
  modelLoaded: 'Character placed on floor! Fine-tune joints by dragging or click "Auto-Rig Character" right away.',
  rigging: 'Computing geodesic/category skin weights and binding skeleton…',
  riggedOk: (bones, verts) => `✅ Auto-Rig complete! (${bones} bones, ${verts.toLocaleString('en-US')} vertices). Playing animation!`,
  loadingAnim: n => `Loading animation: ${n}…`,
  playingAnim: n => `🎬 Playing: ${n}`,
  importingAnim: n => `Importing custom animation: ${n}…`,
  importedAnimOk: n => `✅ Custom animation imported & playing: ${n}`,
  exportingGlb: c => `Packaging Rigged .GLB with ${c} animation(s)…`,
  exportedOk: f => `✅ Downloaded: ${f} (Ready for Unity, Unreal, Blender & Godot)`,
  noClipsSelected: 'Select at least 1 animation to bundle into the exported GLB.',
  noModelErr: 'No supported 3D file found (.meshy, GLB, glTF, FBX, OBJ, DAE, STL, PLY).',
  jointHover: name => `Joint: ${name} (Drag on model to reposition)`,
  undoOk: 'Undid last joint adjustment.',
  resetJointsOk: 'Skeleton joints reset to template pose.',
  autoFitOk: 'Skeleton auto-fitted to character height.',
  pngDone: f => `📸 Transparent PNG saved: ${f}`
};

const gltfLoader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);

// Scene & WebGL Setup
const viewport = $('rig-viewport');
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
viewport.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const bgColor = '#101528';
scene.background = new THREE.Color(bgColor);

const pmrem = new THREE.PMREMGenerator(renderer);
const room = new RoomEnvironment();
scene.environment = pmrem.fromScene(room, 0.04).texture;
pmrem.dispose();
room.dispose?.();

const camera = new THREE.PerspectiveCamera(42, 1, 0.01, 200);
camera.position.set(0, 1.25, 3.4);

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.target.set(0, 0.9, 0);

const hemi = new THREE.HemisphereLight(0xffffff, 0x1e293b, 0.85);
const dir1 = new THREE.DirectionalLight(0xffffff, 1.45);
dir1.position.set(3, 5, 4);
const dir2 = new THREE.DirectionalLight(0x38bdf8, 0.5);
dir2.position.set(-3, 2.5, -3);
scene.add(hemi, dir1, dir2);

const gridHelper = new THREE.GridHelper(6, 20, 0x6366f1, 0x243052);
scene.add(gridHelper);

function resize() {
  const w = Math.max(1, viewport.clientWidth), h = Math.max(1, viewport.clientHeight);
  renderer.setSize(w, h);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(viewport);
resize();

// Application State
let currentRigKey = 'human';
let modelName = 'character';
let extractedParts = []; // [{ geometry, material, name }]
let modelBounds = { height: 1.83, width: 0.6, depth: 0.4 };

let staticMeshGroup = new THREE.Group();
let skeletonContainer = new THREE.Group();
let editableArmature = null;
let editableBones = [];
let editSkeletonHelper = null;
let jointSpheres = []; // [{ mesh, bone, baseRadius }]
let jointGroup = new THREE.Group();
const jointMover = new IndependentJointMover();
let undoStack = [];

let isRigged = false;
let riggedGroup = null;
let skinnedMeshes = [];
let originalMaterials = [];
let heatmapMaterials = [];
let showHeatmap = false;
let showBones = true;
let showWireframe = false;
let boundSkeletonHelper = null;
let appliedSkeletonScale = 1.0;

let mixer = null;
let activeAction = null;
let activeAnimId = null;
let isPaused = false;
let playSpeed = 1.0;
let customAnimations = []; // [{ id, name, rawClip }]
let selectedExportIds = new Set();

scene.add(staticMeshGroup, skeletonContainer, jointGroup);

// Render Loop
const clock = new THREE.Clock();
renderer.setAnimationLoop(() => {
  const dt = Math.min(0.05, clock.getDelta());
  if (mixer && !isPaused) {
    mixer.update(dt * playSpeed);
    if (activeAction) {
      const clip = activeAction.getClip();
      if (clip && clip.duration > 0 && $('anim-scrub') && document.activeElement !== $('anim-scrub')) {
        $('anim-scrub').value = String(Math.round((activeAction.time / clip.duration) * 100));
      }
    }
  }
  controls.update();
  renderer.render(scene, camera);
});

function setStatus(msg, kind = '') {
  $('rig-status-text').textContent = msg;
  $('rig-status').dataset.kind = kind;
}

// Stepper Navigation
function activateStep(step) {
  document.querySelectorAll('.rig-tab').forEach(b => {
    const on = b.dataset.step === step;
    b.classList.toggle('active', on);
    b.setAttribute('aria-selected', String(on));
  });
  document.querySelectorAll('.rig-panel').forEach(p => {
    p.hidden = p.id !== `rig-panel-${step}`;
  });

  if (step === 'joints' && extractedParts.length > 0 && isRigged) {
    // Switching back to joint editing restores editable static view
    enterJointEditMode();
  }
}

document.querySelectorAll('.rig-tab').forEach(b => {
  b.addEventListener('click', () => activateStep(b.dataset.step));
});

// Clean Geometry Extraction & Floor Normalization
function clearParts() {
  for (const p of extractedParts) {
    p.geometry.dispose();
    [].concat(p.material).forEach(m => m?.dispose?.());
  }
  extractedParts = [];
  staticMeshGroup.clear();
  clearRiggedOutput();
}

function clearRiggedOutput() {
  if (mixer) { mixer.stopAllAction(); mixer = null; activeAction = null; }
  if (boundSkeletonHelper) { scene.remove(boundSkeletonHelper); boundSkeletonHelper.dispose?.(); boundSkeletonHelper = null; }
  if (riggedGroup) {
    scene.remove(riggedGroup);
    for (const sm of skinnedMeshes) sm.geometry.dispose();
    for (const hm of heatmapMaterials) hm?.material?.dispose?.();
    riggedGroup = null;
  }
  skinnedMeshes = [];
  originalMaterials = [];
  heatmapMaterials = [];
  isRigged = false;
  showHeatmap = false;
  $('heatmap-btn')?.setAttribute('aria-pressed', 'false');
}

function rebuildStaticPreviewAndBounds() {
  staticMeshGroup.clear();
  const box = new THREE.Box3();
  for (const p of extractedParts) {
    p.geometry.computeBoundingBox();
    box.union(p.geometry.boundingBox);
  }
  if (!box.isEmpty()) {
    const center = box.getCenter(new THREE.Vector3());
    const dx = -center.x, dy = -box.min.y, dz = -center.z;
    for (const p of extractedParts) {
      p.geometry.translate(dx, dy, dz);
      p.geometry.computeBoundingBox();
      p.geometry.computeBoundingSphere();
    }
    const size = box.getSize(new THREE.Vector3());
    modelBounds = { height: Math.max(size.y, 0.01), width: size.x, depth: size.z };
  }

  let tris = 0, verts = 0;
  for (const p of extractedParts) {
    const mat = Array.isArray(p.material) ? p.material : [p.material];
    mat.forEach(m => { if (m) m.wireframe = showWireframe; });
    const mesh = new THREE.Mesh(p.geometry, p.material);
    mesh.name = p.name;
    staticMeshGroup.add(mesh);
    verts += p.geometry.attributes.position.count;
    tris += (p.geometry.index ? p.geometry.index.count : p.geometry.attributes.position.count) / 3;
  }

  $('rig-hud').hidden = false;
  $('rig-hud-name').textContent = modelName;
  $('rig-hud-tris').textContent = `▲ ${Math.round(tris).toLocaleString()} ${isTr ? 'Poligon' : 'Tris'}`;
  $('rig-hud-verts').textContent = `• ${verts.toLocaleString()} Verts`;
}

function normalizeModelHeightToTemplate() {
  const targetH = RIG_TEMPLATES[currentRigKey].nativeHeight;
  if (modelBounds.height > 0.001 && Math.abs(modelBounds.height - targetH) > 0.02) {
    const s = targetH / modelBounds.height;
    for (const p of extractedParts) {
      p.geometry.scale(s, s, s);
    }
    rebuildStaticPreviewAndBounds();
  }
}

function frameCameraOnModel(activeClip = null) {
  const h = modelBounds.height || 1.8;
  const w = modelBounds.width || 0.6;
  const d = modelBounds.depth || 0.4;

  // Base bounding box from rest mesh
  const box = new THREE.Box3(
    new THREE.Vector3(-w * 0.52, 0, -d * 0.52),
    new THREE.Vector3(w * 0.52, h, d * 0.52)
  );

  // Expand box by live bone positions + full animation clip root/hips trajectory envelope!
  if (isRigged && riggedGroup) {
    riggedGroup.updateMatrixWorld(true);
    const pad = Math.max(h, w, d) * 0.28;
    const bp = new THREE.Vector3();
    riggedGroup.traverse(obj => {
      if (obj.isBone && obj.name !== 'root') {
        obj.getWorldPosition(bp);
        box.expandByPoint(new THREE.Vector3(bp.x - pad, bp.y - pad * 0.5, bp.z - pad));
        box.expandByPoint(new THREE.Vector3(bp.x + pad, bp.y + pad * 0.65, bp.z + pad));
      }
    });
  }

  const clipToMeasure = activeClip || (activeAction ? activeAction.getClip() : null);
  if (clipToMeasure?.tracks) {
    for (const tr of clipToMeasure.tracks) {
      if (tr.name.includes('.position') && tr.values?.length >= 3) {
        let minY = Infinity, maxY = -Infinity;
        for (let i = 1; i < tr.values.length; i += 3) {
          if (tr.values[i] < minY) minY = tr.values[i];
          if (tr.values[i] > maxY) maxY = tr.values[i];
        }
        if (Number.isFinite(maxY)) {
          box.expandByPoint(new THREE.Vector3(0, maxY + h * 0.62, 0));
          box.expandByPoint(new THREE.Vector3(0, Math.min(0, minY), 0));
        }
      }
    }
  }

  const center = box.getCenter(new THREE.Vector3());
  const size = box.getSize(new THREE.Vector3());
  const radius = Math.max(size.length() * 0.5, 0.4);
  const vFov = (camera.fov * Math.PI) / 180;
  const hFov = 2 * Math.atan(Math.tan(vFov * 0.5) * Math.max(camera.aspect, 0.5));
  const minFov = Math.min(vFov, hFov);
  const dist = (radius / Math.sin(minFov * 0.5)) * 1.18;

  const sideOffset = currentRigKey === 'fox' ? dist * 0.36 : (currentRigKey === 'dragon' ? dist * 0.18 : 0);
  controls.target.copy(center);
  camera.position.set(center.x + sideOffset, center.y + size.y * 0.12, center.z + dist);
  camera.near = Math.max(0.01, radius / 500);
  camera.far = dist + radius * 60;
  camera.updateProjectionMatrix();
  controls.update();
}

function ingestThreeObject(rootObj, name, isBuiltInSample = false) {
  clearParts();
  modelName = (name || 'character').replace(/\.[^.]+$/, '');
  rootObj.updateWorldMatrix(true, true);

  rootObj.traverse(child => {
    if (!child.isMesh || !child.geometry?.attributes?.position) return;
    const src = child.geometry;
    const geom = new THREE.BufferGeometry();
    if (src.index) geom.setIndex(src.index.clone());
    if (src.groups?.length) geom.groups = src.groups.map(g => ({ ...g }));

    for (const key of ['position', 'normal', 'uv', 'uv1', 'uv2', 'color']) {
      const attr = src.attributes[key];
      if (!attr) continue;
      if (attr.isInterleavedBufferAttribute) {
        const arr = new Float32Array(attr.count * attr.itemSize);
        const getters = ['getX', 'getY', 'getZ', 'getW'];
        for (let i = 0; i < attr.count; i++) {
          for (let c = 0; c < attr.itemSize; c++) arr[i * attr.itemSize + c] = attr[getters[c]](i);
        }
        geom.setAttribute(key, new THREE.BufferAttribute(arr, attr.itemSize));
      } else {
        geom.setAttribute(key, attr.clone());
      }
    }

    geom.applyMatrix4(child.matrixWorld);
    if (!geom.attributes.normal) geom.computeVertexNormals();

    const cloneMat = m => {
      if (!m) return new THREE.MeshStandardMaterial({ color: 0x94a3b8, roughness: 0.6 });
      const cm = m.clone();
      cm.transparent = true;
      cm.opacity = Number($('mesh-opacity')?.value || 0.88);
      return cm;
    };
    const material = Array.isArray(child.material) ? child.material.map(cloneMat) : cloneMat(child.material);
    extractedParts.push({ geometry: geom, material, name: child.name || `Mesh_${extractedParts.length}` });
  });

  if (!extractedParts.length) throw new Error(T.noModelErr);

  rebuildStaticPreviewAndBounds();
  if (!isBuiltInSample) normalizeModelHeightToTemplate();
  frameCameraOnModel();

  $('rig-empty').hidden = true;
  $('rig-floating-top').hidden = false;
  $('quick-rig-bar').hidden = false;
  document.querySelectorAll('.rig-need-model').forEach(el => { el.hidden = true; });
  $('joint-controls').hidden = false;
}

// Load & Build Editable Skeleton + Interactive 3D Joint Spheres
async function loadSkeletonForCurrentTemplate() {
  const tpl = RIG_TEMPLATES[currentRigKey];
  setStatus(T.loadingRig);

  if (editSkeletonHelper) { scene.remove(editSkeletonHelper); editSkeletonHelper.dispose?.(); editSkeletonHelper = null; }
  skeletonContainer.clear();
  jointGroup.clear();
  jointSpheres = [];
  undoStack = [];
  $('undo-joint-btn').disabled = true;

  $('hand-preset-row').hidden = !tpl.hasHands;

  const gltf = await gltfLoader.loadAsync(tpl.skeletonUrl);
  let armSrc = null;
  gltf.scene.traverse(c => {
    if (c.isBone && !armSrc) armSrc = c.parent || c;
  });
  if (!armSrc) throw new Error('Invalid skeleton template');

  editableArmature = armSrc.clone(true);
  if (tpl.hasHands) {
    applyHandPreset(editableArmature, $('hand-preset').value);
  }
  editableArmature.position.set(0, 0, 0);
  editableArmature.scale.set(1, 1, 1);
  skeletonContainer.add(editableArmature);

  // Auto-fit scale to model height
  const autoScale = extractedParts.length
    ? Math.min(2.5, Math.max(0.3, modelBounds.height / tpl.nativeHeight))
    : 1.0;
  $('skel-scale').value = String(Math.round(autoScale * 100));
  $('skel-scale-val').textContent = `${Math.round(autoScale * 100)}%`;
  $('skel-offset-y').value = '0';
  $('skel-offset-z').value = '0';
  applySkeletonTransformSliders();

  editableBones = boneListFromHierarchy(editableArmature);
  jointMover.enabled = $('indep-joints').checked;
  jointMover.captureRestPose(editableBones);

  editSkeletonHelper = new THREE.SkeletonHelper(editableArmature);
  editSkeletonHelper.material.depthTest = false;
  editSkeletonHelper.material.linewidth = 2;
  editSkeletonHelper.renderOrder = 10;
  editSkeletonHelper.visible = showBones;
  scene.add(editSkeletonHelper);

  buildJointSpheres();
  $('rig-hud-bones').textContent = `🦴 ${editableBones.length} ${isTr ? 'Kemik' : 'Bones'}`;
}

const FINGER_KW = ['thumb', 'index', 'middle', 'ring', 'pinky', 'feather', 'toe'];

function buildJointSpheres() {
  jointGroup.clear();
  jointSpheres = [];
  const hideFingers = !$('show-finger-joints')?.checked;

  for (const bone of editableBones) {
    if (bone.name === 'root' || isLeafBone(bone)) continue;
    const lower = (bone.name || '').toLowerCase();
    const isSmall = FINGER_KW.some(k => lower.includes(k));
    if (isSmall && hideFingers) continue;

    let color = 0x22d3ee; // Cyan center
    if (lower.endsWith('_l') || lower.includes('_l_')) color = 0x818cf8; // Indigo left
    else if (lower.endsWith('_r') || lower.includes('_r_')) color = 0x34d399; // Emerald right

    const radius = isSmall ? 0.013 : 0.026;
    const geom = new THREE.SphereGeometry(radius, 14, 14);
    const mat = new THREE.MeshBasicMaterial({
      color,
      depthTest: false,
      transparent: true,
      opacity: 0.92
    });
    const sphere = new THREE.Mesh(geom, mat);
    sphere.renderOrder = 15;
    sphere.userData = { bone, defaultColor: color, isSmall };
    jointGroup.add(sphere);
    jointSpheres.push({ mesh: sphere, bone, baseRadius: radius });
  }
  syncJointSpheres();
}

function syncJointSpheres() {
  if (!editableArmature) return;
  editableArmature.updateWorldMatrix(true, true);
  const scaleFactor = Math.max(0.4, (modelBounds.height || 1.8) / 1.83);
  for (const item of jointSpheres) {
    item.bone.getWorldPosition(item.mesh.position);
    const s = item.mesh.userData.hovered ? scaleFactor * 1.38 : scaleFactor;
    item.mesh.scale.setScalar(s);
  }
}

function applySkeletonTransformSliders() {
  if (!editableArmature) return;
  const s = Number($('skel-scale').value || 100) / 100;
  const oy = Number($('skel-offset-y').value || 0);
  const oz = Number($('skel-offset-z').value || 0);
  editableArmature.scale.setScalar(s);
  editableArmature.position.set(0, oy, oz);
  syncJointSpheres();
}

function enterJointEditMode() {
  clearRiggedOutput();
  staticMeshGroup.visible = true;
  skeletonContainer.visible = true;
  jointGroup.visible = showBones;
  if (editSkeletonHelper) editSkeletonHelper.visible = showBones;
  setMeshOpacity(Number($('mesh-opacity').value || 0.88));
  syncJointSpheres();
}

function setMeshOpacity(alpha) {
  staticMeshGroup.traverse(c => {
    if (!c.isMesh) return;
    [].concat(c.material).forEach(m => {
      if (!m) return;
      m.transparent = alpha < 0.99;
      m.opacity = alpha;
      m.needsUpdate = true;
    });
  });
}

// Interactive 3D Joint Raycast & Midpoint Dragging
let draggingJoint = null;
let dragMirrorBone = null;
let hoveredSphere = null;
const raycaster = new THREE.Raycaster();

function findNearestJointOnScreen(clientX, clientY) {
  if (!jointGroup.visible || isRigged || !jointSpheres.length) return null;
  const rect = renderer.domElement.getBoundingClientRect();
  let best = null, bestPx = 22; // 22px screen grab radius
  const proj = new THREE.Vector3();

  for (const item of jointSpheres) {
    proj.copy(item.mesh.position).project(camera);
    if (proj.z < -1 || proj.z > 1) continue;
    const sx = (proj.x * 0.5 + 0.5) * rect.width + rect.left;
    const sy = (-proj.y * 0.5 + 0.5) * rect.height + rect.top;
    const d = Math.hypot(sx - clientX, sy - clientY);
    if (d < bestPx) {
      bestPx = d;
      best = item;
    }
  }
  return best;
}

function pushUndoSnapshot() {
  if (!editableBones.length) return;
  const snap = editableBones.map(b => ({ bone: b, pos: b.position.clone(), quat: b.quaternion.clone() }));
  undoStack.push(snap);
  if (undoStack.length > 40) undoStack.shift();
  $('undo-joint-btn').disabled = false;
}

function popUndoSnapshot() {
  const snap = undoStack.pop();
  if (!snap) return;
  for (const item of snap) {
    item.bone.position.copy(item.pos);
    item.bone.quaternion.copy(item.quat);
  }
  syncJointSpheres();
  $('undo-joint-btn').disabled = undoStack.length === 0;
  setStatus(T.undoOk);
}

function pointerToNdc(e) {
  const rect = renderer.domElement.getBoundingClientRect();
  return new THREE.Vector2(
    ((e.clientX - rect.left) / rect.width) * 2 - 1,
    -((e.clientY - rect.top) / rect.height) * 2 + 1
  );
}

function moveDraggedJointToPointer(e) {
  if (!draggingJoint?.bone?.parent) return;
  const bone = draggingJoint.bone;
  raycaster.setFromCamera(pointerToNdc(e), camera);

  // Temporarily ensure DoubleSide on static meshes so entry+exit midpoint works!
  const prevSides = [];
  staticMeshGroup.traverse(c => {
    if (c.isMesh) {
      [].concat(c.material).forEach(m => {
        if (m) { prevSides.push([m, m.side]); m.side = THREE.DoubleSide; }
      });
    }
  });
  const hits = raycaster.intersectObjects(staticMeshGroup.children, true);
  for (const [m, s] of prevSides) m.side = s;

  let targetWorld = null;
  if (hits.length >= 2 && $('snap-volume').checked) {
    targetWorld = hits[0].point.clone().add(hits[hits.length - 1].point).multiplyScalar(0.5);
  } else if (hits.length === 1 && $('snap-volume').checked) {
    targetWorld = hits[0].point.clone();
  } else {
    const curWorld = new THREE.Vector3();
    bone.getWorldPosition(curWorld);
    const camDir = new THREE.Vector3();
    camera.getWorldDirection(camDir);
    const plane = new THREE.Plane().setFromNormalAndCoplanarPoint(camDir, curWorld);
    targetWorld = new THREE.Vector3();
    if (!raycaster.ray.intersectPlane(plane, targetWorld)) return;
  }

  const localPos = targetWorld.clone();
  bone.parent.worldToLocal(localPos);
  bone.position.copy(localPos);
  bone.updateWorldMatrix(true, true);

  if (dragMirrorBone?.parent) {
    const mirroredWorld = new THREE.Vector3(-targetWorld.x, targetWorld.y, targetWorld.z);
    dragMirrorBone.parent.worldToLocal(mirroredWorld);
    dragMirrorBone.position.copy(mirroredWorld);
    dragMirrorBone.updateWorldMatrix(true, true);
  }

  jointMover.applyDuringDrag(bone, dragMirrorBone);
  syncJointSpheres();
}

renderer.domElement.addEventListener('pointerdown', e => {
  if (e.button !== 0 || isRigged) return;
  const hit = findNearestJointOnScreen(e.clientX, e.clientY);
  if (!hit) return;

  pushUndoSnapshot();
  draggingJoint = hit;
  jointMover.enabled = $('indep-joints').checked;
  dragMirrorBone = $('mirror-joints').checked ? findMirrorBone(hit.bone, editableBones) : null;
  jointMover.beginDrag(hit.bone, dragMirrorBone);

  controls.enabled = false;
  renderer.domElement.setPointerCapture(e.pointerId);
  moveDraggedJointToPointer(e);
});

renderer.domElement.addEventListener('pointermove', e => {
  if (draggingJoint) {
    moveDraggedJointToPointer(e);
    return;
  }
  if (isRigged) {
    renderer.domElement.style.cursor = '';
    return;
  }
  const hit = findNearestJointOnScreen(e.clientX, e.clientY);
  if (hoveredSphere && hoveredSphere !== hit?.mesh) {
    hoveredSphere.userData.hovered = false;
    hoveredSphere.material.color.setHex(hoveredSphere.userData.defaultColor);
    hoveredSphere = null;
  }
  if (hit) {
    hoveredSphere = hit.mesh;
    hoveredSphere.userData.hovered = true;
    hoveredSphere.material.color.setHex(0xfbbf24);
    renderer.domElement.style.cursor = 'grab';
    $('joint-hover-pill').hidden = false;
    $('joint-hover-pill').textContent = T.jointHover(hit.bone.name);
  } else {
    renderer.domElement.style.cursor = '';
    $('joint-hover-pill').hidden = true;
  }
  syncJointSpheres();
});

renderer.domElement.addEventListener('pointerup', e => {
  if (!draggingJoint) return;
  jointMover.finalizeDrag(draggingJoint.bone, dragMirrorBone);
  syncJointSpheres();
  draggingJoint = null;
  dragMirrorBone = null;
  controls.enabled = true;
  try { renderer.domElement.releasePointerCapture(e.pointerId); } catch { /* ignore */ }
});

// Core Auto-Rig & Skin Weight Binding Pipeline
async function runAutoRig() {
  if (!extractedParts.length || !editableArmature) return;
  setStatus(T.rigging);
  await new Promise(r => setTimeout(r, 30)); // allow UI status repaint

  clearRiggedOutput();
  const tpl = RIG_TEMPLATES[currentRigKey];

  // Clone editableArmature and bake its container scale/offset directly into bone local positions
  editableArmature.updateWorldMatrix(true, true);
  const s = editableArmature.scale.x;
  const off = editableArmature.position.clone();
  appliedSkeletonScale = s;

  const boundArmature = editableArmature.clone(true);
  boundArmature.scale.set(1, 1, 1);
  boundArmature.position.set(0, 0, 0);

  const boundBones = boneListFromHierarchy(boundArmature);
  for (const b of boundBones) {
    b.position.multiplyScalar(s);
  }
  if (boundBones[0]) {
    boundBones[0].position.add(off);
  }
  boundArmature.updateWorldMatrix(true, true);

  const rootBone = boundBones[0];
  const bindingSkeleton = new THREE.Skeleton(boundBones);

  riggedGroup = new THREE.Group();
  riggedGroup.name = `${modelName}_Rigged`;
  riggedGroup.add(rootBone);
  riggedGroup.updateMatrixWorld(true);

  let totalVerts = 0;
  extractedParts.forEach((part, idx) => {
    const geom = part.geometry.clone();
    totalVerts += geom.attributes.position.count;

    const { skinIndices, skinWeights } = computeSkinWeights(geom, boundBones, {
      rigType: currentRigKey,
      trackingBoneName: tpl.trackingBone,
      headCorrection: $('head-fix').checked,
      sideGuard: true
    });

    geom.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(skinIndices, 4));
    geom.setAttribute('skinWeight', new THREE.Float32BufferAttribute(skinWeights, 4));

    const restoreOpaque = m => {
      const cm = m.clone();
      cm.transparent = false;
      cm.opacity = 1.0;
      cm.wireframe = showWireframe;
      return cm;
    };
    const mat = Array.isArray(part.material) ? part.material.map(restoreOpaque) : restoreOpaque(part.material);
    originalMaterials.push(mat);
    heatmapMaterials.push(createWeightHeatmapData(geom));

    const sm = new THREE.SkinnedMesh(geom, mat);
    sm.name = part.name || `SkinnedMesh_${idx}`;
    sm.frustumCulled = false;
    riggedGroup.add(sm);
    riggedGroup.updateMatrixWorld(true);
    sm.bind(bindingSkeleton);
    skinnedMeshes.push(sm);
  });

  scene.add(riggedGroup);

  boundSkeletonHelper = new THREE.SkeletonHelper(rootBone);
  boundSkeletonHelper.material.depthTest = false;
  boundSkeletonHelper.renderOrder = 12;
  boundSkeletonHelper.visible = showBones;
  scene.add(boundSkeletonHelper);

  // Hide unrigged preview & joint handles
  staticMeshGroup.visible = false;
  skeletonContainer.visible = false;
  jointGroup.visible = false;
  if (editSkeletonHelper) editSkeletonHelper.visible = false;
  $('joint-hover-pill').hidden = true;

  isRigged = true;
  mixer = new THREE.AnimationMixer(riggedGroup);

  populateAnimationLibraryUI();
  activateStep('animate');
  setStatus(T.riggedOk(boundBones.length, totalVerts), 'success');

  // Auto-play Walk or first animation so user immediately sees their rigged character moving!
  const firstAnim = tpl.animations.find(a => a.id === 'walk') || tpl.animations[0];
  if (firstAnim) {
    await playLibraryAnimation(firstAnim.id);
  }
}

// Animation Library Grid, Playback, Warping & Multi-Clip Export
function allAvailableAnimations() {
  const tpl = RIG_TEMPLATES[currentRigKey];
  const lib = tpl.animations.map(a => ({
    ...a,
    label: isTr ? a.tr : a.en,
    isCustom: false
  }));
  const cust = customAnimations.map(c => ({
    id: c.id,
    en: c.name,
    tr: c.name,
    label: `⭐ ${c.name}`,
    cat: 'custom',
    loop: true,
    isCustom: true,
    rawClip: c.rawClip
  }));
  return [...cust, ...lib];
}

function populateAnimationLibraryUI() {
  const tpl = RIG_TEMPLATES[currentRigKey];
  if (selectedExportIds.size === 0) {
    tpl.animations.filter(a => a.defaultExport).forEach(a => selectedExportIds.add(a.id));
  }
  $('arm-spread-row').hidden = currentRigKey !== 'human';
  $('bone-naming-row').hidden = currentRigKey !== 'human';
  renderAnimationCards();
}

function renderAnimationCards() {
  const listEl = $('anim-grid');
  listEl.replaceChildren();
  const activeCat = document.querySelector('.rig-cat-chip.active')?.dataset.cat || 'all';
  const query = ($('anim-search')?.value || '').trim().toLowerCase();

  const items = allAvailableAnimations().filter(a => {
    if (activeCat !== 'all' && a.cat !== activeCat && !a.isCustom) return false;
    if (query && !a.label.toLowerCase().includes(query) && !a.en.toLowerCase().includes(query)) return false;
    return true;
  });

  for (const item of items) {
    const row = document.createElement('div');
    row.className = 'rig-anim-item' + (activeAnimId === item.id ? ' playing' : '');
    row.dataset.animId = item.id;

    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.checked = selectedExportIds.has(item.id);
    cb.title = isTr ? 'GLB indirme paketine dahil et' : 'Include in exported GLB bundle';
    cb.addEventListener('change', e => {
      e.stopPropagation();
      if (cb.checked) selectedExportIds.add(item.id);
      else selectedExportIds.delete(item.id);
      updateBundleCountLabel();
    });

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'rig-anim-play-btn';
    btn.textContent = `${activeAnimId === item.id ? '▶ ' : ''}${item.label}`;
    btn.addEventListener('click', () => {
      if (item.isCustom) playCustomAnimation(item);
      else playLibraryAnimation(item.id);
    });

    row.append(cb, btn);
    listEl.append(row);
  }
  updateBundleCountLabel();
}

function updateBundleCountLabel() {
  const n = selectedExportIds.size;
  $('bundle-count').textContent = isTr ? `${n} animasyon seçili` : `${n} clip(s) selected`;
}

async function getProcessedClipForItem(item) {
  const tpl = RIG_TEMPLATES[currentRigKey];
  const raw = item.isCustom ? item.rawClip : await loadLibraryAnimation(currentRigKey, item);
  const clip = processAnimationClip(raw, {
    trackingBone: tpl.trackingBone,
    skeletonScale: appliedSkeletonScale,
    armSpread: currentRigKey === 'human' ? Number($('arm-spread').value || 0) : 0,
    mirror: $('anim-mirror').checked,
    remapMixamoToInternal: Boolean(item.isCustom)
  });
  clip.name = (item.en || item.id).replace(/[^a-zA-Z0-9]+/g, '_').replace(/^_|_$/g, '');
  return clip;
}

function startClipOnMixer(clip, loop = true, reframe = true) {
  if (!mixer || !riggedGroup) return;
  mixer.stopAllAction();
  mixer.uncacheRoot(riggedGroup);
  activeAction = mixer.clipAction(clip);
  activeAction.setLoop(loop ? THREE.LoopRepeat : THREE.LoopRepeat, Infinity);
  activeAction.play();
  mixer.update(0.001);
  isPaused = false;
  $('anim-pause-btn').textContent = '⏸';
  if (reframe) frameCameraOnModel(clip);
}

async function playLibraryAnimation(animId) {
  if (!isRigged) await runAutoRig();
  const item = allAvailableAnimations().find(a => a.id === animId);
  if (!item) return;
  try {
    setStatus(T.loadingAnim(item.label));
    const clip = await getProcessedClipForItem(item);
    activeAnimId = item.id;
    startClipOnMixer(clip, true);
    renderAnimationCards();
    setStatus(T.playingAnim(item.label), 'success');
  } catch (err) {
    setStatus(err.message, 'error');
  }
}

async function playCustomAnimation(item) {
  if (!isRigged) await runAutoRig();
  try {
    const clip = await getProcessedClipForItem(item);
    activeAnimId = item.id;
    startClipOnMixer(clip, true);
    renderAnimationCards();
    setStatus(T.playingAnim(item.label), 'success');
  } catch (err) {
    setStatus(err.message, 'error');
  }
}

async function refreshActiveClipWarp() {
  if (!isRigged || !activeAnimId) return;
  const item = allAvailableAnimations().find(a => a.id === activeAnimId);
  if (!item) return;
  const prevTime = activeAction ? activeAction.time : 0;
  const clip = await getProcessedClipForItem(item);
  startClipOnMixer(clip, true, false);
  if (activeAction) activeAction.time = prevTime;
}

// File Upload, Built-in Sample Loading & Rotation Helpers
async function handleCharacterFiles(fileList) {
  const files = Array.from(fileList);
  const primary = files.find(f => FORMATS.has(extension(f.name)));
  if (!primary) { setStatus(T.noModelErr, 'error'); return; }

  try {
    setStatus(T.opening(primary.name));
    const loaded = await loadModel({
      buffer: await primary.arrayBuffer(),
      name: primary.name,
      primaryFile: primary,
      files
    });
    ingestThreeObject(loaded.object, primary.name, false);
    loaded.resources.dispose();
    await loadSkeletonForCurrentTemplate();
    activateStep('joints');
    setStatus(T.modelLoaded, 'success');
  } catch (err) {
    setStatus(err.message || T.noModelErr, 'error');
  }
}

async function loadBuiltInSample(rigKey) {
  try {
    currentRigKey = rigKey;
    $('rig-type-select').value = rigKey;
    selectedExportIds.clear();
    const tpl = RIG_TEMPLATES[rigKey];
    const label = isTr ? tpl.nameTr : tpl.nameEn;
    setStatus(T.loadingSample(label));

    const gltf = await gltfLoader.loadAsync(tpl.sampleModelUrl);
    ingestThreeObject(gltf.scene, `${rigKey}_sample.glb`, true);
    await loadSkeletonForCurrentTemplate();
    activateStep('joints');
    setStatus(T.modelLoaded, 'success');
  } catch (err) {
    setStatus(err.message, 'error');
  }
}

function rotateModelAxis(axis) {
  if (!extractedParts.length) return;
  if (isRigged) enterJointEditMode();
  const m = axis === 'y'
    ? new THREE.Matrix4().makeRotationY(Math.PI / 2)
    : new THREE.Matrix4().makeRotationX(Math.PI / 2);
  for (const p of extractedParts) {
    p.geometry.applyMatrix4(m);
  }
  rebuildStaticPreviewAndBounds();
  normalizeModelHeightToTemplate();
  frameCameraOnModel();
  loadSkeletonForCurrentTemplate();
}

// Event Bindings
$('rig-open-btn').onclick = () => $('rig-file-input').click();
$('rig-empty-open-btn').onclick = e => { e.stopPropagation(); $('rig-file-input').click(); };
$('rig-empty-card')?.addEventListener('click', e => {
  if (!e.target.closest('button')) $('rig-file-input').click();
});
$('rig-file-input').onchange = () => {
  if ($('rig-file-input').files?.length) handleCharacterFiles($('rig-file-input').files);
  $('rig-file-input').value = '';
};

document.querySelectorAll('[data-sample-rig]').forEach(btn => {
  btn.addEventListener('click', e => {
    e.stopPropagation();
    loadBuiltInSample(btn.dataset.sampleRig);
  });
});

let dragDepth = 0;
addEventListener('dragenter', e => { e.preventDefault(); dragDepth++; $('rig-drop-overlay').hidden = false; });
addEventListener('dragover', e => e.preventDefault());
addEventListener('dragleave', () => { if (--dragDepth <= 0) { dragDepth = 0; $('rig-drop-overlay').hidden = true; } });
addEventListener('drop', e => {
  e.preventDefault();
  dragDepth = 0;
  $('rig-drop-overlay').hidden = true;
  if (e.dataTransfer.files?.length) handleCharacterFiles(e.dataTransfer.files);
});

$('rot-y-btn').onclick = () => rotateModelAxis('y');
$('rot-x-btn').onclick = () => rotateModelAxis('x');

$('rig-type-select').onchange = async () => {
  currentRigKey = $('rig-type-select').value;
  selectedExportIds.clear();
  if (extractedParts.length) {
    if (isRigged) enterJointEditMode();
    normalizeModelHeightToTemplate();
    frameCameraOnModel();
    await loadSkeletonForCurrentTemplate();
  }
};

$('hand-preset').onchange = () => { if (extractedParts.length) loadSkeletonForCurrentTemplate(); };
$('show-finger-joints').onchange = () => { if (editableBones.length) buildJointSpheres(); };

$('skel-scale').oninput = () => {
  $('skel-scale-val').textContent = `${$('skel-scale').value}%`;
  applySkeletonTransformSliders();
};
$('skel-offset-y').oninput = applySkeletonTransformSliders;
$('skel-offset-z').oninput = applySkeletonTransformSliders;
$('mesh-opacity').oninput = () => setMeshOpacity(Number($('mesh-opacity').value));

$('autofit-btn').onclick = () => {
  if (!editableArmature) return;
  const tpl = RIG_TEMPLATES[currentRigKey];
  const autoScale = Math.min(2.5, Math.max(0.3, modelBounds.height / tpl.nativeHeight));
  $('skel-scale').value = String(Math.round(autoScale * 100));
  $('skel-scale-val').textContent = `${Math.round(autoScale * 100)}%`;
  $('skel-offset-y').value = '0';
  $('skel-offset-z').value = '0';
  applySkeletonTransformSliders();
  setStatus(T.autoFitOk, 'success');
};

$('undo-joint-btn').onclick = popUndoSnapshot;
$('reset-joints-btn').onclick = async () => {
  if (extractedParts.length) {
    await loadSkeletonForCurrentTemplate();
    setStatus(T.resetJointsOk);
  }
};

$('bind-rig-btn').onclick = runAutoRig;
$('quick-rig-btn').onclick = runAutoRig;
$('edit-joints-back-btn').onclick = () => {
  enterJointEditMode();
  activateStep('joints');
};

// Top Floating Stage Controls
$('rig-wire-btn').onclick = () => {
  showWireframe = !showWireframe;
  $('rig-wire-btn').setAttribute('aria-pressed', String(showWireframe));
  const group = isRigged ? riggedGroup : staticMeshGroup;
  group?.traverse(c => {
    if (c.isMesh) [].concat(c.material).forEach(m => { if (m) m.wireframe = showWireframe; });
  });
};

$('rig-bones-btn').onclick = () => {
  showBones = !showBones;
  $('rig-bones-btn').setAttribute('aria-pressed', String(showBones));
  if (editSkeletonHelper) editSkeletonHelper.visible = showBones && !isRigged;
  jointGroup.visible = showBones && !isRigged;
  if (boundSkeletonHelper) boundSkeletonHelper.visible = showBones && isRigged;
};

$('rig-grid-btn').onclick = () => {
  gridHelper.visible = !gridHelper.visible;
  $('rig-grid-btn').setAttribute('aria-pressed', String(gridHelper.visible));
};

function applyHeatmapState(on) {
  showHeatmap = on;
  $('heatmap-btn').setAttribute('aria-pressed', String(showHeatmap));
  skinnedMeshes.forEach((sm, idx) => {
    const hd = heatmapMaterials[idx];
    if (showHeatmap && hd) {
      sm.geometry.setAttribute('color', hd.colorAttr);
      sm.material = hd.material;
    } else {
      if (hd?.origColorAttr) sm.geometry.setAttribute('color', hd.origColorAttr);
      else sm.geometry.deleteAttribute('color');
      sm.material = originalMaterials[idx];
    }
  });
}

$('heatmap-btn').onclick = () => {
  if (!isRigged) return;
  applyHeatmapState(!showHeatmap);
};

$('rig-reset-cam').onclick = () => frameCameraOnModel();

$('rig-png-btn').onclick = async () => {
  const prevBg = scene.background;
  const prevGrid = gridHelper.visible;
  const prevBones = boundSkeletonHelper?.visible;
  const prevEditBones = editSkeletonHelper?.visible;
  const prevJoints = jointGroup.visible;

  scene.background = null;
  gridHelper.visible = false;
  if (boundSkeletonHelper) boundSkeletonHelper.visible = false;
  if (editSkeletonHelper) editSkeletonHelper.visible = false;
  jointGroup.visible = false;

  renderer.render(scene, camera);
  const blob = await new Promise(res => renderer.domElement.toBlob(res, 'image/png'));

  scene.background = prevBg;
  gridHelper.visible = prevGrid;
  if (boundSkeletonHelper) boundSkeletonHelper.visible = prevBones;
  if (editSkeletonHelper) editSkeletonHelper.visible = prevEditBones;
  jointGroup.visible = prevJoints;

  if (blob) {
    const fn = `${modelName}-rigged.png`;
    download(blob, fn, 'image/png');
    setStatus(T.pngDone(fn), 'success');
  }
};

$('rig-fullscreen-btn').onclick = async () => {
  try {
    if (!document.fullscreenElement) await shell.requestFullscreen();
    else await document.exitFullscreen();
  } catch {
    shell.classList.toggle('is-fullscreen');
  }
};

// Animation Filter, Playback & Export Controls
document.querySelectorAll('.rig-cat-chip').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.rig-cat-chip').forEach(b => b.classList.toggle('active', b === btn));
    renderAnimationCards();
  });
});
$('anim-search').oninput = renderAnimationCards;

$('anim-pause-btn').onclick = () => {
  if (!activeAction) return;
  isPaused = !isPaused;
  $('anim-pause-btn').textContent = isPaused ? '▶' : '⏸';
};
$('anim-speed').onchange = () => { playSpeed = Number($('anim-speed').value || 1); };
$('anim-scrub').oninput = () => {
  if (!activeAction || !mixer) return;
  const clip = activeAction.getClip();
  if (!clip?.duration) return;
  isPaused = true;
  $('anim-pause-btn').textContent = '▶';
  activeAction.time = (Number($('anim-scrub').value) / 100) * clip.duration;
  mixer.update(0);
};

$('arm-spread').oninput = () => {
  $('arm-spread-val').textContent = $('arm-spread').value;
  refreshActiveClipWarp();
};
$('anim-mirror').onchange = refreshActiveClipWarp;

$('select-all-anims').onclick = () => {
  allAvailableAnimations().forEach(a => selectedExportIds.add(a.id));
  renderAnimationCards();
};
$('clear-all-anims').onclick = () => {
  selectedExportIds.clear();
  if (activeAnimId) selectedExportIds.add(activeAnimId);
  renderAnimationCards();
};

$('custom-anim-btn').onclick = () => $('custom-anim-input').click();
$('custom-anim-input').onchange = async () => {
  const file = $('custom-anim-input').files?.[0];
  $('custom-anim-input').value = '';
  if (!file) return;
  try {
    setStatus(T.importingAnim(file.name));
    const clips = await loadCustomAnimationFile(file);
    let firstNew = null;
    for (const c of clips) {
      const id = `custom_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`;
      const entry = { id, name: c.name, rawClip: c };
      customAnimations.unshift(entry);
      selectedExportIds.add(id);
      if (!firstNew) firstNew = entry;
    }
    renderAnimationCards();
    if (firstNew) {
      await playCustomAnimation({
        id: firstNew.id,
        en: firstNew.name,
        tr: firstNew.name,
        label: `⭐ ${firstNew.name}`,
        isCustom: true,
        rawClip: firstNew.rawClip
      });
      setStatus(T.importedAnimOk(firstNew.name), 'success');
    }
  } catch (err) {
    setStatus(err.message, 'error');
  }
};

$('export-rigged-glb-btn').onclick = async () => {
  if (!isRigged || !riggedGroup) return;
  const all = allAvailableAnimations();
  const chosen = all.filter(a => selectedExportIds.has(a.id));
  if (!chosen.length) {
    setStatus(T.noClipsSelected, 'error');
    return;
  }

  $('export-rigged-glb-btn').disabled = true;
  try {
    setStatus(T.exportingGlb(chosen.length));
    const clips = [];
    for (const item of chosen) {
      clips.push(await getProcessedClipForItem(item));
    }
    const naming = currentRigKey === 'human' ? $('bone-naming').value : 'standard';
    const wasHeatmap = showHeatmap;
    if (wasHeatmap) applyHeatmapState(false);
    const glbBytes = await exportRiggedGlb({
      riggedGroup,
      skinnedMeshes,
      clips,
      naming
    });
    if (wasHeatmap) applyHeatmapState(true);
    const suffix = naming === 'mixamo' ? '-mixamo-rigged' : '-rigged';
    const fileName = `${modelName}${suffix}.glb`;
    download(glbBytes, fileName, 'model/gltf-binary');
    setStatus(T.exportedOk(fileName), 'success');
  } catch (err) {
    setStatus(err.message, 'error');
  } finally {
    $('export-rigged-glb-btn').disabled = false;
  }
};

setStatus(T.ready);
