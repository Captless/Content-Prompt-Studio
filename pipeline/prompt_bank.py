"""
Prompt bank for Alina Sky photo generation.
v5 — handheld keeps phone OUT of frame ("no phone visible", working-example style),
concise dim/moody lighting + iPhone amateur quality, no quality-per-lighting pools.
"""

import random
import hashlib
import json
import os
import time

# ---------------------------------------------------------------------------
# SCENES
# ---------------------------------------------------------------------------

INDOOR_SCENES = [
    "in a dim bedroom near an open closet",
    "in a dim bathroom, background slightly cluttered",
    "in a dim living room, relaxed posture",
    "near a closet in a dim bedroom",
    "near a wardrobe in a dim bedroom, clothes visible behind",
    "in a cluttered bathroom, products on the counter, towel on the floor",
    "in a lived-in living room, throw blankets and coffee cups on the table, cozy chaos",
    "near a doorway, shoes and coats visible, everyday real-life clutter",
    "on the bedroom floor, laundry pile nearby, posters on the wall",
    "on a kitchen counter, appliances and fridge magnets behind, everyday morning mess",
]

MIRROR_SCENES = [
    "standing at a bathroom mirror, tiled wall behind, phone covering part of the face",
    "standing in front of a full-length mirror in a dim bedroom",
    "standing near a wardrobe mirror, room dim behind",
    "standing at a bathroom mirror, sink cluttered, phone held up covering the face",
]

OUTDOOR_SCENES = [
    "standing in a dim alley with brick walls behind",
    "standing on a quiet city street under a streetlamp",
    "standing near a graffiti wall in a dim city corner",
    "standing on a rooftop with city lights blurred behind",
    "standing by a parked car on a dim street",
    "standing on a sidewalk with trash bins and parked bikes, dusk",
    "standing near a convenience store entrance, neon sign glow, evening",
    "standing at a bus stop with posters and litter, night street lamps",
    "standing on apartment stairs, graffiti and cigarette butts, dim",
    "standing near a chain-link fence, overgrown weeds, golden hour",
]

# ---------------------------------------------------------------------------
# FRAMING
# ---------------------------------------------------------------------------

FRAMING = [
    "mid shot level",
]

# ---------------------------------------------------------------------------
# HAIR
# ---------------------------------------------------------------------------

HAIR = [
    "messy damp hair loosely tied, loose strands sticking to face and neck",
    "wet slicked-back hair, dripping strands sticking to temples and cheeks",
    "natural slightly messy air-dried hair, soft frizz and uneven strands framing the face",
    "damp loose braid with strands falling out around the face, slightly messy texture",
    "wet loose hair hanging straight, heavy strands clinging to face and collarbone",
    "damp half-up hairstyle with loose strands sticking flat to temples and neck",
    "wet side-parted hair clinging to one side of face and neck",
    "damp loose hair with strands falling across cheeks",
    "wet tousled hair sticking unevenly to neck and shoulders",
    "damp low bun with loose strands around face",
    "natural messy hair",
    "messy bedhead hair, strands sticking up randomly, flattened on one side from sleep",
    "loose low ponytail with face-framing pieces escaped, slightly greasy roots",
    "air-dried natural waves, frizzy ends, slightly uneven middle part, no product",
    "messy bun falling apart, loose strands around face and neck, just rolled out of bed",
]

# ---------------------------------------------------------------------------
# OUTFIT TOPS — category -> detailed alt/goth designs
# ---------------------------------------------------------------------------

