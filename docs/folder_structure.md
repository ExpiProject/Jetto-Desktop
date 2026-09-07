# Folder Structure
```
<Project_Root>/
│
├── 00_pipeline/
│   ├── config/                        # Config, OCIO, environment settings
│   ├── plugins/                       # DCC integrations (Blender, Maya, Houdini, Nuke)
│   └── scripts/                       # Automation, hooks, submission tools
│
├── 01_management/
│   ├── scripts_and_briefs/            # Screenplays, treatments
│   ├── tracking/                      # Shot lists, schedules, budgets
│   └── audio/                         # Voice tracks, scratch dialogue, score
│
├── 02_production/
│   ├── editorial/
│   │   ├── conforms/                  # EDL, XML, AAF files
│   │   ├── projects/                  # NLE projects (Premiere, DaVinci)
│   │   └── offline_cuts/              # Storyboard animatics, rough/fine cuts
│   │
│   ├── assets/<Category>/<Asset_Name>/
│   │   ├── concept/     [ scenes | publish | review | tmp ]
│   │   ├── modeling/    [ scenes | publish | review | tmp ]
│   │   ├── texturing/   [ scenes | publish | review | tmp ]
│   │   └── rigging/     [ scenes | publish | review | tmp ]
│   │
│   └── shots/<Ep>/<Seq>/<Shot>/       # <Ep> omitted for single films/shorts
│       ├── storyboard/  [ scenes | publish | review | tmp ]
│       ├── layout/      [ scenes | publish | review | tmp ]
│       ├── animation/   [ scenes | publish | review | tmp ]
│       ├── fx/          [ scenes | publish | review | tmp ]
│       ├── lighting/    [ scenes | publish | review | tmp ]
│       └── compositing/ [ scenes | publish | review | tmp ]
│
├── 03_resources/
│   ├── hdri/                          # 32-bit environment maps (.exr, .hdr)
│   ├── luts/                          # Color look-up tables (.cube)
│   ├── textures_library/              # Common tileable surface maps
│   └── stock_footage/                 # Dust, lens elements, atmosphere plates 
│
└── 04_delivery/
    ├── master/                        # High-res master outputs (ProRes 4444, DPX)
    ├── review/                        # Client-facing cuts (.mp4)
    └── trailer/                       # Marketing cuts, stills
```
## 1. Top-Level Hierarchy
```markdown
| Directory      | Purpose                                                              |      Access Rule      |
|:---------------|:---------------------------------------------------------------------|:---------------------:|
| 00_pipeline/   | Pipeline configurations, DCC tools, plugins, and automation scripts. |  Pipeline / IT only   |
| 01_management/ | Production tracking, scripts, client briefs, and audio recordings.   |  Production / Leads   |
| 02_production/ | Working artist environment (Editorial, Assets, and Shots).           |      All Artists      |
| 03_resources/  | Shared global libraries (HDRIs, LUTs, common surface maps).          | Read-only to artists  |
| 04_delivery/   | Master editorial outputs and approved client reviews.                |  Production / Leads   |
```
## 2. Universal 4-State Contract
#### Every creative department inside assets/ and shots/ strictly contains the same four subdirectories:
* `scenes/ $\to$ Editable working files (.blend, .hip, .ma, .nk, .spp, .psd).`
* ``publish/ $\to$ Locked, approved handoffs for downstream departments (.usd, .abc, .exr, .png).``
* `review/ $\to$ Lightweight daily previews with frame burn-ins (.mp4, .mov, .jpg).`
* `tmp/ $\to$ Disposable scratch files, raw simulation dumps, and local test renders.`
## 3. Pipeline Standards
### Path Resolution Formula
```markdown
Root / 02_production / <entity_type> / <entity_ID> / <department> / <state>
```
* `<Entity_Type>: assets or shots`
* `<Entity_ID>: <Category>/<Asset_Name> or [Ep/]<Seq>/<Shot>`
* `<Department>: e.g., modeling, animation, lighting, compositing`
* `<State>: strictly scenes, publish, review, or tmp`
### File Naming Formula
```markdown
<entity_ID>_<department>_<description>_v<version>.<ext>
```
* `Scene: sq010_sh0010_animation_blocking_v001.blend`
* `Publish: sq010_sh0010_animation_cache_v001.abc`
* `Review: sq010_sh0010_animation_v001.mp4`
### Formatting & Cleanup Rules
* `Always use lowercase snake_case (sq010_sh0010); avoid spaces or capital letters.`
* `Pad numbers to 3 or 4 digits (v001, sh0010, ep001).`
* `All files in tmp/ are treated as non-essential and may be purged via automated scripts when disk limits are reached.`