# Day 09 - Track 10 Fork Rebrand Factory - 2026-12-27

Six forks. All permissive licences. EU names. Upstream licence notices kept whole. Original authorship not claimed.

| # | New repo | Upstream | Licence | Upgrade (eudeploy) | Head commit | Tests |
|---|----------|----------|---------|---------------------|-------------|-------|
| 1 | [fieldmesh-eu](https://github.com/ashwinsriramoju296/fieldmesh-eu) | pyvista/pyvista | MIT | mesh_quality: bounds, area, volume, watertight | [3b39c89](https://github.com/ashwinsriramoju296/fieldmesh-eu/commit/3b39c893bf1b3d54040c994ee8c9f0a974a76d1e) | 6 passed |
| 2 | [climategrid-eu](https://github.com/ashwinsriramoju296/climategrid-eu) | pydata/xarray | Apache-2.0 | degree_days: HDD/CDD, cooling kWh, monthly totals | [ac5e22d](https://github.com/ashwinsriramoju296/climategrid-eu/commit/ac5e22d9ddd1d197c635d6c1f0602876cc0dc81a) | 6 passed |
| 3 | [georef-eu](https://github.com/ashwinsriramoju296/georef-eu) | pyproj4/pyproj | MIT | utm: zone lookup, WGS84 UTM forward and inverse | [358aa45](https://github.com/ashwinsriramoju296/georef-eu/commit/358aa45245acec9e498ff9a13c2a5eb3629245a4) | 6 passed |
| 4 | [chemforge-eu](https://github.com/ashwinsriramoju296/chemforge-eu) | rdkit/rdkit | BSD-3-Clause | formula: parser with nested groups, molar mass | [85ad8a2](https://github.com/ashwinsriramoju296/chemforge-eu/commit/85ad8a204c8b8d244c4b4758dcd280c0db0666c4) | 6 passed |
| 5 | [chunkstore-eu](https://github.com/ashwinsriramoju296/chunkstore-eu) | zarr-developers/zarr-python | MIT | chunk_planner: chunk shape for byte target, grid | [595244c](https://github.com/ashwinsriramoju296/chunkstore-eu/commit/595244c19448ff7fdb6b7cf8de8232dc20843b93) | 6 passed |
| 6 | [gridgraph-eu](https://github.com/ashwinsriramoju296/gridgraph-eu) | networkx/networkx | BSD-3-Clause | outage: shortest path, components, N-1 impact | [dcc585e](https://github.com/ashwinsriramoju296/gridgraph-eu/commit/dcc585e97733ae79454cf969ace775eb4d7e0c39) | 6 passed |

Total: 36 tests passed with `python3 -m unittest discover -s eudeploy -t . -v`, run on the files fetched from each fork.

## Licence notes
- pyvista: GitHub API MIT, LICENSE MIT.
- xarray: GitHub API Apache-2.0, LICENSE Apache-2.0.
- pyproj: GitHub API MIT, LICENSE MIT.
- rdkit: GitHub API BSD-3-Clause, upstream licence files kept.
- zarr-python: GitHub API MIT, LICENSE MIT.
- networkx: GitHub API NOASSERTION; LICENSE.txt reads "NetworkX is distributed with the 3-clause BSD license", so real licence BSD-3-Clause. Notice kept.
- CadQuery: GitHub API NOASSERTION; LICENSE reads Apache-2.0. Checked, not needed.

## Skipped repos
- None on licence. All six selected repos passed the licence rule.
- SimPy: owner lookup returned 404, not used.
- Others in pool not used today: trimesh, Open3D, onnx, napari, dask, rioxarray, geopandas, pint, CadQuery.

## Notes
- day08.md in ashwinsriramoju296/dataview-eu at commit 52351ae returned 404 (commit not found). The day 8 shape was taken from the Day 8 Notion page under the Track 10 log.
- No fork call returned 403. No repo needed a retry.
- Each fork has EU-REBRAND.md, a Dockerfile, and eudeploy/ with one module and one unittest file. No upstream file was edited.