OUTFIT_TOPS_POOLS = {
    "tank": [
        "black fitted micro tank ultra-thin distressed straps, faded inverted cross sigil screen-print center chest, soft matte cotton, raw hem unfinished",
        "black ribbed tank thin straps, subtle bat-wing embroidery at sternum, sheer mesh side panels with burnt-edge detail, raw collar edges",
        "charcoal fitted tank deep scoop neck, thin straps, occult alchemical text running vertical spine in metallic silver thread, distressed banding",
        "black soft cotton tank dropped armholes, thin straps, large faded baphomet silhouette back print, loose threads at hem and armholes",
        "dark grey fitted tank high neck racerback, subtle metallic sigil woven through rib knit, banded edges with micro-fray",
        "black micro tank ultra-cropped, spaghetti straps, distressed edges throughout, faded occult band logo front and back, raw hem",
        "off-white fitted tank sheer black mesh yoke overlay, thin straps, black occult embroidery at neckline and strap anchors, raw edges",
        "black fitted tank wide rib knit, thin straps, subtle inverted pentagram embroidery at chest, raw hem unfinished with pulled threads",
        "charcoal tank thin straps, raw cut armholes, large faded baphomet silhouette center chest, soft worn cotton with mineral wash",
        "black fitted tank deep scoop back, thin straps criss-cross at spine, inverted cross charm at nape on delicate chain, matte finish",
    ],
    "tube": [
        "black fitted tube top ribbed knit, banded top edge with hidden O-ring at center front, slight stretch, clean silhouette",
        "white seamless tube top soft cotton modal, elasticized inner grip, minimal seams, subtle moon-phase embroidery at hem",
        "charcoal ribbed tube top wide band, subtle cable knit detail, fitted through torso, raw cut bottom edge",
        "black tube top smocked back panel, front smooth matte finish, elastic grip lining, single silver grommet at side",
        "dark green fitted tube top fine rib, elastic hem, single seam side, occult sigil burn-print at hip",
        "black tube top ruching center front, banded edges, stretch cotton blend, delicate chain strap anchors at shoulders",
        "cream fitted tube top subtle lace trim top edge with metallic thread, silicone grip, seamless body, raw hem",
        "black fitted tube top strategic cut-out side details, mesh insert panels, ribbed knit, O-ring hardware at cutouts",
        "black tube top wide rib, elasticized inner band, subtle bat charm at center front on jump ring, raw edges",
        "charcoal tube top fitted, raw hem bottom, single seam, minimalist goth with distressed neckline",
    ],
    "oversize_tee": [
        "oversized black graphic tee faded vintage occult band print, worn collar, boxy relaxed fit hanging off one shoulder, mineral wash",
        "loose charcoal crewneck sweatshirt wide ribbed neck, relaxed streetwear fit over longline camisole tank, distressed cuffs",
        "grey washed vintage concert tee layered under slouchy charcoal knit cardigan, oversized sleeves bunched at wrists, raw hems",
        "black oversized band tee distressed neck, mineral wash, boxy fit, single chest pocket with raw edge, occult back print",
        "dark grey oversized tee faded alchemical symbol print, raw collar, dropped shoulder, uneven hem with loose threads",
        "black oversized long-sleeve tee wide sleeves, boxy fit, slightly cropped, distressed cuffs, inverted cross at nape",
        "charcoal oversized sweatshirt raw neck, dropped shoulder, kangaroo pocket, mineral wash, subtle sigil embroidery pocket",
        "dark green oversized tee faded band logo, worn fabric, relaxed fit, raw hem, mesh panel insert at side seam",
        "black oversized tee strategic cut-out shoulder details, black mesh inserts, boxy silhouette, raw edges throughout",
        "grey vintage wash tee layered over black fitted tank, uneven hem, relaxed, occult text peeking at collar",
    ],
    "bralette": [
        "black lace harness bralette scalloped hem, multiple thin adjustable straps crossing chest with silver O-rings, sheer unlined cups, underband logo burn-print",
        "charcoal ribbed knit bralette square neck, wide straps with metal slider hardware, cropped, soft compressive fit, inverted cross embroidery at center",
        "black satin bralette thin straps, smooth drape, lace trim along neckline with metallic thread sigils, adjustable back with hook-and-eye",
        "cream mesh bralette flocked velvet inverted crosses, thin straps with delicate chain detail, elastic underband with silver grommets",
        "black micro triangle bralette minimal coverage, thin criss-cross back straps terminating in O-rings, adjustable, raw edges",
        "dark wine lace bralette high neck halter, keyhole back with strappy lace-up detail, scalloped edges, velvet burnout moon phases",
        "black cotton bralette wide elastic band with occult text, racerback with strappy cage detail, ribbed texture, metal hardware",
        "black cage-style bralette multiple thin straps crossing chest and torso in geometric pattern, adjustable at all points, hardware rings throughout",
        "charcoal lace bralette longline band, sheer cups with strategic opaque panels, strappy back with criss-cross chains, scalloped hem",
        "black crushed velvet bralette square neck, wide straps with burnished metal slides, hook back, subtle occult shine pattern",
    ],
    "bodysuit": [
        "black lace long-sleeve bodysuit strategic opaque panels with sigil embroidery, high neck with O-ring detail, snap closure",
        "black cut-out bodysuit geometric waist cutouts bound with black bias tape, high neck, snap crotch, matte stretch, metal grommets at cutouts",
        "charcoal ribbed knit bodysuit square neck, long sleeves, thong back, fitted silhouette, inverted cross burn-print at chest",
        "black velvet bodysuit long sleeves, deep v-neck with lace-up detail, snap closure, plush texture with crushed finish",
        "black mesh bodysuit lined bust with occult embroidery, sheer sleeves, high neck, snap crotch, strategic opaque panels",
        "dark green fitted bodysuit mock neck, long sleeves, subtle alchemical seam shaping, thong back, raw edges",
        "black leather-look bodysuit zip front with oversized pull, stand collar, long sleeves, snap closure, boned structure",
        "black sheer bodysuit flocked velvet bat-wing pattern, lined bust, long sleeves, high neck, raw hem",
        "black bodysuit cut-out sides with strappy lace-up detail, mesh panels, high neck, snap crotch, strappy harness back",
        "charcoal bodysuit mock neck, long sleeves, subtle occult embroidery across chest and sleeves, thong back, raw edges",
    ],
    "cardigan": [
        "cream knit crop cardigan worn open over black fitted cami tank, under-top neckline visible, open front with visible midriff separation between two distinct garments, loose fit, wide ribbed cuffs, dropped shoulders, raw hem with pulled threads",
        "black oversized cardigan chunky cable knit with occult motif cables, worn open over black fitted tank, under-top neckline visible, open front with visible separation between two distinct garments, patch pockets with raw edges, mid-thigh length",
        "charcoal fine merino cardigan deep v-neck worn open over black fitted cami, under-top neckline visible, single horn button undone, open layering with visible separation between two distinct garments, fitted sleeves, cropped hem, subtle sigil embroidery at hem",
        "black sheer cardigan floral burnout velvet pattern with moon phases, worn open over black fitted bralette cami, under-top visible beneath sheer layer, open front with visible separation between two distinct garments, raw edges throughout, draped silhouette",
        "dark grey cardigan oversized worn open over black fitted tank, under-top neckline visible, open front with visible separation between two distinct garments, raw hem, wide sleeves, dropped shoulder, distressed throughout, mineral wash",
        "black cardigan deconstructed worn open over black fitted cami, under-top neckline visible, open draped front panels uneven length with visible separation between two distinct garments, single horn button undone, raw edges, distressed collar",
        "charcoal cardigan chunky knit worn open over black fitted tank, under-top neckline visible, open front with visible separation between two distinct garments, single patch pocket with raw edge, mineral wash, relaxed, loose threads",
        "black cardigan with mesh panel sides and burnt edges, worn open over black fitted cami, under-top neckline visible, open front with visible separation between two distinct garments, wide sleeves, raw hem, oversized, distressed cuffs",
        "dark green cardigan fine knit deep v-neck worn open over black fitted cami, under-top neckline visible, single button undone, open layering with visible separation between two distinct garments, cropped, subtle texture with occult thread catch",
        "black cardigan burnout velvet pattern with sigils, worn open over black fitted tank, under-top neckline visible, open front with visible separation between two distinct garments, raw edges throughout, mid-thigh length, draped",
    ],
    "hoodie": [
        "black tech windbreaker vest over fitted torso top, visible crossbody bag strap, urban practical layering, raw edges",
        "black oversized hoodie dropped shoulders, raw hem, kangaroo pocket, mineral wash, inverted cross embroidery at pocket",
        "black cropped hoodie raw hem, wide drawstrings with metal tips, dropped shoulder, fleece back, faded occult print",
        "charcoal oversized hoodie distressed occult graphic print, worn fabric, kangaroo pocket, raw cuffs and hem",
        "black hoodie thumbhole cuffs, oversized, single front pocket, mineral wash, subtle sigil embroidery at sleeve",
        "dark green hoodie oversized, embroidered chest logo with alchemical symbols, raw hem, dropped shoulder",
        "black hoodie strategic cut-out shoulder details, black mesh inserts, oversized, raw hem, raw edges at cutouts",
        "charcoal oversized hoodie wide drawstrings, distressed cuffs and hem, kangaroo pocket, mineral wash, raw neckline",
        "black hoodie deconstructed zip, dropped shoulder, raw hem, oversized fit, raw edges",
        "dark grey hoodie oversized, burnout velvet pattern sleeves with occult motifs, kangaroo pocket, raw edges throughout",
    ],
    "blazer": [
        "off-white relaxed fit soft blazer layered over black camisole, visible silk texture at neckline, raw edges",
        "black structured blazer oversized, peak lapels, single horn button, padded shoulders, subtle sigil embroidery lapel",
        "charcoal tweed blazer relaxed fit, notch lapels, patch pockets with raw edges, subtle texture with metallic thread",
        "black velvet blazer cropped, shawl lapel, single button, smooth drape with crushed finish, raw hem",
        "dark grey unstructured blazer linen blend, relaxed, patch pockets, rolled sleeves, raw edges, distressed collar",
        "black blazer deconstructed, raw edges throughout, single horn button, oversized fit, draping front panels",
        "cream lightweight blazer open front, no lapels, long sleeves, fluid drape, raw hem and cuffs",
        "black blazer mesh inset panels at sides with burnt edges, oversized, notch lapels, single button, raw edges",
        "charcoal blazer oversized, raw edges, single button, dropped shoulder, deconstructed collar, loose threads",
        "black crushed velvet blazer cropped, shawl lapel, single button, subtle occult texture, raw hem and cuffs",
    ],
}

# ---------------------------------------------------------------------------
# OUTFIT BOTTOMS — category -> detailed designs
# ---------------------------------------------------------------------------

