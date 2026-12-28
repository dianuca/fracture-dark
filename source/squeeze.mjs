// Makes the models small enough for a phone: node squeeze.mjs in.glb out.glb   (needs @gltf-transform/* and meshoptimizer)
import { createRequire } from 'module'; const req = createRequire('/tmp/gt/'), at = p => import(req.resolve(p));
const { NodeIO } = await at('@gltf-transform/core'), { reorder, quantize, dedup, prune, weld } = await at('@gltf-transform/functions'), { ALL_EXTENSIONS, EXTMeshoptCompression } = await at('@gltf-transform/extensions'), { MeshoptEncoder, MeshoptDecoder } = await at('meshoptimizer');
await MeshoptEncoder.ready; const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }); const [, , a, b] = process.argv, d = await io.read(a);
await d.transform(weld(), quantize({ pattern: /^(POSITION|NORMAL|TEXCOORD_1)$/, quantizePosition: 16, quantizeNormal: 10, quantizeTexcoord: 14 }), reorder({ encoder: MeshoptEncoder, target: 'size' }));
d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE }); await io.write(b, d);
