// Bilwin Apps — 3D Skinning Solver, Hand Simplifier & Independent Joint Placement Engine
// Adapted from Mesh2Motion (MIT License) with symmetric L/R side-guard enhancements for AI meshes.
import * as THREE from 'three';

export function boneListFromHierarchy(root) {
  const bones = [];
  root?.traverse(obj => { if (obj.isBone) bones.push(obj); });
  return bones;
}

export function isLeafBone(bone) {
  if (!bone) return false;
  const childBones = bone.children.filter(c => c.isBone);
  if (childBones.length > 0) return false;
  const name = (bone.name || '').toLowerCase();
  return name.includes('leaf') || name.includes('tip');
}

export function primaryChildBone(bone) {
  const childBones = bone.children.filter(c => c.isBone);
  return childBones.find(c => isLeafBone(c)) ?? childBones[0];
}

export function worldPos(obj) {
  const v = new THREE.Vector3();
  obj.getWorldPosition(v);
  return v;
}

export function boneMidpointToChild(bone) {
  const p = worldPos(bone);
  const child = primaryChildBone(bone);
  if (!child) return p;
  return p.lerp(worldPos(child), 0.5);
}

// Simplifies human finger hierarchy (critical for AI-generated characters with fused/mitten hands!)
export function applyHandPreset(armature, preset = 'all') {
  if (preset === 'all') return;
  const toRemove = [];
  const isHand = n => ['hand', 'finger', 'thumb', 'index', 'middle', 'ring', 'pinky'].some(k => n.includes(k));
  armature.traverse(child => {
    if (!child.isBone) return;
    const n = (child.name || '').toLowerCase();
    if (!isHand(n) || n.startsWith('hand_') || n === 'hand') return;
    if (preset === 'mitten') {
      // Keep only middle_01 as palm orientation child so hand_l / hand_r keeps its midpoint!
      if (!n.includes('middle_01')) toRemove.push(child);
    } else if (preset === 'thumb-index') {
      if ((!n.includes('thumb') && !n.includes('middle')) || n.includes('leaf')) toRemove.push(child);
    }
  });
  for (const b of toRemove) b.parent?.remove(b);
}

// Mirrors bone name (_l <-> _r, _L <-> _R)
export function findMirrorBone(bone, bones) {
  if (!bone?.name) return null;
  const name = bone.name;
  let target = null;
  if (name.endsWith('_l')) target = name.slice(0, -2) + '_r';
  else if (name.endsWith('_r')) target = name.slice(0, -2) + '_l';
  else if (name.endsWith('_L')) target = name.slice(0, -2) + '_R';
  else if (name.endsWith('_R')) target = name.slice(0, -2) + '_L';
  return target ? bones.find(b => b.name === target) || null : null;
}

// Returns -1 for left (+X in glTF humanoid front view), +1 for right (-X), or 0 for center
function boneSideSign(bone, midpointX) {
  const n = (bone.name || '').toLowerCase();
  if (n.endsWith('_l') || n.includes('_l_')) return Math.sign(midpointX) || 1;
  if (n.endsWith('_r') || n.includes('_r_')) return Math.sign(midpointX) || -1;
  return 0;
}

const EXTREMITY_KW = ['hand', 'foot', 'feet', 'toe', 'ball', 'thumb', 'index', 'middle', 'ring', 'pinky', 'finger', 'teeth', 'eye', 'tongue', 'wing', 'feather', 'leaf', 'ear', 'horn'];
const LIMB_KW = ['arm', 'upperarm', 'lowerarm', 'forearm', 'elbow', 'wrist', 'nose', 'shoulder', 'clavicle', 'ankle', 'fin', 'head', 'chin', 'jaw', 'mouth', 'thigh', 'calf', 'shin', 'knee', 'leg', 'upleg', 'lowleg', 'neck', 'humerus'];
const TORSO_KW = ['spine', 'chest', 'hips', 'pelvis', 'torso', 'abdomen', 'body', 'tail', 'stomach', 'collar', 'scapula', 'ribcage'];

export function classifyBone(bone) {
  const name = (bone.name || '').toLowerCase();
  if (EXTREMITY_KW.some(kw => name.includes(kw))) return 'extremity';
  if (LIMB_KW.some(kw => name.includes(kw))) return 'limb';
  if (TORSO_KW.some(kw => name.includes(kw))) return 'torso';
  if (!bone.parent?.isBone) return 'root';
  return 'other';
}

