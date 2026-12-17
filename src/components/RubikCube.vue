<!--
  مكعب روبيك 3D (three.js) — نسخة فاتحة بألوان نهج
  - بيلف لوحده ببطء، وكل شوية طبقة منه بتلف 90° كأن حد بيحلّه
  - بيميل ناحية الماوس شوية
  - three.js بيتحمّل lazy (dynamic import) عشان ميأخرش أول تحميل للصفحة
  - بيوقف الرسم لما يخرج من الشاشة أو التاب يتقفل، وبيحترم prefers-reduced-motion
-->
<template>
  <div ref="wrap" class="rubik" :class="{ 'rubik--ready': ready }" aria-hidden="true">
    <canvas ref="canvas" class="rubik__canvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'

const wrap = ref(null)
const canvas = ref(null)
const ready = ref(false)

let cleanup = () => { }

// ألوان نهج
const TEAL = '#163F45'
const AQUA = '#79CDCF'

/* ---------- textures مرسومة على canvas ---------- */
function speckleTexture(THREE) {
  const s = 256
  const c = document.createElement('canvas')
  c.width = c.height = s
  const g = c.getContext('2d')
  g.fillStyle = '#e7ebeb'
  g.fillRect(0, 0, s, s)
  for (let i = 0; i < 9000; i++) {
    const v = 150 + Math.random() * 105
    const mint = Math.random() < 0.18
    g.fillStyle = mint ? `rgba(121,205,207,${0.5 + Math.random() * 0.5})` : `rgb(${v},${v + 4},${v + 2})`
    const r = Math.random() < 0.85 ? 1 : 2
    g.fillRect(Math.random() * s, Math.random() * s, r, r)
  }
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 4
  return t
}

function dotGridTexture(THREE) {
  const s = 256
  const c = document.createElement('canvas')
  c.width = c.height = s
  const g = c.getContext('2d')
  g.fillStyle = '#f2f9fa'
  g.fillRect(0, 0, s, s)
  const n = 18
  const step = s / n
  g.fillStyle = '#bfd3d4'
  for (let y = 0; y < n; y++) {
    for (let x = 0; x < n; x++) {
      g.beginPath()
      g.arc(step * (x + 0.5), step * (y + 0.5), step * 0.22, 0, Math.PI * 2)
      g.fill()
    }
  }
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 4
  return t
}

/* ---------- helpers ---------- */
const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)

