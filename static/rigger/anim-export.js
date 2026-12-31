// Bilwin Apps — Animation Retargeting, Warping & glTF-Validator-Clean GLB Exporter
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { FBXLoader } from 'three/addons/loaders/FBXLoader.js';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { MIXAMO_BONE_MAP, REVERSE_MIXAMO_MAP } from './rig-catalog.js';

const gltfLoader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);

export function deepCloneClip(clip) {
  return new THREE.AnimationClip(clip.name, clip.duration, clip.tracks.map(t => t.clone()));
}

// Keep quaternion rotations + tracking-bone (pelvis/hips) position, scaled by skeletonScale
export function processAnimationClip(rawClip, {
  trackingBone = 'pelvis',
  skeletonScale = 1.0,
  armSpread = 0,
  mirror = false,
  remapMixamoToInternal = false
} = {}) {
  const clip = deepCloneClip(rawClip);
  const trackLower = trackingBone.toLowerCase();

  if (remapMixamoToInternal) {
    for (const track of clip.tracks) {
      const dot = track.name.indexOf('.');
      if (dot > 0) {
        const rawNode = track.name.slice(0, dot).split('/').pop();
        const mapped = REVERSE_MIXAMO_MAP.lookup(rawNode);
        if (mapped) track.name = `${mapped}${track.name.slice(dot)}`;
      }
    }
  }

  const preserveRoot = clip.name.toLowerCase().endsWith('rm');
  clip.tracks = clip.tracks.filter(track => {
    const n = track.name.toLowerCase();
    if (track.name.includes('.quaternion')) return true;
    if (n.includes(`${trackLower}.position`)) return true;
    if (preserveRoot && n.includes('root.position')) return true;
    return false;
  });

  if (skeletonScale !== 1.0) {
    for (const track of clip.tracks) {
      if (track.name.includes('.position')) {
        const vals = track.values;
        for (let i = 0; i < vals.length; i++) vals[i] *= skeletonScale;
      }
    }
  }

  if (armSpread !== 0) {
    applyArmSpread(clip, armSpread);
  }
  if (mirror) {
    applyMirrorClip(clip);
  }
  return clip;
}

export function applyArmSpread(clip, spreadPct) {
  if (!spreadPct) return;
  const qDeltaL = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, -1), spreadPct / 100);
  const qDeltaR = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), spreadPct / 100);
  const q = new THREE.Quaternion();

  for (const track of clip.tracks) {
    if (!track.name.includes('.quaternion')) continue;
    const isL = track.name.includes('upperarm_l');
    const isR = track.name.includes('upperarm_r');
    if (!isL && !isR) continue;
    const vals = track.values.slice();
    const delta = isL ? qDeltaL : qDeltaR;
    for (let i = 0; i < vals.length; i += 4) {
      q.set(vals[i], vals[i + 1], vals[i + 2], vals[i + 3]).multiply(delta);
      vals[i] = q.x; vals[i + 1] = q.y; vals[i + 2] = q.z; vals[i + 3] = q.w;
    }
    track.values = vals;
  }
}

export function applyMirrorClip(clip) {
  const tracks = clip.tracks;
  const swaps = [];
  for (let i = 0; i < tracks.length; i++) {
    const n = tracks[i].name;
    if (/_l\.quaternion$/i.test(n)) {
      const rName = n.replace(/_l(\.quaternion)$/i, (_, s) => (n.includes('_L.') ? `_R${s}` : `_r${s}`));
      const rIdx = tracks.findIndex(t => t.name.toLowerCase() === rName.toLowerCase());
      if (rIdx !== -1) swaps.push([i, rIdx]);
    }
  }
  const mirrorQuatVals = arr => {
    const out = arr.slice();
    for (let i = 0; i < out.length; i += 4) {
      out[i] = -out[i];
      out[i + 3] = -out[i + 3];
    }
    return out;
  };
  for (const [lIdx, rIdx] of swaps) {
    const lt = tracks[lIdx], rt = tracks[rIdx];
    const lv = mirrorQuatVals(lt.values), rv = mirrorQuatVals(rt.values);
    const lTimes = lt.times.slice(), rTimes = rt.times.slice();
    lt.values = rv; lt.times = rTimes;
    rt.values = lv; rt.times = lTimes;
  }
  const centerKw = ['spine', 'hips', 'pelvis', 'neck', 'head', 'torso', 'tail'];
  for (const track of tracks) {
    const n = track.name.toLowerCase();
    if (track.name.includes('.quaternion') && centerKw.some(k => n.includes(k))) {
      for (let i = 0; i < track.values.length; i += 4) {
        track.values[i + 1] = -track.values[i + 1];
        track.values[i + 2] = -track.values[i + 2];
      }
    } else if (track.name.includes('.position') && (n.includes('hips') || n.includes('pelvis'))) {
      for (let i = 0; i < track.values.length; i += 3) {
        track.values[i] = -track.values[i];
      }
    }
  }
}

const clipCache = new Map();

export async function loadLibraryAnimation(rigId, animEntry) {
  const url = `/static/rigger/assets/${rigId}/animations/${animEntry.file}`;
  if (!clipCache.has(url)) {
    const gltf = await gltfLoader.loadAsync(url);
    if (!gltf.animations?.length) throw new Error(`No clip in ${animEntry.file}`);
    const raw = gltf.animations[0];
    raw.name = animEntry.en.replace(/[^a-zA-Z0-9_ -]/g, '').trim().replace(/\s+/g, '_') || animEntry.id;
    clipCache.set(url, raw);
  }
  return deepCloneClip(clipCache.get(url));
}