// Keeps child joints pinned in world space while dragging a parent joint, then updates rest bone rotations
export class IndependentJointMover {
  constructor() {
    this.enabled = true;
    this.restWorldPos = new Map();
    this.restWorldRot = new Map();
    this.childInitPos = new Map();
    this.childInitRot = new Map();
  }

  captureRestPose(bones) {
    this.restWorldPos.clear();
    this.restWorldRot.clear();
    for (const b of bones) {
      const p = new THREE.Vector3(), q = new THREE.Quaternion();
      b.getWorldPosition(p);
      b.getWorldQuaternion(q);
      this.restWorldPos.set(b.uuid, p);
      this.restWorldRot.set(b.uuid, q);
    }
  }

  beginDrag(bone, mirrorBone) {
    this.childInitPos.clear();
    this.childInitRot.clear();
    if (!this.enabled) return;
    this._snapChildren(bone);
    if (mirrorBone) this._snapChildren(mirrorBone);
  }

  _snapChildren(bone) {
    for (const c of bone.children) {
      if (!c.isBone) continue;
      const p = new THREE.Vector3(), q = new THREE.Quaternion();
      c.getWorldPosition(p);
      c.getWorldQuaternion(q);
      this.childInitPos.set(c.uuid, p);
      this.childInitRot.set(c.uuid, q);
    }
  }

  applyDuringDrag(bone, mirrorBone) {
    if (!this.enabled) return;
    this._applyOne(bone);
    if (mirrorBone) this._applyOne(mirrorBone);
  }

  _applyOne(bone) {
    const pRot = new THREE.Quaternion();
    bone.getWorldQuaternion(pRot);
    const invPRot = pRot.clone().invert();
    for (const c of bone.children) {
      if (!c.isBone) continue;
      const initP = this.childInitPos.get(c.uuid);
      const initQ = this.childInitRot.get(c.uuid);
      if (!initP) continue;
      const localP = initP.clone();
      bone.worldToLocal(localP);
      c.position.copy(localP);
      if (initQ) c.quaternion.copy(invPRot.clone().multiply(initQ));
      c.updateWorldMatrix(true, true);
    }
  }

  finalizeDrag(bone, mirrorBone) {
    if (!this.enabled) return;
    this._finalizeOne(bone);
    if (mirrorBone) this._finalizeOne(mirrorBone);
  }

  _finalizeOne(bone) {
    const snap = new Map();
    const record = b => {
      const p = new THREE.Vector3(), q = new THREE.Quaternion();
      b.getWorldPosition(p); b.getWorldQuaternion(q);
      snap.set(b.uuid, { pos: p, rot: q });
      for (const c of b.children) {
        if (!c.isBone) continue;
        const cp = new THREE.Vector3(), cq = new THREE.Quaternion();
        c.getWorldPosition(cp); c.getWorldQuaternion(cq);
        snap.set(c.uuid, { pos: cp, rot: cq });
      }
    };
    record(bone);
    const parentBone = bone.parent?.isBone ? bone.parent : null;
    if (parentBone) {
      for (const sib of parentBone.children) {
        if (sib !== bone && sib.isBone) record(sib);
      }
      this._alignBoneRotation(parentBone);
      this._repin(parentBone, snap);
    }
    this._alignBoneRotation(bone);
    this._repin(bone, snap);
  }

  _repin(bone, snap) {
    const bRot = new THREE.Quaternion();
    bone.getWorldQuaternion(bRot);
    const inv = bRot.clone().invert();
    for (const c of bone.children) {
      if (!c.isBone) continue;
      const s = snap.get(c.uuid);
      if (!s) continue;
      const lp = s.pos.clone();
      bone.worldToLocal(lp);
      c.position.copy(lp);
      c.quaternion.copy(inv.clone().multiply(s.rot));
      c.updateWorldMatrix(true, true);
    }
  }

