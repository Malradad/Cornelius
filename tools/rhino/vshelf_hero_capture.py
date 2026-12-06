# -*- coding: utf-8 -*-
"""
V-Shelf hero shot: camera, flat materials, curtain off, 4:5 capture.

HOW TO RUN (Rhino 7 or 8)
  1. Open your model. Click inside the Perspective viewport so it is active.
  2. Type  RunPythonScript  and pick this file
     (Rhino 8: you can also open it in ScriptEditor and press Run).
  3. Answer the prompts in the command line:
       - select the cabinet (box, doors, flaps, knobs; NOT the rods)
       - which way the cabinet front faces, which side the camera goes
       - floor height (Z)
       - optional: select the curtain to hide
       - optional: select the wood parts -> flat green
       - optional: select the fabric triangle -> flat olive
       - choose where to save the PNG

WHAT IT DOES
  - Camera 8'-8" in front of the cabinet face, 5'-0" to the side (30 deg off
    the face, 10' away), 5'-0" above the floor, 35 mm lens. Camera and target
    sit at the same height, so verticals stay vertical (two-point look).
  - Leaves your display mode alone (Rendered/Raytraced with your sun).
  - Captures 1600 x 2000 px (4:5 portrait), no grid, no axes, no label.

Distances are in inches and converted to your model units automatically.
To adjust the framing, change the numbers below and run it again.
"""

import Rhino
import rhinoscriptsyntax as rs
import scriptcontext as sc
import System.Drawing as sd
import System.Drawing.Imaging as sdi

# ---- settings (inches) ---------------------------------------------------
DIST_IN_FRONT = 104.0   # 8'-8"  in front of the cabinet face
DIST_TO_SIDE = 60.0     # 5'-0"  to the side  -> 30 deg, 10' away
CAMERA_HEIGHT = 60.0    # 5'-0"  above the floor (top of cabinet is 57 1/4")
LENS_MM = 35.0
WIDTH, HEIGHT = 1600, 2000          # 4:5 portrait for Instagram
GREEN = (46, 88, 52)                # flat stand-in for the stained birch
OLIVE = (110, 108, 80)              # flat stand-in for the linen
# --------------------------------------------------------------------------


def inches(value):
    """Inches -> model units."""
    scale = Rhino.RhinoMath.UnitScale(Rhino.UnitSystem.Inches,
                                      sc.doc.ModelUnitSystem)
    return value * scale


def flat_material(ids, rgb, name):
    """Give objects one new matte, untextured material."""
    if not ids:
        return
    index = sc.doc.Materials.Add()
    mat = sc.doc.Materials[index]
    mat.Name = name
    mat.DiffuseColor = sd.Color.FromArgb(rgb[0], rgb[1], rgb[2])
    mat.Shine = 0.0
    mat.Reflectivity = 0.0
    mat.CommitChanges()
    for oid in ids:
        obj = sc.doc.Objects.FindId(oid)
        if obj is None:
            continue
        attr = obj.Attributes.Duplicate()
        attr.MaterialIndex = index
        attr.MaterialSource = \
            Rhino.DocObjects.ObjectMaterialSource.MaterialFromObject
        sc.doc.Objects.ModifyAttributes(obj, attr, True)


