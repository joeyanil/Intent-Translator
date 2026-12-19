# 3D and Rendering Vocabulary and Judgment

For lighting, materials, cameras and "make it look realistic". The key distinction: **real-time** (games, interactive web, runs every frame, many shortcuts) versus **offline** (film, product renders, minutes per frame, physically accurate). Many requests are impossible or very costly in one mode and trivial in the other, so settle this first.

## Contents
- Decoding the complaint
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the complaint

| They say | Often means | Term and plain explanation |
|---|---|---|
| "looks flat / fake / plastic" | Weak lighting or materials | **Lighting setup**, **physically based rendering (PBR)** materials, **ambient occlusion** |
| "lighting should look natural / realistic" | Light bouncing and soft shadows | **Global illumination (GI)**: light bouncing between surfaces; plus **soft shadows**, **correct light falloff**, **exposure/tone mapping** |
| "too dark / blown out" | Exposure | **Exposure**, **tone mapping**, **dynamic range** |
| "shadows are jagged / harsh / missing" | Shadow settings | **Shadow resolution**, **soft shadows (penumbra)**, **shadow distance** |
| "metal / glass / skin looks wrong" | Material properties | **Roughness, metalness, transparency, subsurface scattering** |
| "the camera feels wrong" | Lens and framing | **Field of view**, **focal length**, **depth of field**, camera motion |
| "it's slow / my computer struggles" | Rendering cost | **Polygon count**, **draw calls**, **texture size**, **level of detail (LOD)**, **baked lighting** |
| "looks like a cartoon / I want a stylized look" | Non-realistic rendering | **Toon / cel shading**, **outlines**, flat lighting |
| "reflections look fake" | Reflection method | **Screen-space reflections**, **reflection probes**, **ray tracing** |

## Concept cards

### Global illumination
Phrases:     "realistic lighting", "light should bounce", "looks flat even with lights"
What:        simulating how light bounces between surfaces so scenes get soft, colored, indirect light
Use when:    realism matters and the budget allows (offline renders; high-end or baked real-time)
Avoid when:  stylized flat looks, low-end devices, tight frame budgets (use baked or fake ambient light instead)
Needs:       a real-time method (baked lightmaps, probes, or hardware ray tracing) or an offline renderer
Cost:        high in real time; bake times for lightmaps; memory
Verify:      compare with and without: shadows should have soft colored fill, not pure black
Related:     ambient occlusion, baked lighting, exposure

### Baked vs. real-time lighting
Phrases:     "static scene", "needs to run on phones", "lights move"
What:        precompute lighting into textures (baked) versus calculating it every frame (real-time)
Use when:    baked for static scenes and weak devices; real-time when lights or objects move
Avoid when:  baking scenes with many moving elements
Needs:       clean UV layouts for lightmaps; a plan for dynamic objects
Cost:        bake time and storage vs per-frame cost
Verify:      move a dynamic object through the scene; it should still look lit consistently
Related:     global illumination, performance

### Physically based materials (PBR)
Phrases:     "looks like plastic", "real metal", "materials"
What:        describe surfaces by base color, roughness, metalness (and normal detail) so they look right under any light
Use when:    realistic looks
Avoid when:  deliberately stylized art direction
Needs:       consistent texture sets; sensible lighting and an environment to reflect
Cost:        texture memory
Verify:      view the object under different lights; it should stay believable
Related:     lighting setup, reflections

### Three-point lighting (and its relatives)
Phrases:     "product shot", "make the character pop", "looks dull"
What:        a key light, a softer fill, and a rim/back light to shape a subject
Use when:    objects and characters you want to read clearly
Avoid when:  moody, naturalistic or heavily stylized scenes calling for fewer lights
Needs:       light direction, color temperature and intensity ratios decided together
Cost:        iteration time
Verify:      the silhouette separates from the background; shadows model the form
Related:     exposure, color temperature

### Level of detail (LOD) and culling
Phrases:     "lags with many objects", "big scene"
What:        use simpler versions of distant objects and skip what isn't visible
Use when:    large or dense real-time scenes
Avoid when:  small scenes where it adds complexity for nothing
Needs:       simplified meshes or automatic LOD; occlusion or frustum culling
Cost:        asset preparation; possible visible "popping"
Verify:      frame rate with a large scene; no visible pop at normal camera distance
Related:     performance, draw calls

## Questions a professional asks

- Real-time or offline? Where will it run (browser, phone, console, film)?
- Realistic or stylized? Can you show a reference image of the look?
- What is the subject, and what must the viewer notice first?
- What frame rate or render time is acceptable?
- Static or moving camera, lights and objects?
- What assets exist already (models, textures), and what are their formats?

## Common misdiagnoses

- **"Add more lights"** when the real issue is missing bounce light, exposure or materials.
- **Chasing realism in a stylized scene**, or the reverse.
- **Blaming polygon count** when textures or draw calls are the cost (`performance.md`).
- **Raw intensity changes** where color temperature and contrast were the problem.
- **Expecting film-quality GI at 60 fps on a phone.**

## How to verify

Mechanical: frame time and memory measured on the **target** device; with/without comparison renders; exposure histogram not clipped. Human: look at it on the real display in the real setting; realism and mood are judgment calls, so provide a before/after and a reference.