  _alignBoneRotation(bone) {
    const restRot = this.restWorldRot.get(bone.uuid);
    const restPos = this.restWorldPos.get(bone.uuid);
    if (!restRot || !restPos) return;
    const restDir = new THREE.Vector3(), curDir = new THREE.Vector3();
    const curPos = worldPos(bone);
    let rCount = 0, cCount = 0;
    for (const c of bone.children) {
      if (!c.isBone) continue;
      const crp = this.restWorldPos.get(c.uuid);
      if (crp) {
        const d = crp.clone().sub(restPos);
        if (d.lengthSq() > 1e-8) { restDir.add(d.normalize()); rCount++; }
      }
      const cd = worldPos(c).sub(curPos);
      if (cd.lengthSq() > 1e-8) { curDir.add(cd.normalize()); cCount++; }
    }
    if (!rCount || !cCount || restDir.lengthSq() < 1e-8 || curDir.lengthSq() < 1e-8) return;
    restDir.normalize();
    curDir.normalize();
    const delta = new THREE.Quaternion().setFromUnitVectors(restDir, curDir);
    const targetWorld = delta.multiply(restRot.clone());
    const parentWorld = new THREE.Quaternion();
    if (bone.parent) bone.parent.getWorldQuaternion(parentWorld);
    bone.quaternion.copy(parentWorld.invert().multiply(targetWorld));
    bone.updateWorldMatrix(true, true);
  }
}

