// Bilwin Apps — 3D Auto-Rigger & Mixamo-Compatible Animation Catalog (CC0 1.0 Assets + MIT Engine)

export const MIXAMO_BONE_MAP = {
  pelvis: 'mixamorigHips',
  spine_01: 'mixamorigSpine',
  spine_02: 'mixamorigSpine1',
  spine_03: 'mixamorigSpine2',
  neck_01: 'mixamorigNeck',
  head: 'mixamorigHead',
  head_leaf: 'mixamorigHeadTop_End',

  clavicle_l: 'mixamorigLeftShoulder',
  upperarm_l: 'mixamorigLeftArm',
  lowerarm_l: 'mixamorigLeftForeArm',
  hand_l: 'mixamorigLeftHand',

  clavicle_r: 'mixamorigRightShoulder',
  upperarm_r: 'mixamorigRightArm',
  lowerarm_r: 'mixamorigRightForeArm',
  hand_r: 'mixamorigRightHand',

  thigh_l: 'mixamorigLeftUpLeg',
  calf_l: 'mixamorigLeftLeg',
  foot_l: 'mixamorigLeftFoot',
  ball_l: 'mixamorigLeftToeBase',
  ball_leaf_l: 'mixamorigLeftToe_End',

  thigh_r: 'mixamorigRightUpLeg',
  calf_r: 'mixamorigRightLeg',
  foot_r: 'mixamorigRightFoot',
  ball_r: 'mixamorigRightToeBase',
  ball_leaf_r: 'mixamorigRightToe_End',

  thumb_01_l: 'mixamorigLeftHandThumb1',
  thumb_02_l: 'mixamorigLeftHandThumb2',
  thumb_03_l: 'mixamorigLeftHandThumb3',
  thumb_04_leaf_l: 'mixamorigLeftHandThumb4',
  index_01_l: 'mixamorigLeftHandIndex1',
  index_02_l: 'mixamorigLeftHandIndex2',
  index_03_l: 'mixamorigLeftHandIndex3',
  index_04_leaf_l: 'mixamorigLeftHandIndex4',
  middle_01_l: 'mixamorigLeftHandMiddle1',
  middle_02_l: 'mixamorigLeftHandMiddle2',
  middle_03_l: 'mixamorigLeftHandMiddle3',
  middle_04_leaf_l: 'mixamorigLeftHandMiddle4',
  ring_01_l: 'mixamorigLeftHandRing1',
  ring_02_l: 'mixamorigLeftHandRing2',
  ring_03_l: 'mixamorigLeftHandRing3',
  ring_04_leaf_l: 'mixamorigLeftHandRing4',
  pinky_01_l: 'mixamorigLeftHandPinky1',
  pinky_02_l: 'mixamorigLeftHandPinky2',
  pinky_03_l: 'mixamorigLeftHandPinky3',
  pinky_04_leaf_l: 'mixamorigLeftHandPinky4',

  thumb_01_r: 'mixamorigRightHandThumb1',
  thumb_02_r: 'mixamorigRightHandThumb2',
  thumb_03_r: 'mixamorigRightHandThumb3',
  thumb_04_leaf_r: 'mixamorigRightHandThumb4',
  index_01_r: 'mixamorigRightHandIndex1',
  index_02_r: 'mixamorigRightHandIndex2',
  index_03_r: 'mixamorigRightHandIndex3',
  index_04_leaf_r: 'mixamorigRightHandIndex4',
  middle_01_r: 'mixamorigRightHandMiddle1',
  middle_02_r: 'mixamorigRightHandMiddle2',
  middle_03_r: 'mixamorigRightHandMiddle3',
  middle_04_leaf_r: 'mixamorigRightHandMiddle4',
  ring_01_r: 'mixamorigRightHandRing1',
  ring_02_r: 'mixamorigRightHandRing2',
  ring_03_r: 'mixamorigRightHandRing3',
  ring_04_leaf_r: 'mixamorigRightHandRing4',
  pinky_01_r: 'mixamorigRightHandPinky1',
  pinky_02_r: 'mixamorigRightHandPinky2',
  pinky_03_r: 'mixamorigRightHandPinky3',
  pinky_04_leaf_r: 'mixamorigRightHandPinky4'
};

