// V-Shelf hero: crop 4:5, resize 1080 x 1350, film grain, export.
// Run in Photoshop: File > Scripts > Browse... with the finished hero PSD active.
// Works on a duplicate; your PSD is left untouched.

#target photoshop

(function () {
    if (!app.documents.length) {
        alert("Open the finished hero PSD first.");
        return;
    }
    var prevUnits = app.preferences.rulerUnits;
    app.preferences.rulerUnits = Units.PIXELS;

    var src = app.activeDocument;
    var outFolder;
    try {
        outFolder = src.path;            // folder of the saved PSD
    } catch (e) {
        outFolder = Folder.desktop;      // unsaved document
    }

    var doc = src.duplicate("VShelf_hero_IG", false);
    var W = doc.width.as("px");
    var H = doc.height.as("px");

    // 4:5 crop at full height. Left edge scaled from x = 300 on the 1322 px original,
    // which puts the cabinet on the left third and keeps the edge of the chair.
    var cropW = Math.round(H * 4 / 5);
    var left = Math.round(W * 300 / 1322);
    if (left + cropW > W) { left = W - cropW; }
    if (left < 0) { left = 0; }
    doc.crop([UnitValue(left, "px"), UnitValue(0, "px"),
              UnitValue(left + cropW, "px"), UnitValue(H, "px")]);

    doc.resizeImage(UnitValue(1080, "px"), UnitValue(1350, "px"),
                    doc.resolution, ResampleMethod.PRESERVEDETAILS);

    // Film grain: 50% grey layer, Overlay, monochrome Gaussian noise.
    var grain = doc.artLayers.add();
    grain.name = "Film grain";
    var grey = new SolidColor();
    grey.rgb.red = 128; grey.rgb.green = 128; grey.rgb.blue = 128;
    doc.selection.selectAll();
    doc.selection.fill(grey, ColorBlendMode.NORMAL, 100, false);
    doc.selection.deselect();
    grain.blendMode = BlendMode.OVERLAY;
    grain.applyAddNoise(3, NoiseDistribution.GAUSSIAN, true);
    grain.opacity = 60;

    // Save PSD of the duplicate.
    doc.saveAs(new File(outFolder + "/VShelf_hero_IG.psd"),
               new PhotoshopSaveOptions(), false, Extension.LOWERCASE);

    // sRGB JPEG copy for Instagram.
    try {
        doc.convertProfile("sRGB IEC61966-2.1", Intent.RELATIVECOLORIMETRIC, true, false);
    } catch (e) { /* already sRGB or profile unavailable */ }
    var jpg = new JPEGSaveOptions();
    jpg.quality = 11;
    jpg.embedColorProfile = true;
    doc.saveAs(new File(outFolder + "/VShelf_hero_1080x1350.jpg"), jpg, true, Extension.LOWERCASE);

    app.preferences.rulerUnits = prevUnits;
    alert("Saved VShelf_hero_IG.psd and VShelf_hero_1080x1350.jpg to:\n" + outFolder.fsName +
          "\n\nCheck the crop: cabinet on the left third, nothing of the cabinet or plates cut off.");
})();