// Compute skinIndex (Uint16 × 4) and skinWeight (Float32 × 4) for a BufferGeometry
export function computeSkinWeights(geometry, bones, {
  rigType = 'human',
  trackingBoneName = 'pelvis',
  headCorrection = true,
  sideGuard = true
} = {}) {
  const posAttr = geometry.attributes.position;
  const vCount = posAttr.count;
  const midpoints = bones.map(b => boneMidpointToChild(b));
  const categories = bones.map(b => classifyBone(b));
  const boneToIdx = new Map();
  bones.forEach((b, i) => boneToIdx.set(b, i));

  const skipped = new Set();
  bones.forEach((b, i) => {
    if (b.name === 'root' || isLeafBone(b)) skipped.add(i);
  });

  // Pelvis downward raycast to find crotch gap height so inner thighs aren't assigned to pelvis
  let crotchFloorY = -Infinity;
  const trackIdx = bones.findIndex(b => (b.name || '').toLowerCase().includes(trackingBoneName.toLowerCase()));
  if (rigType === 'human' && trackIdx !== -1) {
    const ray = new THREE.Raycaster(midpoints[trackIdx], new THREE.Vector3(0, -1, 0));
    const tmpMesh = new THREE.Mesh(geometry, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
    const hits = ray.intersectObject(tmpMesh, false);
    if (hits.length > 0) {
      const dist = hits[0].point.distanceTo(midpoints[trackIdx]) * 1.1;
      crotchFloorY = midpoints[trackIdx].y - dist;
    } else {
      crotchFloorY = midpoints[trackIdx].y - 0.14;
    }
  }

  // Precompute bone side signs (+X vs -X) for L/R leg & arm separation
  const boneSides = bones.map((b, i) => boneSideSign(b, midpoints[i].x));

  const skinIndices = new Array(vCount * 4).fill(0);
  const skinWeights = new Array(vCount * 4).fill(0);
  const vPos = new THREE.Vector3();

  // Step 1: Closest bone midpoint assignment
  for (let i = 0; i < vCount; i++) {
    vPos.fromBufferAttribute(posAttr, i);
    let bestDist = Infinity;
    let bestIdx = 0;

    for (let bIdx = 0; bIdx < bones.length; bIdx++) {
      if (skipped.has(bIdx)) continue;
      const bName = (bones[bIdx].name || '').toLowerCase();

      if (rigType === 'human' && (bName.includes('hips') || bName.includes('pelvis'))) {
        if (vPos.y < crotchFloorY) continue;
      }

      let d = midpoints[bIdx].distanceTo(vPos);
      // Side guard prevents left leg/foot from grabbing right leg/foot vertices across tiny thigh gaps
      if (sideGuard && boneSides[bIdx] !== 0 && Math.abs(vPos.x) > 0.012 && Math.sign(vPos.x) !== boneSides[bIdx]) {
        d *= 2.35;
      }

      if (d < bestDist) {
        bestDist = d;
        bestIdx = bIdx;
      }
    }

    skinIndices[i * 4] = bestIdx;
    skinWeights[i * 4] = 1.0;
  }

  // Step 1b: Extremity parent-side correction (keeps palm/knuckle off finger bones)
  const extAxes = new Map();
  bones.forEach((bone, idx) => {
    if (categories[idx] !== 'extremity' || !bone.parent?.isBone) return;
    const pIdx = boneToIdx.get(bone.parent);
    if (pIdx === undefined) return;
    const head = worldPos(bone);
    const child = primaryChildBone(bone);
    const dir = child
      ? worldPos(child).sub(head).normalize()
      : head.clone().sub(worldPos(bone.parent)).normalize();
    if (dir.lengthSq() > 1e-8) extAxes.set(idx, { head, dir, pIdx });
  });

  for (let i = 0; i < vCount; i++) {
    const bIdx = skinIndices[i * 4];
    const ax = extAxes.get(bIdx);
    if (!ax) continue;
    vPos.fromBufferAttribute(posAttr, i);
    if (vPos.sub(ax.head).dot(ax.dir) < 0) {
      skinIndices[i * 4] = ax.pIdx;
    }
  }

  // Step 2: Build welded vertex adjacency + duplicate-position map (handles UV seams cleanly!)
  const adjacency = Array.from({ length: vCount }, () => new Set());
  const posMap = new Map();
  const keyOf = idx => `${posAttr.getX(idx).toFixed(4)},${posAttr.getY(idx).toFixed(4)},${posAttr.getZ(idx).toFixed(4)}`;

  for (let i = 0; i < vCount; i++) {
    const k = keyOf(i);
    let arr = posMap.get(k);
    if (!arr) { arr = []; posMap.set(k, arr); }
    arr.push(i);
  }

  const indexAttr = geometry.index;
  const triCount = indexAttr ? indexAttr.count / 3 : vCount / 3;
  const canon = idx => posMap.get(keyOf(idx))[0];
  for (let t = 0; t < triCount; t++) {
    const a = canon(indexAttr ? indexAttr.getX(t * 3) : t * 3);
    const b = canon(indexAttr ? indexAttr.getX(t * 3 + 1) : t * 3 + 1);
    const c = canon(indexAttr ? indexAttr.getX(t * 3 + 2) : t * 3 + 2);
    if (a !== b) { adjacency[a].add(b); adjacency[b].add(a); }
    if (b !== c) { adjacency[b].add(c); adjacency[c].add(b); }
    if (c !== a) { adjacency[c].add(a); adjacency[a].add(c); }
  }

  const setVertexBlend = (vIdx, b1, b2, w2) => {
    const shared = posMap.get(keyOf(vIdx)) || [vIdx];
    for (const s of shared) {
      const o = s * 4;
      skinIndices[o] = b1;
      skinIndices[o + 1] = b2;
      skinIndices[o + 2] = 0;
      skinIndices[o + 3] = 0;
      skinWeights[o] = 1.0 - w2;
      skinWeights[o + 1] = w2;
      skinWeights[o + 2] = 0;
      skinWeights[o + 3] = 0;
    }
  };

  const isParentOf = (pIdx, cIdx) => {
    let cur = bones[cIdx]?.parent;
    while (cur?.isBone) {
      if (cur === bones[pIdx]) return true;
      cur = cur.parent;
    }
    return false;
  };

  // Identify boundary pairs across welded canonical vertices
  const visitedPairs = new Set();
  const torsoPairs = [], limbPairs = [], stdPairs = [];
  for (let i = 0; i < vCount; i++) {
    if (canon(i) !== i) continue;
    const bA = skinIndices[i * 4];
    for (const j of adjacency[i]) {
      const bB = skinIndices[j * 4];
      if (bA === bB) continue;
      const pk = i < j ? `${i},${j}` : `${j},${i}`;
      if (visitedPairs.has(pk)) continue;
      visitedPairs.add(pk);

      const cA = categories[bA], cB = categories[bB];
      if (cA === 'extremity' && cB === 'extremity') continue; // rigid fingers/toes
      if ((cA === 'torso' || cB === 'torso') && cA !== 'extremity' && cB !== 'extremity') {
        torsoPairs.push([i, j, bA, bB]);
      } else if (cA === 'limb' || cB === 'limb') {
        limbPairs.push([i, j, bA, bB]);
      } else {
        stdPairs.push([i, j, bA, bB]);
      }
    }
  }

  // Torso 3-ring gradient smoothing
  if (torsoPairs.length) {
    const ringW = [0.5, 0.25, 0.10];
    const processed = new Set();
    let curRing = new Map(); // canonVertex -> otherBone
    for (const [vA, vB, bA, bB] of torsoPairs) {
      setVertexBlend(vA, bA, bB, ringW[0]);
      setVertexBlend(vB, bB, bA, ringW[0]);
      processed.add(vA); processed.add(vB);
      curRing.set(vA, bB); curRing.set(vB, bA);
    }
    for (let r = 1; r < ringW.length; r++) {
      const nextRing = new Map();
      for (const [vIdx, otherBone] of curRing.entries()) {
        const pBone = skinIndices[vIdx * 4];
        for (const nb of adjacency[vIdx]) {
          if (processed.has(nb) || skinIndices[nb * 4] !== pBone || skinWeights[nb * 4] !== 1.0) continue;
          setVertexBlend(nb, pBone, otherBone, ringW[r]);
          processed.add(nb);
          nextRing.set(nb, otherBone);
        }
      }
      curRing = nextRing;
    }
  }

  // Limb child-directional smoothing
  for (const [vA, vB, bA, bB] of limbPairs) {
    if (isParentOf(bA, bB)) setVertexBlend(vB, bB, bA, 0.5);
    else if (isParentOf(bB, bA)) setVertexBlend(vA, bA, bB, 0.5);
    else { setVertexBlend(vA, bA, bB, 0.5); setVertexBlend(vB, bB, bA, 0.5); }
  }

  // Standard 50/50 boundary smoothing
  for (const [vA, vB, bA, bB] of stdPairs) {
    setVertexBlend(vA, bA, bB, 0.5);
    setVertexBlend(vB, bB, bA, 0.5);
  }

  // Step 3: Head weight correction for stylized / chibi characters (keeps ears/hair off shoulders!)
  if (headCorrection && rigType === 'human') {
    const headIdx = bones.findIndex(b => (b.name || '').toLowerCase() === 'head' || (b.name || '').toLowerCase().includes('head'));
    const neckIdx = bones.findIndex(b => (b.name || '').toLowerCase().includes('neck'));
    if (headIdx !== -1) {
      const headY = neckIdx !== -1 ? worldPos(bones[neckIdx]).lerp(worldPos(bones[headIdx]), 0.65).y : worldPos(bones[headIdx]).y;
      const armKw = ['arm', 'shoulder', 'clavicle', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky'];
      const armSet = new Set();
      bones.forEach((b, idx) => { if (armKw.some(k => (b.name || '').toLowerCase().includes(k))) armSet.add(idx); });

      for (let i = 0; i < vCount; i++) {
        if (posAttr.getY(i) <= headY) continue;
        const o = i * 4;
        if (armSet.has(skinIndices[o])) {
          skinIndices[o] = headIdx; skinIndices[o + 1] = 0; skinIndices[o + 2] = 0; skinIndices[o + 3] = 0;
          skinWeights[o] = 1.0; skinWeights[o + 1] = 0; skinWeights[o + 2] = 0; skinWeights[o + 3] = 0;
        }
      }
    }
  }

  // Step 4: Strict normalization so all 4 weights sum to 1.0
  for (let i = 0; i < vCount; i++) {
    const o = i * 4;
    const sum = skinWeights[o] + skinWeights[o + 1] + skinWeights[o + 2] + skinWeights[o + 3];
    if (sum > 0) {
      skinWeights[o] /= sum;
      skinWeights[o + 1] /= sum;
      skinWeights[o + 2] /= sum;
      skinWeights[o + 3] /= sum;
    } else {
      skinWeights[o] = 1.0;
    }
  }

  return { skinIndices, skinWeights };
}

// Generates vertex-colored buffer array + material override to visualize bone weight regions without polluting exported COLOR_0
export function createWeightHeatmapData(geometry) {
  const skinAttr = geometry.attributes.skinIndex;
  if (!skinAttr) return null;
  const vCount = skinAttr.count;
  const colors = new Float32Array(vCount * 3);
  const c = new THREE.Color();
  for (let i = 0; i < vCount; i++) {
    const bIdx = skinAttr.getX(i);
    const hue = ((bIdx * 137.508) % 360) / 360;
    c.setHSL(hue, 0.85, 0.56);
    colors[i * 3] = c.r;
    colors[i * 3 + 1] = c.g;
    colors[i * 3 + 2] = c.b;
  }
  return {
    colorAttr: new THREE.BufferAttribute(colors, 3),
    origColorAttr: geometry.attributes.color || null,
    material: new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })
  };
}