// Reverse map (normalized lowercase stripped of mixamorig / colons / underscores) -> internal bone name
export const REVERSE_MIXAMO_MAP = (() => {
  const out = new Map();
  const norm = s => s.toLowerCase().replace(/^mixamorig:?_?/, '').replace(/[^a-z0-9]/g, '');
  for (const [internal, mix] of Object.entries(MIXAMO_BONE_MAP)) {
    out.set(norm(mix), internal);
    out.set(internal.toLowerCase(), internal);
  }
  return { lookup: name => out.get(norm(name)) || out.get(name.toLowerCase()) || null };
})();

export const BONE_LABELS_TR = {
  pelvis: 'Kasık / Kalça (Pelvis)',
  hips: 'Kalça (Hips)',
  spine_01: 'Alt Bel (Spine 1)',
  spine_02: 'Orta Gövde (Spine 2)',
  spine_03: 'Göğüs (Chest)',
  neck_01: 'Boyun (Neck)',
  head: 'Baş / Çene (Head)',
  clavicle_l: 'Sol Köprücük (L Shoulder)',
  upperarm_l: 'Sol Üst Kol (L UpperArm)',
  lowerarm_l: 'Sol Dirsek (L Elbow)',
  hand_l: 'Sol Bilek (L Wrist)',
  clavicle_r: 'Sağ Köprücük (R Shoulder)',
  upperarm_r: 'Sağ Üst Kol (R UpperArm)',
  lowerarm_r: 'Sağ Dirsek (R Elbow)',
  hand_r: 'Sağ Bilek (R Wrist)',
  thigh_l: 'Sol Üst Bacak (L Thigh)',
  calf_l: 'Sol Diz (L Knee)',
  foot_l: 'Sol Ayak Bileği (L Ankle)',
  ball_l: 'Sol Ayak Ucu (L Toe)',
  thigh_r: 'Sağ Üst Bacak (R Thigh)',
  calf_r: 'Sağ Diz (R Knee)',
  foot_r: 'Sağ Ayak Bileği (R Ankle)',
  ball_r: 'Sağ Ayak Ucu (R Toe)'
};