OUTFIT_BOTTOMS_POOLS = {
    "miniskirt": [
        "black leather mini skirt zipped hem bound in black bias tape, low-rise fit, structured waistband with D-ring belt loops",
        "black high-waisted vinyl shorts side zip with oversized pull, structured waistband, subtle sheen, raw cut hem",
        "black mini skirt patent leather straight silhouette, high waist, hidden back zip, inverted cross burn-print at hem",
        "black pleated mini skirt tennis-inspired, hidden shorts liner, contrast piping with occult sigil embroidery",
        "dark charcoal mini skirt faux leather, exposed zip front with metal grommets, high waist, slight flare",
        "black sequin mini skirt high waist, short length, lined, subtle inverted pentagram shimmer pattern",
        "black mini skirt structured wool blend, box pleats with raw edges, high waist, clean lines, distressed hem",
        "black cut-out mini skirt side zip with strappy lace-up detail, high-waisted, structured fit, O-ring hardware",
        "black leather mini skirt raw hem distressed, low-rise, D-ring belt loops, occult embroidery at waistband",
        "charcoal mini skirt vinyl, high waist, side zip, subtle flare, structured, moon-phase burn-print at hip",
    ],
    "cargo_pants": [
        "black wide-leg cargo pants oversized flap pockets with metal snap closures, stacked and pooling over shoes, occult embroidery at pocket flaps",
        "black cargo pants slim tapered, multiple flap pockets with D-ring utility loops, adjustable ankle straps with buckles, matte finish",
        "charcoal cargo pants relaxed fit, oversized side pockets button flaps with silver hardware, stacked hem raw edges",
        "black cargo pants high waist, D-ring details at hips, utility loops with chain accents, straight leg, raw hem distressed",
        "dark green cargo pants wide leg, oversized pockets with magnetic snaps, drawstring waist metal tips, gathered ankles",
        "black tech cargo pants water-repellent nylon, zip pockets with leather pulls, tapered leg, inverted cross reflective piping",
        "charcoal cargo pants slim, magnetic snap flaps with occult sigil deboss, clean lines, cropped ankle raw hem",
        "black cargo pants distressed knee panels with mesh backing, flap pockets, relaxed fit, stacked hem loose threads",
        "dark grey cargo pants oversized, multiple zip pockets with oversized pulls, elastic waist, tapered, raw edges",
        "black cargo pants utility straps crossing thighs with O-rings, oversized pockets, gathered ankles, matte cotton",
    ],
    "sweatpants": [
        "black oversized joggers elastic waist with internal drawstring metal tips, dropped crotch, cuffed ankles, brushed fleece, occult embroidery at hip",
        "grey sweatpants ribbed ankle cuffs, relaxed fit, side pockets with hidden zips, faded mineral wash, subtle sigil print at calf",
        "black baggy basketball shorts double-layered over sheer compression tights with occult mesh pattern, hitting mid inner knee, raw hem",
        "black cargo joggers oversized pockets with flap snaps, drawstring waist, baggy leg, raw hem, inverted cross burn-print",
        "charcoal sweatpants high waist, wide elastic band with metal grommets, straight leg, subtle alchemical embroidery at pocket",
        "black tech windbreaker pants over fitted leggings, visible crossbody bag strap, urban layering, raw hem, reflective occult piping",
        "dark grey joggers tapered leg, zip ankles with leather pulls, elastic waist, minimal seams, moon-phase print at thigh",
        "black sweatpants distressed knee details with mesh inserts, relaxed fit, raw hem, mineral wash, loose threads throughout",
        "charcoal joggers oversized, raw hem, wide cuffs with snap buttons, dropped crotch, fleece back, distressed neckline",
        "black sweatpants cut-out knee mesh panels with harness strapping, elastic waist, tapered leg, raw hem, metal rings",
    ],
    "pajama_shorts": [
        "pale pink silk pajama shorts hello kitty embroidery with inverted cross detail, contrast white piping, elastic waist, mid-thigh",
        "baby blue satin shorts sanrio characters print with subtle bat wings, lace trim hem, drawstring waist with metal tips",
        "lavender cotton shorts cute ghost/bats print with occult symbols, ruffled hem, relaxed fit, raw edges",
        "cream silk shorts lace trim with metallic thread sigils, small bow detail front, elastic waist, smooth drape",
        "soft pink modal shorts heart lace trim with inverted cross cutouts, scalloped hem, high waist, ultra-soft",
        "mint green satin shorts cherry embroidery with skull detail, contrast piping, relaxed fit, raw hem",
        "white cotton shorts pastel rainbow stitching with sigil accents, ruffled edges, elastic waist, distressed hem",
        "pale yellow silk shorts tiny strawberry print with bat motifs, lace hem, drawstring, mid-thigh, raw edges",
        "baby pink satin shorts bunny embroidery with moon phases, lace trim, elastic waist, mid-thigh, subtle sheen",
        "lavender modal shorts moon/stars print with alchemical symbols, scalloped hem, drawstring, relaxed, raw edges",
    ],
    "leggings": [
        "black high-waisted biker shorts ruched side seams with metal grommets, tight fit, compressive, mid-thigh, occult embroidery at hem",
        "black fitted leggings high waist, seamless construction, matte finish, ankle length, subtle inverted cross texture at calf",
        "charcoal ribbed leggings high waist, 7/8 length, compressive, subtle texture with sigil burn-print at hip",
        "black leather-look leggings high waist, four-way stretch, ankle length, subtle sheen, boned side seams",
        "dark green compressive leggings high waist, mesh side panels with flocked velvet bats, 7/8 length, raw hem",
        "black leggings high waist, ruched back seam with chain detail, silicone grip hem, ankle length, O-ring at waist",
        "charcoal leggings high waist, wide waistband with metal hardware, subtle rib texture, compressive, raw hem",
        "black mesh-panel leggings high waist, sheer calf inserts with occult embroidery, compressive, ankle length",
        "black leggings high waist, cut-out knee details with strappy lace-up mesh backing, compressive, raw edges",
        "dark grey leggings high waist, subtle occult print side panel, compressive, 7/8 length, distressed hem",
    ],
    "denim_shorts": [
        "black high-waisted distressed denim shorts raw hem, classic five-pocket, slight whiskering, inverted cross embroidery at pocket",
        "dark wash denim shorts high waist, clean hem, slight distressing at pockets, occult sigil rivets at coin pocket",
        "black denim shorts panelled construction, raw hem with loose threads, high waist, hardware D-rings at hips",
        "light wash denim shorts oversized leg opening, slouchy fit, rolled hem, faded occult print at thigh",
        "black denim shorts zip front with oversized pull, high waist, structured, minimal distressing, moon-phase burn-print",
        "charcoal denim shorts raw hem, high waist, subtle whiskering, relaxed fit, inverted cross embroidery at hem",
        "black denim shorts distressed thigh with mesh backing, raw hem, high waist, five-pocket, loose threads",
        "dark blue denim shorts high waist, rolled hem, relaxed fit, subtle fading, alchemical symbol embroidery at pocket",
        "black denim shorts cut-out sides with strappy harness detail, raw hem, high waist, O-ring hardware at cutouts",
        "charcoal denim shorts panelled with raw edges, high waist, subtle distressing, occult thread catch at seams",
    ],
    "midi_skirt": [
        "black fitted midi skirt thigh-high slit with metal zipper guard, hidden side zip, structured waistband, raw hem",
        "black satin midi skirt smooth drape with crushed texture, elastic waist with metal grommets, high slit, bias cut",
        "black high-waisted pleated midi skirt structured wool blend, clean lines, side zip, occult embroidery at pleat edges",
        "black leather midi skirt raw hem with loose threads, high waist, concealed zip, structured, distressed throughout",
        "dark charcoal midi skirt knife pleats with raw edges, high waist, side zip, swing silhouette, sigil burn-print",
        "black velvet midi skirt high waist, subtle flare, hidden zip, plush texture crushed finish, occult shine pattern",
        "black midi skirt wrap-style with strappy tie waist, high slit, fluid drape, metal D-rings at wrap closure",
        "charcoal midi skirt paneled construction with exposed seams, high waist, side zip, architectural seams raw edges",
        "black midi skirt leather, high slit front with zipper guard, raw hem, structured waistband, distressed",
        "charcoal midi skirt pleated with raw edges, high waist, side zip, swing movement, moon-phase embroidery at hem",
    ],
    "biker_shorts": [
        "black high-waisted biker shorts ruched side seams with metal grommets, tight fit, compressive, mid-thigh, occult embroidery",
        "black biker shorts high waist, wide elastic band with D-ring hardware, silicone grip hem, 7-inch inseam, raw edges",
        "charcoal biker shorts high waist, contrast stitching with metallic thread, compressive, reflective inverted cross logo",
        "black leather-look biker shorts high waist, zip pockets with leather pulls, structured, mid-thigh, boned seams",
        "dark green biker shorts high waist, mesh side panels with flocked velvet bats, compressive, 8-inch inseam",
        "black biker shorts high waist, ruched back seam with chain detail, silicone grip, matte finish, O-ring at waist",
        "charcoal biker shorts high waist, wide waistband with metal grommets, subtle rib texture, compressive, raw hem",
        "black biker shorts high waist, cut-out side panels with strappy harness lace-up, mesh inserts, compressive",
        "black biker shorts high waist, reflective piping with occult sigils, silicone grip, 7-inch inseam, raw edges",
        "charcoal biker shorts high waist, ruched sides with grommets, wide band, compressive, matte, distressed hem",
    ],
}