onMounted(async () => {
  const el = wrap.value
  const cv = canvas.value
  if (!el || !cv) return

  let THREE, RoundedBoxGeometry, RoomEnvironment
  try {
    ;[THREE, { RoundedBoxGeometry }, { RoomEnvironment }] = await Promise.all([
      import('three'),
      import('three/examples/jsm/geometries/RoundedBoxGeometry.js'),
      import('three/examples/jsm/environments/RoomEnvironment.js'),
    ])
  } catch (e) {
    return // لو three فشل يتحمّل، الهيرو يفضل شغال من غير المكعب
  }
  if (!wrap.value) return // الكومبوننت اتشال قبل ما three يخلص تحميل

  let renderer
  try {
    renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, powerPreference: 'high-performance' })
  } catch (e) {
    return // مفيش WebGL
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.05

  const scene = new THREE.Scene()
  const pmrem = new THREE.PMREMGenerator(renderer)
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture
  scene.environment = envTex

  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 100)
  camera.position.set(0, 0, 13.5)

  // إضاءة: مفتاحية من فوق يمين + ملء خفيف
  const key = new THREE.DirectionalLight('#ffffff', 2.2)
  key.position.set(5, 8, 6)
  scene.add(key)
  const rim = new THREE.DirectionalLight('#ddf1f2', 0.9)
  rim.position.set(-6, -2, -4)
  scene.add(rim)
  scene.add(new THREE.HemisphereLight('#ffffff', '#c6cfd1', 0.6))

  // الخامات
  const speckle = speckleTexture(THREE)
  const dots = dotGridTexture(THREE)
  const mats = {
    pearl: new THREE.MeshPhysicalMaterial({ color: '#f5f9f9', roughness: 0.32, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.2 }),
    frost: new THREE.MeshPhysicalMaterial({ color: '#e7ebeb', roughness: 0.6, metalness: 0.05, sheen: 1, sheenColor: '#ffffff', sheenRoughness: 0.5 }),
    speckle: new THREE.MeshPhysicalMaterial({ map: speckle, roughnessMap: speckle, roughness: 0.75, metalness: 0.35, clearcoat: 0.4, clearcoatRoughness: 0.4 }),
    dots: new THREE.MeshPhysicalMaterial({ map: dots, roughness: 0.5, metalness: 0.1, clearcoat: 0.6, clearcoatRoughness: 0.3 }),
    aqua: new THREE.MeshPhysicalMaterial({ color: AQUA, roughness: 0.28, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.15 }),
    teal: new THREE.MeshPhysicalMaterial({ color: TEAL, roughness: 0.22, metalness: 0.25, clearcoat: 1, clearcoatRoughness: 0.1 }),
  }
  // توزيع ثابت (مش عشوائي) عشان الشكل يبقى متوازن كل مرة
  // index = (x+1)*9 + (y+1)*3 + (z+1)  — رقم 13 هو القلب (مش بيبان)
  const layout = [
    'aqua', 'pearl', 'speckle', 'pearl', 'frost', 'pearl', 'dots', 'pearl', 'teal',
    'pearl', 'dots', 'pearl', 'speckle', 'pearl', 'frost', 'teal', 'pearl', 'aqua',
    'teal', 'pearl', 'frost', 'pearl', 'speckle', 'dots', 'pearl', 'speckle', 'pearl',
  ]

  const SIZE = 1
  const GAP = 0.055
  const STEP = SIZE + GAP
  const geo = new RoundedBoxGeometry(SIZE, SIZE, SIZE, 5, 0.13)

  const root = new THREE.Group() // الميل العام + parallax
  const cube = new THREE.Group() // اللف البطيء
  root.add(cube)
  scene.add(root)

  const cubies = []
  let i = 0
  for (let x = -1; x <= 1; x++) {
    for (let y = -1; y <= 1; y++) {
      for (let z = -1; z <= 1; z++) {
        const m = new THREE.Mesh(geo, mats[layout[i++]])
        m.position.set(x * STEP, y * STEP, z * STEP)
        cube.add(m)
        cubies.push(m)
      }
    }
  }

  // زاوية البداية: ركن المكعب في وش المشاهد (زي الريفرنس)
  root.rotation.set(0.5, 0.72, 0.08)

  /* ---------- لف الطبقات ---------- */
  const AXES = ['x', 'y', 'z']
  const pivot = new THREE.Group()
  cube.add(pivot)
  let move = null // { axis, dir, start, dur, items }
  let lastMove = null
  let nextMoveAt = 1.2
  const HALF_PI = Math.PI / 2

  function startMove(now) {
    let axis, layer, dir
    do {
      axis = AXES[Math.floor(Math.random() * 3)]
      layer = Math.floor(Math.random() * 3) - 1
      dir = Math.random() < 0.5 ? 1 : -1
    } while (lastMove && lastMove.axis === axis && lastMove.layer === layer) // متلفش نفس الطبقة مرتين ورا بعض
    lastMove = { axis, layer }

    pivot.rotation.set(0, 0, 0)
    pivot.updateMatrixWorld()
    const items = cubies.filter((c) => Math.round(c.position[axis] / STEP) === layer)
    items.forEach((c) => pivot.attach(c))
    move = { axis, dir, start: now, dur: 1.3, items }
  }

  const snapEuler = new THREE.Euler()
  function endMove() {
    pivot.rotation[move.axis] = move.dir * HALF_PI
    pivot.updateMatrixWorld()
    move.items.forEach((c) => {
      cube.attach(c)
      // تقريب عشان الأخطاء الصغيرة متتراكمش
      c.position.set(
        Math.round(c.position.x / STEP) * STEP,
        Math.round(c.position.y / STEP) * STEP,
        Math.round(c.position.z / STEP) * STEP,
      )
      snapEuler.setFromQuaternion(c.quaternion)
      c.rotation.set(
        Math.round(snapEuler.x / HALF_PI) * HALF_PI,
        Math.round(snapEuler.y / HALF_PI) * HALF_PI,
        Math.round(snapEuler.z / HALF_PI) * HALF_PI,
      )
    })
    pivot.rotation.set(0, 0, 0)
    move = null
  }

  /* ---------- المقاس ---------- */
  function resize() {
    const w = el.clientWidth
    const h = el.clientHeight
    if (!w || !h) return
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    camera.updateProjectionMatrix()
  }
  const ro = new ResizeObserver(resize)
  ro.observe(el)
  resize()

  /* ---------- الماوس ---------- */
  const pointer = { x: 0, y: 0 }
  const tilt = { x: 0, y: 0 }
  const onPointer = (e) => {
    pointer.x = (e.clientX / window.innerWidth) * 2 - 1
    pointer.y = (e.clientY / window.innerHeight) * 2 - 1
  }
  window.addEventListener('pointermove', onPointer, { passive: true })

  /* ---------- اللوب ---------- */
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const clock = new THREE.Clock()
  let elapsed = 0
  let raf = 0
  let visible = true

  function frame() {
    raf = 0
    const dt = Math.min(clock.getDelta(), 0.05)
    elapsed += dt

    // ميل ناحية الماوس (ناعم)
    tilt.x += (pointer.y * 0.12 - tilt.x) * 0.05
    tilt.y += (pointer.x * 0.18 - tilt.y) * 0.05
    root.rotation.x = 0.5 + tilt.x
    root.rotation.y = 0.72 + tilt.y
    root.position.y = Math.sin(elapsed * 0.8) * 0.08

    cube.rotation.y = elapsed * 0.5

    if (move) {
      const p = Math.min((elapsed - move.start) / move.dur, 1)
      pivot.rotation[move.axis] = move.dir * HALF_PI * easeInOutCubic(p)
      if (p >= 1) {
        endMove()
        nextMoveAt = elapsed + 1.6 + Math.random() * 1.2
      }
    } else if (elapsed >= nextMoveAt) {
      startMove(elapsed)
    }

    renderer.render(scene, camera)
    if (visible && !document.hidden) raf = requestAnimationFrame(frame)
  }

  const play = () => {
    if (reduceMotion || raf || !visible || document.hidden) return
    clock.getDelta() // متعدّش الوقت اللي فات وهو واقف
    raf = requestAnimationFrame(frame)
  }

  const io = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting
    if (visible) play()
  })
  io.observe(el)
  const onVis = () => { if (!document.hidden) play() }
  document.addEventListener('visibilitychange', onVis)

  if (reduceMotion) {
    renderer.render(scene, camera) // صورة ثابتة
  } else {
    play()
  }
  requestAnimationFrame(() => { ready.value = true })

  cleanup = () => {
    if (raf) cancelAnimationFrame(raf)
    io.disconnect()
    ro.disconnect()
    window.removeEventListener('pointermove', onPointer)
    document.removeEventListener('visibilitychange', onVis)
    geo.dispose()
    Object.values(mats).forEach((m) => m.dispose())
    speckle.dispose()
    dots.dispose()
    envTex.dispose()
    pmrem.dispose()
    renderer.dispose()
  }
})

onBeforeUnmount(() => cleanup())
</script>

<style scoped>
.rubik {
  position: relative;
  width: 100%;
  height: 100%;
  opacity: 0;
  transform: scale(0.96);
  transition: opacity 1.2s ease, transform 1.4s cubic-bezier(0.22, 1, 0.36, 1);
}

.rubik--ready {
  opacity: 1;
  transform: none;
}

.rubik__canvas {
  display: block;
  width: 100%;
  height: 100%;
}
</style>