export const RIG_TEMPLATES = {
  human: {
    id: 'human',
    icon: '🧍',
    nameEn: 'Humanoid (Mixamo Compatible)',
    nameTr: 'İnsan / Karakter (Mixamo Uyumlu)',
    nativeHeight: 1.83,
    trackingBone: 'pelvis',
    skeletonUrl: '/static/rigger/assets/human/skeleton.glb',
    sampleModelUrl: '/static/rigger/assets/human/model.glb',
    hasHands: true,
    animations: [
      { id: 'idle-a', file: 'idle-a.glb', en: 'Idle (Breathing)', tr: 'Bekleme (Nefes)', cat: 'idle', loop: true, defaultExport: true },
      { id: 'walk', file: 'walk.glb', en: 'Walk', tr: 'Yürüme', cat: 'move', loop: true, defaultExport: true },
      { id: 'jog', file: 'jog.glb', en: 'Jog / Run', tr: 'Koşma (Jog)', cat: 'move', loop: true, defaultExport: true },
      { id: 'sprint', file: 'sprint.glb', en: 'Fast Sprint', tr: 'Hızlı Depar', cat: 'move', loop: true, defaultExport: true },
      { id: 'jump-2', file: 'jump-2.glb', en: 'Jump', tr: 'Zıplama', cat: 'move', loop: false, defaultExport: true },
      { id: 'greeting', file: 'greeting.glb', en: 'Wave / Greeting', tr: 'El Sallama / Selam', cat: 'social', loop: false },
      { id: 'dance-charleston', file: 'dance-charleston.glb', en: 'Charleston Dance', tr: 'Charleston Dansı', cat: 'dance', loop: true },
      { id: 'dance-body-roll', file: 'dance-body-roll.glb', en: 'Body Roll Dance', tr: 'Ritim Dansı', cat: 'dance', loop: true },
      { id: 'dance-simple', file: 'dance-simple.glb', en: 'Party Dance', tr: 'Parti Dansı', cat: 'dance', loop: true },
      { id: 'moonwalk', file: 'moonwalk.glb', en: 'Moonwalk', tr: 'Moonwalk', cat: 'dance', loop: true },
      { id: 'dab', file: 'dab.glb', en: 'Dab Pose', tr: 'Dab Hareketi', cat: 'dance', loop: false },
      { id: 'backflip', file: 'backflip.glb', en: 'Backflip', tr: 'Ters Takla', cat: 'combat', loop: false },
      { id: 'roll', file: 'roll.glb', en: 'Dodge Roll', tr: 'Takla / Yuvarlanma', cat: 'combat', loop: false },
      { id: 'fighting-idle', file: 'fighting-idle.glb', en: 'Fighter Stance', tr: 'Dövüş Duruşu', cat: 'combat', loop: true },
      { id: 'punch-jab', file: 'punch-jab.glb', en: 'Jab Punch', tr: 'Sol Direk Yumruk', cat: 'combat', loop: false },
      { id: 'punch-cross', file: 'punch-cross.glb', en: 'Cross Punch', tr: 'Sağ Kroşe Yumruk', cat: 'combat', loop: false },
      { id: 'kick-roundhouse', file: 'kick-roundhouse.glb', en: 'Roundhouse Kick', tr: 'Döner Tekme', cat: 'combat', loop: false },
      { id: 'sword-regular-combo', file: 'sword-regular-combo.glb', en: 'Sword Slash Combo', tr: 'Kılıç Kombo', cat: 'combat', loop: false },
      { id: 'power-up', file: 'power-up.glb', en: 'Power Up Aura', tr: 'Güç Patlaması', cat: 'combat', loop: false },
      { id: 'run-anime', file: 'run-anime.glb', en: 'Anime Ninja Run', tr: 'Anime / Ninja Koşusu', cat: 'move', loop: true },
      { id: 'walk-happy', file: 'walk-happy.glb', en: 'Happy Walk', tr: 'Neşeli Yürüyüş', cat: 'move', loop: true },
      { id: 'crouch-walk', file: 'crouch-walk.glb', en: 'Stealth Crouch Walk', tr: 'Eğilerek Gizli Yürüyüş', cat: 'move', loop: true },
      { id: 'zombie-walk', file: 'zombie-walk.glb', en: 'Zombie Walk', tr: 'Zombi Yürüyüşü', cat: 'move', loop: true },
      { id: 'clapping', file: 'clapping.glb', en: 'Applause / Clapping', tr: 'Alkışlama', cat: 'social', loop: true },
      { id: 'cheer-two-arms', file: 'cheer-two-arms.glb', en: 'Victory Cheer', tr: 'Sevinç / Kutlama', cat: 'social', loop: false },
      { id: 'victory-fist-pump', file: 'victory-fist-pump.glb', en: 'Fist Pump', tr: 'Zafer Yumruğu', cat: 'social', loop: false },
      { id: 'salute', file: 'salute.glb', en: 'Salute', tr: 'Asker Selamı', cat: 'social', loop: false },
      { id: 'idle-foldarms', file: 'idle-foldarms.glb', en: 'Idle Folded Arms', tr: 'Kollar Bağlı Bekleme', cat: 'idle', loop: true },
      { id: 'idle-talking', file: 'idle-talking.glb', en: 'Talking Gesture', tr: 'Konuşma Hareketi', cat: 'social', loop: true },
      { id: 'sitting-idle', file: 'sitting-idle.glb', en: 'Sitting Idle', tr: 'Oturma', cat: 'idle', loop: true },
      { id: 'death-a', file: 'death-a.glb', en: 'Knockout / Fall', tr: 'Yere Düşme', cat: 'combat', loop: false },
      { id: 'rest-pose', file: 'rest-pose.glb', en: 'T-Pose / Rest Pose', tr: 'T-Pose (Başlangıç)', cat: 'idle', loop: true }
    ]
  },
  fox: {
    id: 'fox',
    icon: '🦊',
    nameEn: 'Quadruped (Wolf / Dog / Cat / Fox)',
    nameTr: '4 Ayaklı Hayvan (Kurt / Köpek / Kedi)',
    nativeHeight: 1.694,
    trackingBone: 'hips',
    skeletonUrl: '/static/rigger/assets/fox/skeleton.glb',
    sampleModelUrl: '/static/rigger/assets/fox/model.glb',
    hasHands: false,
    animations: [
      { id: 'idle', file: 'idle.glb', en: 'Idle', tr: 'Bekleme', cat: 'idle', loop: true, defaultExport: true },
      { id: 'walk', file: 'walk.glb', en: 'Walk', tr: 'Yürüme', cat: 'move', loop: true, defaultExport: true },
      { id: 'trot', file: 'trot.glb', en: 'Trot', tr: 'Tırıs Koşu', cat: 'move', loop: true, defaultExport: true },
      { id: 'run', file: 'run.glb', en: 'Gallop / Run', tr: 'Dörtnala Koşma', cat: 'move', loop: true, defaultExport: true },
      { id: 'jump', file: 'jump.glb', en: 'Jump', tr: 'Sıçrama', cat: 'move', loop: false },
      { id: 'sit', file: 'sit.glb', en: 'Sit', tr: 'Oturma', cat: 'idle', loop: false },
      { id: 'idle-alert', file: 'idle-alert.glb', en: 'Alert Stance', tr: 'Tetikte Bekleme', cat: 'idle', loop: true },
      { id: 'bark', file: 'bark.glb', en: 'Bark', tr: 'Havlama', cat: 'social', loop: false },
      { id: 'howl', file: 'howl.glb', en: 'Howl', tr: 'Uluma', cat: 'social', loop: false },
      { id: 'rest-pose', file: 'rest-pose.glb', en: 'Rest Pose', tr: 'Sabit Duruş', cat: 'idle', loop: true }
    ]
  },
  dragon: {
    id: 'dragon',
    icon: '🐉',
    nameEn: 'Winged Dragon / Wyvern',
    nameTr: 'Kanatlı Ejderha',
    nativeHeight: 1.309,
    trackingBone: 'hips',
    skeletonUrl: '/static/rigger/assets/dragon/skeleton.glb',
    sampleModelUrl: '/static/rigger/assets/dragon/model.glb',
    hasHands: false,
    animations: [
      { id: 'idle', file: 'idle.glb', en: 'Idle', tr: 'Bekleme', cat: 'idle', loop: true, defaultExport: true },
      { id: 'walk', file: 'walk.glb', en: 'Walk', tr: 'Yürüme', cat: 'move', loop: true, defaultExport: true },
      { id: 'fly-flap', file: 'fly-flap.glb', en: 'Flying Wing Flap', tr: 'Kanat Çırparak Uçuş', cat: 'move', loop: true, defaultExport: true },
      { id: 'fly-glide', file: 'fly-glide.glb', en: 'Soaring Glide', tr: 'Süzülerek Uçuş', cat: 'move', loop: true },
      { id: 'fire-breath', file: 'fire-breath.glb', en: 'Fire Breath', tr: 'Ateş Püskürtme', cat: 'combat', loop: false, defaultExport: true },
      { id: 'roar', file: 'roar.glb', en: 'Roar', tr: 'Kükreme', cat: 'social', loop: false },
      { id: 'attack', file: 'attack.glb', en: 'Bite Attack', tr: 'Saldırı', cat: 'combat', loop: false },
      { id: 'rest-pose', file: 'rest-pose.glb', en: 'Rest Pose', tr: 'Sabit Duruş', cat: 'idle', loop: true }
    ]
  },
  bird: {
    id: 'bird',
    icon: '🦅',
    nameEn: 'Bird / Eagle',
    nameTr: 'Kuş / Kartal',
    nativeHeight: 0.719,
    trackingBone: 'hips',
    skeletonUrl: '/static/rigger/assets/bird/skeleton.glb',
    sampleModelUrl: '/static/rigger/assets/bird/model.glb',
    hasHands: false,
    animations: [
      { id: 'idle', file: 'idle.glb', en: 'Perched Idle', tr: 'Tüneme / Bekleme', cat: 'idle', loop: true, defaultExport: true },
      { id: 'flap', file: 'flap.glb', en: 'Fly Flap', tr: 'Kanat Çırpma', cat: 'move', loop: true, defaultExport: true },
      { id: 'glide', file: 'glide.glb', en: 'Glide', tr: 'Havada Süzülme', cat: 'move', loop: true, defaultExport: true },
      { id: 'take-off', file: 'take-off.glb', en: 'Take Off', tr: 'Kalkış', cat: 'move', loop: false },
      { id: 'walk', file: 'walk.glb', en: 'Ground Walk', tr: 'Yerde Yürüme', cat: 'move', loop: true },
      { id: 'rest-pose', file: 'rest-pose.glb', en: 'Rest Pose', tr: 'Sabit Duruş', cat: 'idle', loop: true }
    ]
  }
};