# ---------------------------------------------------------------------------
# FANPLACE OUTFIT TOPS — non-nude sexy, color-expanded (fanplace only, never mixed with socials)
# ---------------------------------------------------------------------------

OUTFIT_TOPS_POOLS_FANPLACE = {
    "bikini_top": [
        "black triangle bikini top thin straps gold rings raw hem",
        "white triangle bikini top ruched front scalloped hem tie back",
        "red halter bikini top tie neck crochet raw edges metal hardware",
        "champagne bandeau bikini top seamless silicone grip banded",
        "hot pink string bikini top tie back metal sliders criss-cross",
        "pale pink halter bikini top bow center chest scalloped trim",
        "neon yellow triangle bikini top thin straps raw hem distressed",
        "burgundy bandeau bikini top smocked bust elastic grip banded",
        "baby blue triangle bikini top tie side gold hardware raw edges",
        "ivory halter bikini top crochet scalloped trim tie neck",
    ],
    "lingerie_bralette": [
        "black sheer lace bralette scalloped cups adjustable straps raw hem",
        "champagne satin bralette square neck hook-and-eye back wide band",
        "burgundy mesh bralette longline band silver grommets adjustable",
        "blush pink lace bralette bow front raw hem thin straps",
        "ivory satin bralette square neck wide straps metal sliders hook back",
        "white sheer mesh bralette longline underband lace trim scalloped",
        "hot pink lace bralette criss-cross back chains metal rings adjustable",
        "lavender mesh bralette flocked velvet bows elastic underband",
        "pale blue satin bralette hook-back adjustable straps square neck",
        "cream lace bralette scalloped hem metallic thread sigils sheer cups",
    ],
    "corset_top": [
        "black underbust corset steel boning lace-up back silver eyelets busk",
        "red satin corset top sweetheart neck satin trim structured waist",
        "black leather-look corset silver eyelets busk front boned structure",
        "ivory corset top bustier garter loops steel boning lace-up back",
        "burgundy underbust corset cotton coutil lace-up back silver eyelets",
        "champagne satin corset sweetheart neck metal clips satin trim",
        "white leather-look corset silver eyelets structured waist busk front",
        "hot pink corset top bustier lace-up back metal sliders structured",
        "lavender coutil corset steel boning garter tabs lace-up back",
        "cream satin corset sweetheart neck silver busk satin trim structured",
    ],
    "sheer_camisole": [
        "black sheer mesh camisole thin straps raw hem cropped adjustable",
        "white silk camisole lace trim neckline adjustable straps bias cut",
        "deep plum sheer camisole adjustable straps cropped raw edges sheer",
        "champagne mesh camisole cropped raw edges thin straps sheer overlay",
        "ivory sheer camisole lace trim neckline thin straps raw hem cropped",
        "baby blue sheer camisole adjustable straps raw hem bias cut sheer",
        "hot pink mesh camisole cropped lace trim adjustable straps raw edges",
        "lavender silk camisole lace trim scalloped hem adjustable straps bias",
        "pale pink sheer camisole thin straps raw edges cropped adjustable sheer",
        "cream mesh camisole cropped adjustable straps lace trim raw hem",
    ],
    "cutout_crop": [
        "black micro crop top side cut-outs O-ring hardware ribbed raw hem",
        "red ribbed crop top chest cut-out lace-up raw hem cropped tight",
        "black sheer crop top long sleeves thumbholes cut-out waist raw edges",
        "hot pink cut-out crop top halter neck side ties raw hem cropped",
        "white cut-out crop top chest lace-up metal rings raw hem tight",
        "champagne crop top side cut-outs O-ring hardware ribbed cropped",
        "burgundy ribbed crop top chest cut-out lace-up raw hem cropped tight",
        "pale pink cut-out crop top halter neck side ties raw hem cropped",
        "lavender sheer crop top long sleeves thumbholes cut-out waist raw edges",
        "cream micro crop top side cut-outs metal sliders ribbed raw hem",
    ],
    "bodysuit_sheer": [
        "black sheer bodysuit long sleeves high neck snap crotch lined bust",
        "red lace bodysuit thong back halter neck scalloped edges sheer cups",
        "black mesh bodysuit lined bust long sleeves high neck snap crotch",
        "burgundy sheer bodysuit cut-out waist snap closure sheer overlay",
        "white sheer bodysuit long sleeves high neck snap crotch lined bust",
        "champagne lace bodysuit thong back halter neck scalloped edges sheer",
        "ivory mesh bodysuit lined bust long sleeves high neck snap crotch",
        "hot pink sheer bodysuit cut-out waist metal clips sheer overlay cropped",
        "lavender lace bodysuit thong back halter neck scalloped edges sheer cups",
        "cream mesh bodysuit lined bust high neck snap crotch long sleeves",
    ],
    "bodysuit_cutout": [
        "black cut-out bodysuit waist strappy harness back mesh panels high neck",
        "red bodysuit side cut-outs mesh panels high neck snap crotch strappy",
        "black strappy bodysuit geometric chest harness high neck snap closure",
        "hot pink bodysuit neck cut-out lace-up raw edges cropped tight",
        "white cut-out bodysuit waist harness back metal rings mesh panels",
        "champagne strappy bodysuit geometric chest harness high neck raw edges",
        "burgundy cut-out bodysuit side mesh panels snap closure strappy back",
        "pale pink bodysuit neck cut-out lace-up adjustable straps raw hem cropped",
        "lavender strappy bodysuit chest harness high neck snap closure raw edges",
        "cream cut-out bodysuit waist harness back raw hem mesh panels high neck",
    ],
    "micro_crop": [
        "black micro crop top underbust length ribbed raw hem tight cropped",
        "red micro crop top long sleeves raw hem scoop neck tight fit",
        "black micro tank top spaghetti straps distressed cropped underbust",
        "neon green micro crop top scoop neck tight fit raw hem cropped",
        "white micro crop top underbust length ribbed raw edges tight cropped",
        "champagne micro crop top long sleeves scoop neck tight fit cropped",
        "burgundy micro tank top spaghetti straps distressed cropped underbust",
        "pale pink micro crop top scoop neck tight ribbed raw hem cropped",
        "lavender micro tank top spaghetti straps raw hem cropped underbust",
        "cream micro crop top long sleeves scoop neck tight fit raw hem cropped",
    ],
    "halter_top": [
        "black halter top tie neck cropped scalloped hem ribbed raw edges",
        "red halter top metal rings chest tie back raw hem cropped tight",
        "white halter top lace trim midriff tie neck cropped scalloped edges",
        "black mesh halter top backless tie side cut-outs raw edges sheer",
        "hot pink halter top tie neck cropped scalloped hem ribbed raw edges",
        "ivory halter top lace trim midriff metal rings tie back cropped",
        "champagne halter top backless tie side cut-outs mesh raw edges sheer",
        "burgundy halter top tie neck cropped raw edges ribbed tight",
        "pale pink halter top lace trim midriff tie back cropped scalloped edges",
        "lavender mesh halter top backless tie adjustable straps raw edges sheer",
    ],
    "tube_sexy": [
        "black tube top tight ribbed raw hem elastic grip silicone banded",
        "red tube top smocked bust elastic silicone grip raw hem tight",
        "white tube top seamless silicone grip raw hem cropped tight banded",
        "black tube top cut-out side mesh panels ribbed raw hem tight",
        "hot pink tube top tight ribbed raw hem elastic grip cropped",
        "champagne tube top smocked bust elastic grip raw hem tight banded",
        "burgundy tube top seamless silicone grip cropped tight raw edges",
        "pale pink tube top cut-out side mesh panels tight ribbed raw hem",
        "lavender tube top tight ribbed raw hem elastic grip cropped banded",
        "cream tube top smocked bust silicone grip raw edges tight cropped",
    ],
}