export async function loadCustomAnimationFile(file) {
  const ext = (file.name.split('.').pop() || '').toLowerCase();
  const url = URL.createObjectURL(file);
  try {
    let clips = [];
    if (ext === 'fbx') {
      const fbx = await new FBXLoader().loadAsync(url);
      clips = fbx.animations || [];
    } else if (ext === 'glb' || ext === 'gltf') {
      const gltf = await gltfLoader.loadAsync(url);
      clips = gltf.animations || [];
    } else {
      throw new Error('Use a .GLB, .GLTF, or .FBX animation file.');
    }
    if (!clips.length) throw new Error('No animation keyframes found in file.');
    return clips.map((c, idx) => {
      const copy = deepCloneClip(c);
      const cleanBase = file.name.replace(/\.[^.]+$/, '').replace(/[^a-zA-Z0-9_-]/g, '_');
      if (!copy.name || copy.name === 'mixamo.com') {
        copy.name = clips.length > 1 ? `${cleanBase}_${idx + 1}` : cleanBase;
      }
      return copy;
    });
  } finally {
    URL.revokeObjectURL(url);
  }
}

// Removes optional skin.skeleton root property so glTF 2.0 validators & game engines never complain
export function removeInvalidSkinSkeletonProp(glbBuffer) {
  if (glbBuffer.byteLength < 20) return glbBuffer;
  const view = new DataView(glbBuffer);
  if (view.getUint32(0, true) !== 0x46546c67) return glbBuffer;
  const jLen = view.getUint32(12, true);
  const jType = view.getUint32(16, true);
  if (jType !== 0x4e4f534a || 20 + jLen > glbBuffer.byteLength) return glbBuffer;

  const gltf = JSON.parse(new TextDecoder().decode(new Uint8Array(glbBuffer, 20, jLen)));
  if (!Array.isArray(gltf.skins) || !gltf.skins.some(s => 'skeleton' in s)) return glbBuffer;
  for (const s of gltf.skins) delete s.skeleton;

  const enc = new TextEncoder().encode(JSON.stringify(gltf));
  const padLen = Math.ceil(enc.byteLength / 4) * 4;
  const padJson = new Uint8Array(padLen).fill(0x20);
  padJson.set(enc);

  const rest = new Uint8Array(glbBuffer, 20 + jLen);
  const total = 20 + padLen + rest.byteLength;
  const out = new ArrayBuffer(total);
  const outBytes = new Uint8Array(out);
  const outView = new DataView(out);

  outView.setUint32(0, 0x46546c67, true);
  outView.setUint32(4, view.getUint32(4, true), true);
  outView.setUint32(8, total, true);
  outView.setUint32(12, padLen, true);
  outView.setUint32(16, 0x4e4f534a, true);
  outBytes.set(padJson, 20);
  outBytes.set(rest, 20 + padLen);
  return out;
}

function cleanClipsForExport(clips, exportRoots) {
  for (const clip of clips) {
    clip.tracks = clip.tracks.filter(track => {
      const nodeName = THREE.PropertyBinding.parseTrackName(track.name).nodeName;
      return exportRoots.some(root => THREE.PropertyBinding.findNode(root, nodeName) !== null);
    });
    for (const track of clip.tracks) {
      const times = track.times, vs = track.getValueSize(), kept = [];
      for (let i = 0; i < times.length; i++) {
        if (!kept.length || times[i] > times[kept[kept.length - 1]]) kept.push(i);
      }
      if (kept.length === times.length) continue;
      const ct = new Float32Array(kept.length), cv = new Float32Array(kept.length * vs);
      kept.forEach((srcIdx, kIdx) => {
        ct[kIdx] = times[srcIdx];
        for (let c = 0; c < vs; c++) cv[kIdx * vs + c] = track.values[srcIdx * vs + c];
      });
      track.times = ct;
      track.values = cv;
    }
  }
}

export async function exportRiggedGlb({
  riggedGroup,
  skinnedMeshes,
  clips = [],
  naming = 'standard' // 'standard' | 'mixamo'
}) {
  const exportClips = clips.map(c => {
    const cl = deepCloneClip(c);
    cl.name = (cl.name || 'Clip').replace(/\s+/g, '_');
    return cl;
  });

  const renamedBones = new Map();
  if (naming === 'mixamo') {
    riggedGroup.traverse(obj => {
      if (obj.isBone && MIXAMO_BONE_MAP[obj.name]) {
        renamedBones.set(obj, obj.name);
        obj.name = MIXAMO_BONE_MAP[obj.name];
      }
    });
    for (const clip of exportClips) {
      for (const track of clip.tracks) {
        const dot = track.name.indexOf('.');
        if (dot > 0) {
          const boneName = track.name.slice(0, dot);
          if (MIXAMO_BONE_MAP[boneName]) {
            track.name = `${MIXAMO_BONE_MAP[boneName]}${track.name.slice(dot)}`;
          }
        }
      }
    }
  }

  const exportScene = new THREE.Scene();
  const prevParent = riggedGroup.parent;
  exportScene.add(riggedGroup);
  riggedGroup.updateMatrixWorld(true);

  try {
    cleanClipsForExport(exportClips, [riggedGroup]);
    const rawBuffer = await new GLTFExporter().parseAsync(exportScene, {
      binary: true,
      onlyVisible: false,
      embedImages: true,
      animations: exportClips
    });
    return removeInvalidSkinSkeletonProp(rawBuffer);
  } finally {
    if (prevParent) prevParent.add(riggedGroup);
    else exportScene.remove(riggedGroup);
    for (const [bone, origName] of renamedBones.entries()) {
      bone.name = origName;
    }
  }
}
