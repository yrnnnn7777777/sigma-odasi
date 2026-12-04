import sys, os
from pxr import Usd, UsdGeom, UsdShade, Sdf, Gf, UsdUtils

OUT = sys.argv[1]
SCALES = [0.4,0.5,0.6,0.7,0.85,1.0,1.2,1.4,1.7,2.0,2.4,2.8,3.4]
# standart masa (metre): 120 x 70 x 75, tabla 3 cm, ayak 5x5
W, D, H, T, L = 1.20, 0.70, 0.75, 0.03, 0.05

def box(stage, path, cx, cy, cz, sx, sy, sz, mat):
    m = UsdGeom.Mesh.Define(stage, path)
    x0,x1 = cx-sx/2, cx+sx/2; y0,y1 = cy-sy/2, cy+sy/2; z0,z1 = cz-sz/2, cz+sz/2
    P = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    faces = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)]
    pts, idx, cnt, nrm = [], [], [], []
    normals = [(0,0,-1),(0,0,1),(0,-1,0),(0,1,0),(1,0,0),(-1,0,0)]
    for f, n in zip(faces, normals):
        for i in f:
            idx.append(len(pts)); pts.append(P[i]); nrm.append(n)
        cnt.append(4)
    m.CreatePointsAttr([Gf.Vec3f(*p) for p in pts])
    m.CreateFaceVertexCountsAttr(cnt); m.CreateFaceVertexIndicesAttr(idx)
    m.CreateNormalsAttr([Gf.Vec3f(*n) for n in nrm]); m.SetNormalsInterpolation('faceVarying')
    m.CreateSubdivisionSchemeAttr('none')
    m.CreateExtentAttr([Gf.Vec3f(x0,y0,z0), Gf.Vec3f(x1,y1,z1)])
    UsdShade.MaterialBindingAPI.Apply(m.GetPrim()).Bind(mat)

def material(stage, path, rgb, rough):
    mat = UsdShade.Material.Define(stage, path)
    sh = UsdShade.Shader.Define(stage, path + '/PBR')
    sh.CreateIdAttr('UsdPreviewSurface')
    sh.CreateInput('diffuseColor', Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(*rgb))
    sh.CreateInput('roughness', Sdf.ValueTypeNames.Float).Set(rough)
    sh.CreateInput('metallic', Sdf.ValueTypeNames.Float).Set(0.0)
    mat.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(), 'surface')
    return mat

for i, s in enumerate(SCALES, 1):
    name = f'masa_{i:02d}'
    usda = os.path.join(OUT, name + '.usdc')
    stage = Usd.Stage.CreateNew(usda)
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    UsdGeom.SetStageMetersPerUnit(stage, 1.0)
    root = UsdGeom.Xform.Define(stage, '/Masa'); stage.SetDefaultPrim(root.GetPrim())
    top = material(stage, '/Masa/Mat/Tabla', (0.80, 0.70, 0.56), 0.6)
    leg = material(stage, '/Masa/Mat/Ayak', (0.22, 0.22, 0.24), 0.5)
    w,d,h,t,l = W*s, D*s, H*s, T*s, L*s
    box(stage, '/Masa/Tabla', 0, h - t/2, 0, w, t, d, top)
    for j,(sx,sz) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]):
        box(stage, f'/Masa/Ayak{j}', sx*(w/2 - l/2), (h - t)/2, sz*(d/2 - l/2), l, h - t, l, leg)
    stage.GetRootLayer().Save()
    ok = UsdUtils.CreateNewARKitUsdzPackage(Sdf.AssetPath(usda), os.path.join(OUT, name + '.usdz'))
    os.remove(usda)
    print(name, s, round(h*100), 'cm', 'ok' if ok else 'FAIL')