# ---------------------------------------------------------------------------
# FANPLACE OUTFIT BOTTOMS — non-nude sexy, color-expanded (fanplace only, never mixed with socials)
# ---------------------------------------------------------------------------

OUTFIT_BOTTOMS_POOLS_FANPLACE = {
    "bikini_bottom": [
        "black string bikini bottom ties sides gold hardware raw edges",
        "white cheeky bikini bottom low-rise scalloped hem lined",
        "red bikini bottom side ties raw edges lace trim cheeky cut",
        "champagne string bikini bottom ties metal sliders raw hem",
        "hot pink cheeky bikini bottom low-rise scalloped edges raw hem",
        "pale pink bikini bottom side ties raw hem lace trim cheeky",
        "neon yellow string bikini bottom ties gold hardware raw edges",
        "burgundy cheeky bikini bottom low-rise lace trim lined cheeky",
        "baby blue bikini bottom side ties raw edges cheeky cut",
        "ivory string bikini bottom ties metal hardware raw hem scalloped",
    ],
    "garter_thighhighs": [
        "black garter belt four straps thigh highs lace top metal clips adjustable",
        "red satin garter belt metal clips stockings bow front suspenders",
        "black mesh garter belt bow front suspenders adjustable straps lace",
        "burgundy garter belt suspenders lace top thigh highs metal clips",
        "champagne garter belt four straps thigh highs metal clips adjustable",
        "ivory satin garter belt bow front stockings metal clips suspenders",
        "white garter belt suspenders lace top adjustable straps metal clips",
        "hot pink garter belt four straps thigh highs lace band bow front",
        "lavender satin garter belt metal clips bow front stockings",
        "cream garter belt suspenders thigh highs lace top raw edges adjustable",
    ],
    "hot_pants": [
        "black leather hot shorts high waist raw hem D-rings metal structured",
        "red satin booty shorts side ties lace trim hem elastic waist",
        "black denim hot shorts distressed pockets D-rings metal high waist",
        "white hot shorts lace trim hem elastic waist raw edges",
        "champagne hot shorts high waist raw hem side ties structured",
        "burgundy booty shorts side ties scalloped hem elastic waist",
        "pale pink hot shorts lace trim hem high waist raw edges",
        "neon yellow denim hot shorts distressed pockets D-rings metal high waist",
        "lavender satin booty shorts side ties raw edges elastic waist",
        "cream hot shorts high waist lace trim hem raw edges elastic",
    ],
    "sheer_miniskirt": [
        "black sheer mesh mini skirt high waist slip short underneath raw hem",
        "red tulle mini skirt layered over black shorts high waist raw edges",
        "black fishnet mini skirt high waist raw hem slip short underneath",
        "white sheer mesh mini skirt high waist slip short raw edges layered",
        "champagne sheer mesh mini skirt slip short underneath high waist raw edges",
        "burgundy tulle mini skirt layered over shorts raw hem high waist",
        "pale pink fishnet mini skirt high waist slip short underneath raw edges",
        "neon green sheer mesh mini skirt high waist raw edges slip short",
        "lavender tulle mini skirt layered over black shorts raw edges high waist",
        "cream fishnet mini skirt high waist slip short raw hem underneath",
    ],
    "silk_short_short": [
        "pale pink silk short shorts bow front lace trim elastic waist mid-thigh",
        "cream satin short shorts elastic waist scalloped hem raw edges mid-thigh",
        "black silk short shorts contrast piping mid-thigh drawstring elastic waist",
        "champagne silk short shorts lace hem elastic waist raw edges mid-thigh",
        "burgundy satin short shorts bow front lace trim drawstring elastic waist",
        "white silk short shorts contrast piping mid-thigh elastic waist raw edges",
        "hot pink satin short shorts elastic waist scalloped hem mid-thigh raw edges",
        "lavender silk short shorts lace trim bow front drawstring elastic waist",
        "pale blue satin short shorts contrast piping raw edges mid-thigh elastic",
        "cream silk short shorts elastic waist lace hem mid-thigh raw edges",
    ],
    "legging_sheer": [
        "black sheer leggings high waist ankle length opaque waistband raw edges",
        "red mesh leggings high waist patterned sheer calf opaque band",
        "black fishnet leggings high waist seam back ankle length raw edges",
        "dark plum sheer leggings high waist lace waist raw hem ankle length",
        "white sheer leggings high waist ankle length lace trim opaque band",
        "champagne mesh leggings high waist patterned opaque band raw edges",
        "burgundy fishnet leggings high waist seam back raw edges ankle length",
        "pale pink sheer leggings high waist ankle length opaque waistband lace",
        "lavender mesh leggings high waist patterned lace trim raw edges",
        "cream fishnet leggings high waist seam back ankle length raw edges",
    ],
    "thighhigh_only": [
        "black lace top thigh highs alone garter clips seamless toe raw edges",
        "red satin thigh highs lace band back seam raw edges garter clips",
        "black fishnet thigh highs seam back garter clips seamless toe",
        "burgundy lace top thigh highs alone seamless toe adjustable straps",
        "champagne satin thigh highs lace band back seam garter clips raw edges",
        "ivory fishnet thigh highs seam back garter clips adjustable seamless",
        "white lace top thigh highs alone bow front raw hem garter clips",
        "hot pink satin thigh highs lace band back seam garter clips seamless",
        "lavender fishnet thigh highs seam back seamless toe garter clips raw edges",
        "cream lace top thigh highs alone garter clips adjustable raw edges",
    ],
    "miniskirt_sexy": [
        "black micro mini skirt high waist raw hem structured waistband side zip",
        "red pleated mini skirt short lined high waist side zip raw hem",
        "black vinyl mini skirt side zip high waist raw hem structured",
        "white denim mini skirt distressed high waist raw edges side zip",
        "champagne micro mini skirt high waist raw hem structured waistband side zip",
        "burgundy pleated mini skirt short lined side zip raw hem high waist",
        "pale pink vinyl mini skirt side zip high waist distressed raw hem",
        "neon green denim mini skirt distressed high waist raw hem side zip",
        "lavender micro mini skirt high waist raw edges side zip structured waistband",
        "cream pleated mini skirt short lined high waist raw hem side zip",
    ],
    "short_short_denim": [
        "black denim short shorts distressed raw hem D-rings metal side zip high waist",
        "light wash denim short shorts slouchy rolled hem relaxed fit raw edges",
        "black denim short shorts cut-out sides harness detail high waist D-rings",
        "dark wash denim short shorts high waist rolled hem distressed pockets",
        "black denim short shorts distressed raw hem D-rings side zip high waist",
        "light denim short shorts slouchy fit rolled hem raw edges relaxed",
        "black denim short shorts cut-out harness metal rings high waist distressed",
        "dark denim short shorts high waist distressed pockets rolled hem raw edges",
        "black denim short shorts raw hem D-rings side zip distressed high waist",
        "light wash denim short shorts slouchy rolled hem relaxed fit raw edges",
    ],
}


