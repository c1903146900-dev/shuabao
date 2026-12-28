# C500 independent art study (not production)
Parent: C499 exact source checkpoint. Restore C499, then in root: gzip -dc from-C499.patch.gz | patch -p1; concatenate all asset-000 through asset-009 in order, verify SHA-256 for archive, extract to src/ with tar -xzf. Original runtime source/assets, not internal concept/reference image, dist, or capture media. The authored meshes and rig are real game-engine assets; fixed-step video is not a real-time performance benchmark. Online trial unchanged. User rejected this initial art direction quality; retained for comparison/recovery, not approved for integration.

Validation: reconstructed C499 locally with exact patch and archive, diff -qr no changes excluding dist, reference and cache; node lab/asset-rig-check.mjs verified weighted geometry, GPU buffers, IK and eye mesh.

SHA256:
466210c005a52bc5deaa685a5879246ffe41b32b497bb7eecb773ca61e70d4cc  from-C499.patch
293a26ef80724d28c0084e627bc49ed7d052be9610c70e38ac51ee4cb37b038f  from-C499.patch.gz
db7a8af33fba012b0bbf292a724a65b4203f2042c17c5d269a7eba4e65328b4c  story-asset.tar.gz
338edbb9acec5db2de4681fef259d02d8646f32a143086d9977f64877ef30a2a  asset-000
7bbaf2aa00feaa049e24f48571cf2e7ecf6bb52b6e8da38d135d96aab94741cd  asset-001
00f90f609c7c3893b6309f80c97e7c0aaa1e9b2b096fa7534bb0269d65044a9b  asset-002
957e8791bb4ab8e4eb5cfac8935166460a2e0abcbb96c451457fab450ee227e4  asset-003
c9756a3df788f01fbcfc3f533bcc94795b51a7fd32eaeb249f23f479904ddd3b  asset-004
24845f28d8792facd3353c90831bebb6ee18a41a6029296590c54e3957b0a7b6  asset-005
d81f1d6ebea997d202a38cae5ea47aea59ca87e672f6ba10100b3efb0ed63057  asset-006
22ced7e297abfc383db08dc14cfa3f9f642abdbdeb666449a6b5e391cb6c5ab6  asset-007
c3f68b822d9059aa0fd670fa88ee39742d27f7819e99d9470a382dd65fe92642  asset-008
ba426ec98ba0dda725cd5949377502edbd9c3b40de4abd5aa0592f83e6431757  asset-009

