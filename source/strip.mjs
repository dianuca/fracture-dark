// Takes the pictures out of a model whose materials share names with the house: node strip.mjs file.glb
import { createRequire } from 'module'; const req = createRequire('/tmp/gt/'), at = p => import(req.resolve(p));
const { NodeIO } = await at('@gltf-transform/core'), { ALL_EXTENSIONS } = await at('@gltf-transform/extensions'), { MeshoptEncoder, MeshoptDecoder } = await at('meshoptimizer');
await MeshoptEncoder.ready; await MeshoptDecoder.ready; const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }), f = process.argv[2], d = await io.read(f);
for (const t of d.getRoot().listTextures()) t.dispose(); await io.write(f, d);