# ---------------------------------------------------------------------------
# POSES — subtle torso/weight only, phone stays out of frame, no arm-in-frame
# ---------------------------------------------------------------------------

POSES = [
    "subtle torso angle, candid and unposed",
    "relaxed posture, torso angled slightly away",
    "natural fit-check posture, slight hip shift, relaxed stance",
    "slight weight shift, comfortable relaxed posture",
    "subtle weight shift, confident relaxed stance",
    "slight body angle shift, natural hip position",
    "relaxed stance, weight shifted to one side",
    "subtle hip tilt, comfortable mid-frame posture",
    "soft angle turn of torso, shoulders naturally uneven, casual",
    "slight lean forward, weight on one foot, candid pause mid-movement",
    "one hand resting lightly on the hip, soft shoulder tilt, natural",
    "fingertips resting near collarbone, chin slightly lowered, quiet gaze",
    "hand grazing through hair at the temple, slight head tilt, relaxed",
    "natural body weight rest, shoulders tilted slightly off-center, comfortable pause",
    "slight shift in stance with one foot forward, relaxed fit position",
]

# ---------------------------------------------------------------------------
# HANDHELD_POSES — extended-arm selfie only: arm-length distance, lens eye
# contact, head-to-waist. No hip-level / third-person / device-in-hand cues.
# ---------------------------------------------------------------------------

HANDHELD_POSES = [
    "extended-arm selfie perspective at arm's length, direct eye contact with lens, chin tucked toward collarbone, head tilted 15 degrees right, shoulders relaxed and uneven from holding camera, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, camera held at sternum height tilted slightly up, direct eye contact with lens, weight shifted onto back leg with front knee softly bent, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, close framing cutting top of forehead, head canted right exposing neck line, direct eye contact with lens, free hand hovering near collarbone, shoulders uneven from holding camera",
    "extended-arm selfie perspective at arm's length, chin slightly lowered, direct eye contact with lens beneath lashes, brow arched, upright posture, free arm hanging loose, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, standing mid-pause with weight on one leg, other knee softly bent, torso facing lens with slight angle, direct eye contact with lens, shoulders uneven from holding camera, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, chin dropped toward chest, direct eye contact tilted upward beneath lashes, neck elongated, shoulders rolled slightly forward from holding camera, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, torso angled slightly away from lens, head turned back toward camera over shoulder, direct eye contact with lens, free arm hanging loose, head-to-waist framing",
    "extended-arm selfie perspective at arm's length from slightly above, chin lowered forcing eyes upward to lens, direct eye contact, forehead upper frame, intimate close perspective, shoulders uneven from holding camera",
    "extended-arm selfie perspective at arm's length, free hand mid-motion tucking loose strands behind ear, elbow lifted to shoulder height, head tilted toward working hand, direct eye contact with lens, other shoulder dropped in counterbalance",
    "extended-arm selfie perspective at arm's length from slightly above, face angled toward lens, chin relaxed with lips slightly parted, direct eye contact with lens, shoulders rounded slightly inward from holding camera, head-to-waist framing",
]

# ---------------------------------------------------------------------------
# FANPLACE-ONLY POOLS
# Scenes, framing, poses, and handheld poses are fanplace-specific.
# Lighting, hair, quality, negatives, and identity lock are shared with socials.
# ---------------------------------------------------------------------------

FANPLACE_INDOOR_SCENES = [
    "sitting on the edge of an unmade bed in a dim bedroom, sheets rumpled behind",
    "lying back on pillows in a dim bedroom, soft bedding and blankets around",
    "standing near a bedroom window with curtains half closed, dim private mood",
    "leaning against a bedroom wall beside an open closet, clothes hanging behind",
    "sitting on a sofa in a lived-in living room, cushions messy, low light",
    "reclining on a couch with one arm along the backrest, cozy dim room behind",
    "standing in a dim bathroom near the counter, products scattered, mirror fogged slightly",
    "leaning on a bathroom doorway, tiled wall and warm dim light behind",
    "standing in a hallway with dim ambient light, bedroom door open behind",
    "kneeling on a bed with rumpled sheets, headboard and pillows behind",
    "sitting on the floor beside the bed, blankets and pillows piled nearby",
    "leaning over a dresser in a dim bedroom, perfume bottles and clutter behind",
]

FANPLACE_MIRROR_SCENES = [
    "standing at a bedroom mirror, unmade bed reflected behind, phone covering part of the face",
    "standing at a full-length mirror in a dim bedroom, clothes on chair behind",
    "standing at a bathroom mirror, sink cluttered, tiled wall behind, phone held up",
    "leaning close to a mirror in a dim room, moody reflection and soft shadows",
    "standing at a wardrobe mirror, dim bedroom and hanging clothes behind",
    "sitting on a bed edge facing a mirror, reflection showing rumpled sheets behind",
]

FANPLACE_OUTDOOR_SCENES = [
    "standing on a dim apartment balcony at night, city lights blurred behind",
    "leaning against a car on a quiet night street, streetlamp glow behind",
    "standing in a dim stairwell with concrete walls and moody shadows",
    "standing near a neon sign on a quiet street at night, colored glow behind",
    "standing on a rooftop at night, city lights soft in the background",
    "leaning on a railing in a dim hallway balcony, night air mood",
]

FANPLACE_FRAMING = [
    "close-up face and collarbone framing, intimate crop",
    "tight chest-up framing, shoulders and neckline in frame",
    "waist-up framing, soft close distance",
    "hip-up framing, relaxed body line visible",
    "mid shot with slight low angle, confident body emphasis",
    "mid shot with slight high angle, intimate downward perspective",
    "over-the-shoulder angle, looking back toward camera",
    "side profile framing, body turned slightly away",
    "three-quarter body framing, angled pose visible",
    "close crop from lips to mid-torso, no face crop cutoff awkwardness",
]