def main():
    view = sc.doc.Views.ActiveView
    if view is None:
        print("Click inside the Perspective viewport first, then run again.")
        return

    cab = rs.GetObjects("Select the cabinet (box, doors, flaps, knobs - "
                        "NOT the rods)", preselect=True)
    if not cab:
        return

    pts = rs.BoundingBox(cab)
    xs = [p.X for p in pts]
    ys = [p.Y for p in pts]
    zs = [p.Z for p in pts]
    cx = (min(xs) + max(xs)) / 2.0
    cy = (min(ys) + max(ys)) / 2.0
    cz = (min(zs) + max(zs)) / 2.0

    front = rs.GetString("Which way does the cabinet FRONT face? "
                         "(MinusY = toward you in the Front view)",
                         "MinusY", ["MinusY", "PlusY", "MinusX", "PlusX"])
    if not front:
        return
    side = rs.GetString("Camera on which side, as you stand facing the "
                        "cabinet? (Left = sunlit end if the windows are on "
                        "your left)", "Left", ["Left", "Right"])
    if not side:
        return
    floor_z = rs.GetReal("Floor height Z (model units)", 0.0)
    if floor_z is None:
        return

    V = Rhino.Geometry.Vector3d
    P = Rhino.Geometry.Point3d
    normals = {
        "MinusY": (V(0, -1, 0), P(cx, min(ys), cz)),
        "PlusY": (V(0, 1, 0), P(cx, max(ys), cz)),
        "MinusX": (V(-1, 0, 0), P(min(xs), cy, cz)),
        "PlusX": (V(1, 0, 0), P(max(xs), cy, cz)),
    }
    n, face_centre = normals[front]
    forward = -n                                  # viewer looks at the face
    left = V.CrossProduct(V.ZAxis, forward)       # viewer's left
    lateral = left if side == "Left" else -left

    cam_z = floor_z + inches(CAMERA_HEIGHT)
    camera = face_centre + n * inches(DIST_IN_FRONT) \
        + lateral * inches(DIST_TO_SIDE)
    camera = P(camera.X, camera.Y, cam_z)
    target = P(face_centre.X, face_centre.Y, cam_z)   # level -> verticals stay vertical

    # Optional clean-up -----------------------------------------------------
    curtain = rs.GetObjects("Select the curtain to HIDE (Enter to skip)")
    if curtain:
        rs.HideObjects(curtain)

    wood = rs.GetObjects("Select the wood parts to make FLAT GREEN "
                         "(box, doors, flaps; Enter to skip)")
    flat_material(wood, GREEN, "VShelf flat green")

    fabric = rs.GetObjects("Select the fabric triangle to make FLAT OLIVE "
                           "(Enter to skip)")
    flat_material(fabric, OLIVE, "VShelf flat olive")

    # Camera --------------------------------------------------------------
    # Uses only long-stable rhinoscriptsyntax calls. The display mode is left
    # as you set it (Rendered or Raytraced with your sun), so shadows survive.
    name = view.ActiveViewport.Name
    try:
        rs.ViewProjection(name, 2)                  # 2 = perspective
        rs.ViewCameraLens(name, LENS_MM)
        rs.ViewCameraTarget(name, camera, target)
        rs.ViewCameraUp(name, [0, 0, 1])
    except Exception as err:
        print("Could not set the camera: {0}".format(err))
        print("Set it by hand: camera {0}, target {1}, lens {2} mm.".format(
            camera, target, LENS_MM))
        return
    view.Redraw()
    print("Camera set in '{0}': {1:.0f}\" in front, {2:.0f}\" to the {3}, "
          "{4:.0f}\" high.".format(name, DIST_IN_FRONT, DIST_TO_SIDE,
                                   side.lower(), CAMERA_HEIGHT))

    # Capture -------------------------------------------------------------
    path = rs.SaveFileName("Save the 4:5 capture", "PNG (*.png)|*.png||",
                           None, "vshelf_hero_base.png")
    if not path:
        print("Camera set. No file saved.")
        return

    bitmap = None
    try:
        capture = Rhino.Display.ViewCapture()
        capture.Width = WIDTH
        capture.Height = HEIGHT
        capture.ScaleScreenItems = False
        capture.DrawAxes = False
        capture.DrawGrid = False
        capture.DrawGridAxes = False
        capture.TransparentBackground = False
        bitmap = capture.CaptureToBitmap(view)
    except Exception as err:
        print("Capture error: {0}".format(err))
    if bitmap is None:
        print("Capture failed. Camera is set: run ViewCaptureToFile manually "
              "at {0} x {1}.".format(WIDTH, HEIGHT))
        return
    bitmap.Save(path, sdi.ImageFormat.Png)
    print("Saved {0} ({1} x {2}). Camera {3:.0f}\" in front, {4:.0f}\" to the "
          "{5}, {6:.0f}\" high, {7:.0f} mm.".format(
              path, WIDTH, HEIGHT, DIST_IN_FRONT, DIST_TO_SIDE, side.lower(),
              CAMERA_HEIGHT, LENS_MM))


main()
