// Anh xem truoc cho file STL/3MF: ve bang mot renderer an, cache theo url+kich thuoc.
import * as THREE from "three";
import { STLLoader } from "three/addons/loaders/STLLoader.js";
import { ThreeMFLoader } from "three/addons/loaders/3MFLoader.js";

let renderer: THREE.WebGLRenderer | null = null;
const cache = new Map<string, Promise<string>>();
const models = new Map<string, Promise<THREE.Object3D>>();
let chain: Promise<unknown> = Promise.resolve(); // ve lan luot, mot renderer

function loadModel(url: string): Promise<THREE.Object3D> {
  if (!models.has(url)) models.set(url, (async () => {
    const buf = await (await fetch(url)).arrayBuffer();
    if (/\.stl$/i.test(url)) {
      const g = new STLLoader().parse(buf);
      g.computeVertexNormals();
      return new THREE.Mesh(g);
    }
    return new ThreeMFLoader().parse(buf);
  })());
  return models.get(url)!;
}

export function thumbnail(url: string, size: number): Promise<string> {
  const key = `${url}|${size}`;
  if (cache.has(key)) return cache.get(key)!;
  const p = (chain = chain.catch(() => {}).then(async () => {
    const obj = await loadModel(url);
    renderer ??= new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    renderer.setSize(size, size, false);
    const scene = new THREE.Scene();
    const mat = new THREE.MeshStandardMaterial({ color: 0xc8cbd0, roughness: 0.55 });
    const o = obj.clone();
    o.traverse((m) => { if ((m as THREE.Mesh).isMesh) (m as THREE.Mesh).material = mat; });
    o.rotation.x = -Math.PI / 2; // Z-up (mm) -> Y-up
    scene.add(o);
    const box = new THREE.Box3().setFromObject(o);
    const c = box.getCenter(new THREE.Vector3());
    const r = box.getBoundingSphere(new THREE.Sphere()).radius || 1;
    const cam = new THREE.PerspectiveCamera(30, 1, r / 100, r * 100);
    cam.position.copy(c).add(new THREE.Vector3(1, 0.9, 1.3).normalize().multiplyScalar(r / Math.sin(THREE.MathUtils.degToRad(15)) * 1.05));
    cam.lookAt(c);
    const key1 = new THREE.DirectionalLight(0xffffff, 2.2); key1.position.set(1, 2, 1.5);
    const fill = new THREE.DirectionalLight(0xffffff, 0.7); fill.position.set(-1.5, 0.5, -1);
    scene.add(key1, fill, new THREE.AmbientLight(0xffffff, 0.5));
    renderer.render(scene, cam);
    return renderer.domElement.toDataURL("image/png");
  })) as Promise<string>;
  cache.set(key, p);
  return p;
}