FANPLACE_POSES = [
    "subtle arch in lower back, hip angled toward camera, shoulders relaxed, slow confident posture",
    "weight on one hip with soft knee bend, chest turned slightly away, chin tilted down",
    "leaning forward slightly from hips, shoulders soft, teasing half-lidded eye contact",
    "over-the-shoulder glance back toward camera, one shoulder raised, relaxed mouth",
    "sitting with knees angled to one side, torso twisted gently toward camera, soft collarbone line",
    "reclining back on hands, shoulders open, chin lifted slightly, calm seductive gaze",
    "one hand resting on thigh, subtle hip tilt, slow relaxed stance",
    "standing with one leg crossed in front, hips shifted, shoulder dropped, quiet teasing expression",
    "gentle lean against wall, hip popped, head tilted, eyes toward camera",
    "hand lightly touching neck/collarbone area, shoulders angled, soft parted lips neutral",
    "seated lean forward with elbows resting on knees, eyes up toward camera, intimate mood",
    "back slightly arched while standing, one shoulder turned toward camera, relaxed confident posture",
]

FANPLACE_HANDHELD_POSES = [
    "extended-arm selfie perspective at arm's length, direct eye contact with lens, chin tucked slightly, shoulders angled, subtle chest-forward posture, head-to-waist framing",
    "extended-arm selfie perspective at arm's length from slightly above, chin lowered with eyes looking up into lens, lips softly parted neutral, intimate close framing",
    "extended-arm selfie perspective at arm's length, torso angled to side with hips shifted, head turned back toward lens, teasing calm expression, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, one shoulder closer to lens, subtle arch in back, direct eye contact, relaxed mouth, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, camera slightly above eye level, head tilted and neck elongated, soft bedroom-eyes look, close chest-up framing",
    "extended-arm selfie perspective at arm's length, seated pose with knees angled, torso leaning slightly toward lens, direct eye contact, intimate framing",
    "extended-arm selfie perspective at arm's length, reclining angle from above, chin tilted down, eyes up at lens, soft teasing expression, chest-up framing",
    "extended-arm selfie perspective at arm's length, side angle body with face turned to lens, one hand near collarbone, relaxed seductive posture, head-to-waist framing",
    "extended-arm selfie perspective at arm's length, low angle near waist level looking up slightly, hips angled, confident teasing gaze, waist-up framing",
    "extended-arm selfie perspective at arm's length, over-the-shoulder body turn toward lens, lips relaxed, eyes locked on lens, intimate close framing",
]

# ---------------------------------------------------------------------------
# LIGHTING
# ---------------------------------------------------------------------------

LIGHTING_POOLS = {
    "warm": [
        "subtle warm dim indoor lighting, soft shadows, deep blacks, moody atmosphere, slight yellow/orange warmth",
        "dim warm lamp light, soft shadows, moody warm tones, imperfect exposure",
        "dim warm indoor lighting, soft shadows, deep blacks, slight amber warmth, moody",
    ],
    "cool": [
        "cool soft window light, pale blue-white wash, delicate shadows across features",
        "cool daylight bouncing off white walls, crisp clean tones, airy atmosphere",
        "overcast cool ambient light, soft blue-grey shadow across one side of face",
    ],
    "dimlit": [
        "very dim low light, deep shadows swallowing edges, barely lit, moody darkness",
        "single dim bulb overhead casting long shadows downward across features",
        "dim ambient light, deep shadows, intimate gloom, imperfect exposure",
    ],
    "flash": [
        "harsh direct on-camera flash, blown highlights on forehead and nose, sharp falloff into darkness, authentic amateur night photo",
        "direct phone flash straight on, overexposed forehead and cheekbones, hard shadow under chin, raw unedited night selfie",
        "built-in phone flash, cool white blast, shiny nose highlight, dark background, authentic low-light phone photo",
    ],
    "screen": [
        "illuminated only by phone screen glow, cool blue light on face, deep surrounding darkness, intimate night atmosphere",
        "face lit by phone display, cyan-blue cast, dramatic soft shadows, pitch black room, raw amateur night shot",
        "phone screen glow as the only light source, cool cast on face, high contrast, unposed night capture",
    ],
    "mixed": [
        "mixed warm lamp and cool window light, conflicting color temperatures, skin tones split warm and cool, messy real-world lighting",
        "warm bedside lamp plus cool phone screen glow, dual color cast, competing shadows, uneven lighting",
        "dim neon or street glow mixing with indoor lamp, color contamination, urban night mood",
    ],
}

# ---------------------------------------------------------------------------
# QUALITY
# ---------------------------------------------------------------------------

QUALITY = [
    "imperfect composition, shaky handheld iPhone 15 Pro Max feel, natural skin texture, authentic amateur snapchat-style photo, subtle film grain, slight oversharpening, non-AI aesthetic, photorealistic, hyperrealistic"
]

# ---------------------------------------------------------------------------
# NEGATIVES
# ---------------------------------------------------------------------------

DEFAULT_NEGATIVE = (
    "phone visible, mirror selfie, lamp visible, smiling, overly posed, studio lighting, "
    "symmetry, CGI skin, unrealistic texture, accessories, jewelry, necklaces, earrings, cleavage, "
    "third-person view, external photographer, someone else taking photo, full body from distance, tripod shot"
)

MIRROR_NEGATIVE = (
    "lamp visible, smiling, overly posed, studio lighting, symmetry, CGI skin, "
    "unrealistic texture, accessories, jewelry, necklaces, earrings, cleavage"
)

# ---------------------------------------------------------------------------
# IDENTITY LOCK
# ---------------------------------------------------------------------------

IDENTITY_LOCK = "keep model identity, choker, hair, lips color consistent/accurate/similar"

# ---------------------------------------------------------------------------
# BUILT-IN BANKS
# Two hardcoded banks: socials (reference) and fanplace (independent content).
# ---------------------------------------------------------------------------

SOCIALS_BANK = {
    "INDOOR_SCENES": INDOOR_SCENES,
    "MIRROR_SCENES": MIRROR_SCENES,
    "OUTDOOR_SCENES": OUTDOOR_SCENES,
    "FRAMING": FRAMING,
    "HAIR": HAIR,
    "POSES": POSES,
    "HANDHELD_POSES": HANDHELD_POSES,
    "OUTFIT_TOPS_POOLS": OUTFIT_TOPS_POOLS,
    "OUTFIT_BOTTOMS_POOLS": OUTFIT_BOTTOMS_POOLS,
    "LIGHTING_POOLS": LIGHTING_POOLS,
    "QUALITY": QUALITY,
    "DEFAULT_NEGATIVE": DEFAULT_NEGATIVE,
    "MIRROR_NEGATIVE": MIRROR_NEGATIVE,
    "IDENTITY_LOCK": IDENTITY_LOCK,
}

FANPLACE_BANK = {
    "INDOOR_SCENES": FANPLACE_INDOOR_SCENES,
    "MIRROR_SCENES": FANPLACE_MIRROR_SCENES,
    "OUTDOOR_SCENES": FANPLACE_OUTDOOR_SCENES,
    "FRAMING": FANPLACE_FRAMING,
    "HAIR": HAIR,
    "POSES": FANPLACE_POSES,
    "HANDHELD_POSES": FANPLACE_HANDHELD_POSES,
    "OUTFIT_TOPS_POOLS": OUTFIT_TOPS_POOLS_FANPLACE,
    "OUTFIT_BOTTOMS_POOLS": OUTFIT_BOTTOMS_POOLS_FANPLACE,
    "LIGHTING_POOLS": LIGHTING_POOLS,
    "QUALITY": QUALITY,
    "DEFAULT_NEGATIVE": DEFAULT_NEGATIVE,
    "MIRROR_NEGATIVE": MIRROR_NEGATIVE,
    "IDENTITY_LOCK": IDENTITY_LOCK,
}

