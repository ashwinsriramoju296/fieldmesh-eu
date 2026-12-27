"""Triangle mesh checks for fieldmesh-eu (MIT upstream: pyvista/pyvista)."""


def _edge_key(a, b):
    return (a, b) if a <= b else (b, a)


def _area(tri):
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = tri
    ux, uy, uz = bx - ax, by - ay, bz - az
    vx, vy, vz = cx - ax, cy - ay, cz - az
    nx = uy * vz - uz * vy
    ny = uz * vx - ux * vz
    nz = ux * vy - uy * vx
    return 0.5 * (nx * nx + ny * ny + nz * nz) ** 0.5


def _signed_volume(tri):
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = tri
    nx = by * cz - bz * cy
    ny = bz * cx - bx * cz
    nz = bx * cy - by * cx
    return (ax * nx + ay * ny + az * nz) / 6.0


def mesh_report(triangles):
    """Return bounds, area, volume and watertight flag for a triangle list."""
    tris = list(triangles)
    if not tris:
        raise ValueError("mesh needs at least one triangle")
    points = set()
    edges = {}
    area = 0.0
    volume = 0.0
    for tri in tris:
        if len(tri) != 3:
            raise ValueError("each triangle needs three points")
        for p in tri:
            if len(p) != 3:
                raise ValueError("each point needs x, y, z")
            points.add(tuple(p))
        for i in range(3):
            key = _edge_key(tuple(tri[i]), tuple(tri[(i + 1) % 3]))
            edges[key] = edges.get(key, 0) + 1
        area += _area(tri)
        volume += _signed_volume(tri)
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    zs = [p[2] for p in points]
    return {
        "triangle_count": len(tris),
        "vertex_count": len(points),
        "bounds": ((min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))),
        "surface_area": round(area, 6),
        "enclosed_volume": round(abs(volume), 6),
        "watertight": all(count == 2 for count in edges.values()),
    }