# ---------------------------------------------------------------------------
# JOB BUILDER
# ---------------------------------------------------------------------------

def build_jobs_multi(count=1, vibe=None, top_category=None, bottom_category=None, camera_style=None, lighting=None, time_of_day=None, destination=None):
    destination = (destination or "socials").lower()
    if destination not in ("socials", "fanplace"):
        destination = "socials"

    bank = SOCIALS_BANK if destination == "socials" else FANPLACE_BANK

    scenes_map = {
        "indoor": bank["INDOOR_SCENES"],
        "outdoor": bank["OUTDOOR_SCENES"],
        "mirror": bank["MIRROR_SCENES"],
    }
    framing_pool = bank["FRAMING"]
    hair_pool = bank["HAIR"]
    handheld_pose_pool = bank["HANDHELD_POSES"]
    mirror_pose_pool = bank["POSES"]
    quality_pool = bank["QUALITY"]
    tops_pools = bank["OUTFIT_TOPS_POOLS"]
    bottoms_pools = bank["OUTFIT_BOTTOMS_POOLS"]
    lighting_pools = bank["LIGHTING_POOLS"]
    default_negative = bank["DEFAULT_NEGATIVE"]
    mirror_negative = bank["MIRROR_NEGATIVE"]
    identity_lock = bank["IDENTITY_LOCK"]

    # Scene selection (vibe/camera_style select from the destination bank)
    if vibe == "outdoor":
        scene_pool = scenes_map["outdoor"]
    elif camera_style == "mirror":
        scene_pool = scenes_map["mirror"]
    else:
        scene_pool = scenes_map["indoor"]

    # Lighting pool selection
    if lighting in lighting_pools:
        light_pool = lighting_pools[lighting]
    else:
        light_pool = []
        for v in lighting_pools.values():
            light_pool.extend(v)

    # Outfit pool selection
    if top_category in tops_pools:
        top_pool = tops_pools[top_category]
    else:
        top_pool = []
        for v in tops_pools.values():
            top_pool.extend(v)
    if bottom_category in bottoms_pools:
        bottom_pool = bottoms_pools[bottom_category]
    else:
        bottom_pool = []
        for v in bottoms_pools.values():
            bottom_pool.extend(v)

    camera_mode = "mirror" if camera_style == "mirror" else "handheld"
    pose_pool = mirror_pose_pool if camera_mode == "mirror" else handheld_pose_pool

    # Negative base
    negative_base = default_negative

    jobs = []
    for i in range(count):
        scene = random.choice(scene_pool)
        framing = random.choice(framing_pool)
        hair = random.choice(hair_pool)
        top = random.choice(top_pool)
        bottom = random.choice(bottom_pool)
        pose = random.choice(pose_pool)
        light = random.choice(light_pool)
        quality = random.choice(quality_pool)

        # flash/screen lighting implies night
        tod = time_of_day
        if lighting in ("flash", "screen") and tod == "day":
            tod = "night"

        # Build named sections
        identity_section = identity_lock if identity_lock else "Alina Sky"
        intent_section = scene
        outfit_section = top + ", " + bottom
        pose_section = "neutral expression, not smiling, " + pose
        env_section = scene
        camera_section = ("Front-facing mirror selfie, vertical 9:16, black iPhone visible in hand" if camera_mode == "mirror"
                          else "Front-facing extended-arm handheld selfie, arm holding camera out of frame at arm's length, vertical 9:16, no phone visible")
        camera_section += ", " + framing
        lighting_section = light
        realism_section = quality
        continuity_section = ("Keep outfit, location, lighting, and styling consistent across the set" if destination == "fanplace"
                              else "Vary camera distance, composition, location, and action")

        negative = mirror_negative if camera_mode == "mirror" else negative_base

        # Assemble final prompt from sections
        prompt_body = ", ".join([
            camera_section,
            env_section,
            hair,
            outfit_section,
            pose_section,
            lighting_section,
            realism_section,
        ])
        if tod == "night":
            prompt_body += ", natural night vibe"
        elif tod == "day":
            prompt_body += ", natural daylight"

        prompt = (
            prompt_body
            + "\n\nnegative prompt: " + negative
            + "\n\n" + identity_lock
        )

        short_id = hashlib.md5((str(len(jobs)) + str(time.time())).encode()).hexdigest()[:6]
        filename = f"{len(jobs)+1:03d}_{short_id}.png"

        jobs.append({
            "id": f"draft-{len(jobs)+1:03d}",
            "title": intent_section[:60],
            "format": "photo",
            "destination": destination,
            "prompt": prompt,
            "negative_prompt": negative,
            "guidance_scale": 0.55,
            "sections": {
                "identity": identity_section,
                "shoot_intent": intent_section,
                "outfit": outfit_section,
                "pose_expression": pose_section,
                "environment": env_section,
                "camera_framing": camera_section,
                "lighting": lighting_section,
                "realism": realism_section,
                "continuity": continuity_section,
                "negative_instructions": negative,
            },
        })

    return jobs


# ---------------------------------------------------------------------------
# SAVE HELPER
# ---------------------------------------------------------------------------

def save_promptbank(jobs, vibe=None, lighting_label=None, suffix=""):
    base = os.path.dirname(os.path.abspath(__file__))
    parts = ["promptbank"]
    if vibe:
        parts.append(vibe)
    if lighting_label:
        parts.append(lighting_label)
    if suffix:
        parts.append(suffix)
    parts.append("1")
    filename = "_".join(parts) + ".json"
    path = os.path.join(base, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(jobs)} jobs -> {path}")
    return path


def list_presets():
    return {
        "destinations": ["socials", "fanplace"],
        "vibes": ["indoor", "outdoor"],
        "camera_styles": ["handheld", "mirror"],
        "top_categories": list(SOCIALS_BANK["OUTFIT_TOPS_POOLS"].keys()),
        "bottom_categories": list(SOCIALS_BANK["OUTFIT_BOTTOMS_POOLS"].keys()),
        "top_categories_fanplace": list(FANPLACE_BANK["OUTFIT_TOPS_POOLS"].keys()),
        "bottom_categories_fanplace": list(FANPLACE_BANK["OUTFIT_BOTTOMS_POOLS"].keys()),
        "lighting": list(LIGHTING_POOLS.keys()),
        "time_of_day": ["day", "night"],
    }


def build_jobs(*args, **kwargs):
    return build_jobs_multi(*args, **kwargs)


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    vibe = sys.argv[2] if len(sys.argv) > 2 else None
    camera = sys.argv[3] if len(sys.argv) > 3 else None
    tod = sys.argv[4] if len(sys.argv) > 4 else None

    jobs = build_jobs_multi(count=n, vibe=vibe, camera_style=camera, time_of_day=tod)
    for i, job in enumerate(jobs, 1):
        print(f"\n{'='*60}")
        print(f"JOB {i} — {job['id']} ({job['destination']})")
        print(f"{'='*60}")
        print(job["prompt"])
        print(f"title: {job['title']}")

    save_promptbank(jobs, vibe=vibe)