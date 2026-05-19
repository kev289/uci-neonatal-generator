import bpy
import bmesh
import math

# ════════════════════════════════════════════════════════
#  1. UTILIDADES PRIMITIVAS
# ════════════════════════════════════════════════════════
_obj_counter = {}

def uid(base):
    """Genera nombre único para evitar colisiones."""
    _obj_counter[base] = _obj_counter.get(base, 0) + 1
    return f"{base}_{_obj_counter[base]:04d}"

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for d in [bpy.data.meshes, bpy.data.curves,
              bpy.data.materials, bpy.data.lights]:
        for b in list(d):
            d.remove(b)

def link(obj, col):
    col.objects.link(obj)

def make_mat(name, rgb, rough=0.6, metal=0.0, alpha=1.0, emit=None):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value  = (*rgb, 1.0)
    b.inputs["Roughness"].default_value   = rough
    b.inputs["Metallic"].default_value    = metal
    if alpha < 1.0:
        b.inputs["Alpha"].default_value = alpha
        m.blend_method = 'BLEND'
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1.0)
        b.inputs["Emission Strength"].default_value = 2.0
    return m

def box(name, loc, sc, mat=None, col=None):
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bm.to_mesh(me)
    bm.free()
    ob.location, ob.scale = loc, sc
    (col or bpy.context.scene.collection).objects.link(ob)
    if mat: ob.data.materials.append(mat)
    return ob

def cyl(name, loc, r, d, mat=None, col=None, seg=12):
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False,
                          segments=seg, radius1=r, radius2=r, depth=d)
    bm.to_mesh(me)
    bm.free()
    ob.location = loc
    (col or bpy.context.scene.collection).objects.link(ob)
    if mat: ob.data.materials.append(mat)
    return ob

def sphere(name, loc, r, mat=None, col=None, seg=10):
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    bm.to_mesh(me)
    bm.free()
    ob.location = loc
    (col or bpy.context.scene.collection).objects.link(ob)
    if mat: ob.data.materials.append(mat)
    return ob

def txt(text, loc, sz=0.18, rot=(1.5708,0,0), mat=None, col=None):
    bpy.ops.object.text_add(location=loc)
    ob = bpy.context.active_object
    ob.data.body    = text
    ob.data.size    = sz
    ob.data.align_x = 'CENTER'
    ob.rotation_euler = rot
    if mat:  ob.data.materials.append(mat)
    if col:
        col.objects.link(ob)
        bpy.context.scene.collection.objects.unlink(ob)
    return ob

def new_col(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    return c

# ════════════════════════════════════════════════════════
#  2. PALETA DE MATERIALES
# ════════════════════════════════════════════════════════
def build_mats():
    M = {}
    # ─ Estructura ─────────────────────────────────────
    M["piso_vinilo"]  = make_mat("piso_vinilo",  (.92,.93,.90), rough=0.70)
    M["piso_bambu"]   = make_mat("piso_bambu",   (.76,.62,.38), rough=0.82)
    M["piso_gris"]    = make_mat("piso_gris",    (.80,.80,.78), rough=0.75)
    M["muro"]         = make_mat("muro",         (.97,.97,.96), rough=0.90)
    M["muro_verde"]   = make_mat("muro_verde",   (.72,.86,.68), rough=0.88)
    M["muro_tierra"]  = make_mat("muro_tierra",  (.82,.76,.62), rough=0.90)
    M["vidrio"]       = make_mat("vidrio",       (.75,.90,.85), rough=0.04, alpha=0.28)
    M["vidrio_azul"]  = make_mat("vidrio_azul",  (.68,.85,.95), rough=0.04, alpha=0.25)
    M["losa"]         = make_mat("losa",         (.75,.78,.72), rough=0.92)
    M["techo_verde"]  = make_mat("techo_verde",  (.22,.55,.20), rough=0.96)
    M["lucernario"]   = make_mat("lucernario",   (.88,.96,.99), rough=0.02, alpha=0.18)
    M["concreto"]     = make_mat("concreto",     (.68,.67,.65), rough=0.92)
    M["madera"]       = make_mat("madera",       (.70,.50,.28), rough=0.82)
    M["madera_c"]     = make_mat("madera_c",     (.86,.74,.52), rough=0.80)
    
    # ─ Colores funcionales ────────────────────────────
    M["verde_gas"]    = make_mat("verde_gas",    (.05,.60,.20))
    M["amarillo"]     = make_mat("amarillo",     (.95,.80,.05))
    M["rojo"]         = make_mat("rojo",         (.85,.10,.10))
    M["azul"]         = make_mat("azul",         (.10,.35,.80))
    M["azul_c"]       = make_mat("azul_c",       (.45,.72,.90))
    M["blanco"]       = make_mat("blanco",       (.99,.99,.99))
    M["negro"]        = make_mat("negro",        (.04,.04,.04))
    M["naranja"]      = make_mat("naranja",      (.90,.45,.05))
    M["morado"]       = make_mat("morado",       (.55,.10,.70))
    
    # ─ Equipos ────────────────────────────────────────
    M["incu"]         = make_mat("incu",         (.84,.93,.97), rough=0.28, metal=0.10)
    M["cuna_mat"]     = make_mat("cuna_mat",     (.80,.90,.95), rough=0.40)
    M["eq_med"]       = make_mat("eq_med",       (.90,.91,.93), rough=0.16, metal=0.38)
    M["monitor"]      = make_mat("monitor",      (.22,.22,.26), rough=0.40, metal=0.60)
    M["acero"]        = make_mat("acero",        (.55,.55,.58), rough=0.25, metal=0.88)
    M["lavamanos_m"]  = make_mat("lavamanos_m",  (.90,.91,.93), rough=0.16, metal=0.38)
    M["colchon"]      = make_mat("colchon",      (.93,.93,.91), rough=0.85)
    
    # ─ Verde / ecológico ──────────────────────────────
    M["cesped"]       = make_mat("cesped",       (.18,.52,.15), rough=0.98)
    M["tierra"]       = make_mat("tierra",       (.38,.24,.12), rough=1.00)
    M["hoja"]         = make_mat("hoja",         (.10,.48,.12), rough=0.95)
    M["hoja_osc"]     = make_mat("hoja_osc",     (.05,.30,.08), rough=0.95)
    M["tronco"]       = make_mat("tronco",       (.42,.28,.12), rough=0.90)
    M["solar"]        = make_mat("solar",        (.05,.10,.28), rough=0.10, metal=0.50)
    M["solar_marco"]  = make_mat("solar_marco",  (.60,.60,.62), rough=0.28, metal=0.92)
    M["agua"]         = make_mat("agua",         (.20,.55,.80), rough=0.04, alpha=0.65)
    M["cisterna_m"]   = make_mat("cisterna_m",   (.30,.45,.60), rough=0.40, metal=0.60)
    M["metal_v"]      = make_mat("metal_v",      (.45,.45,.48), rough=0.18, metal=0.96)
    
    # ─ LED ────────────────────────────────────────────
    M["led_w"]        = make_mat("led_w",        (.80,.92,1.0), emit=(.80,.92,1.0))
    M["led_warm"]     = make_mat("led_warm",     (1.0,.92,.75), emit=(1.0,.92,.75))
    
    # ─ Personas (silueta) ─────────────────────────────
    M["piel"]         = make_mat("piel",         (.88,.68,.50), rough=0.90)
    M["bata_blanca"]  = make_mat("bata_blanca",  (.97,.97,.97), rough=0.88)
    M["ropa_azul"]    = make_mat("ropa_azul",    (.25,.45,.75), rough=0.85)
    M["ropa_verde2"]  = make_mat("ropa_verde2",  (.20,.60,.30), rough=0.85)
    M["ropa_civ"]     = make_mat("ropa_civ",     (.55,.42,.32), rough=0.85)
    return M

# ════════════════════════════════════════════════════════
#  3. FIGURAS HUMANAS ESTILIZADAS
# ════════════════════════════════════════════════════════
def persona(name, x, y, ropa_mat, M, col, z_base=0.0):
    """Figura humana minimalista (cilindro + esfera)."""
    cyl(uid(name+"_cpo"), (x,y,z_base+0.55), .18, 1.0, ropa_mat, col, 8)
    sphere(uid(name+"_cab"),(x,y,z_base+1.15),.13, M["piel"], col, 8)

def poblar_uci(M, col):
    """Médicos y enfermeros en UCI intensivo."""
    for x,y,ropa in [
        (-6.5,-6.0, M["bata_blanca"]),
        (-2.5,-6.0, M["ropa_verde2"]),
        ( 1.5,-6.0, M["bata_blanca"]),
        ( 5.5,-6.0, M["ropa_verde2"]),
        ( 0.0,-3.8, M["ropa_azul"]),
        ( 0.8,-3.8, M["ropa_azul"]),
    ]:
        persona("ENF_UCI",x,y,ropa,M,col)

def poblar_intermedio(M, col):
    for x,y,ropa in [
        (-5.5,8.5,M["bata_blanca"]),
        (2.5, 8.5,M["ropa_verde2"]),
        (0,   6.5,M["ropa_azul"]),
    ]:
        persona("ENF_CIN",x,y,ropa,M,col)

def poblar_espera(M, col):
    for x,y,ropa in [
        (12.5,-10.5,M["ropa_civ"]),
        (13.5,-10.0,M["ropa_civ"]),
        (14.5,-10.5,M["ropa_azul"]),
    ]:
        persona("FAM",x,y,ropa,M,col)

def poblar_aislamiento(M, col):
    persona("MED_AIS",14,8,M["bata_blanca"],M,col)
    persona("ENF_AIS",16,7.5,M["ropa_verde2"],M,col)

# ════════════════════════════════════════════════════════
#  4. EQUIPOS MÉDICOS DETALLADOS
# ════════════════════════════════════════════════════════
def incubadora(x,y,M,col):
    box(uid("INC_base"), (x,y,.44),   (.65,.45,.80), M["incu"], col)
    box(uid("INC_cupo"), (x,y,.895),  (.60,.40,.25), M["vidrio_azul"], col)
    box(uid("INC_tapa"), (x,y,1.03),  (.62,.42,.03), M["acero"], col)
    for dx,dy in [(-.25,-.18),(.25,-.18),(-.25,.18),(.25,.18)]:
        box(uid("INC_rue"),(x+dx,y+dy,.04),(.06,.06,.08),M["negro"],col)
    # pantallita frontal
    box(uid("INC_pan"),(x,y-.228,.75),(.20,.02,.14),M["monitor"],col)

def monitor_multip(x,y,M,col):
    box(uid("MON_sp"),(x,y,.75),(.05,.05,1.50),M["acero"],col)
    box(uid("MON_pa"),(x,y,1.55),(.38,.06,.28),M["monitor"],col)
    box(uid("MON_sc"),(x,y+.036,1.55),(.33,.01,.23),M["azul_c"],col)

def cuna_radiante(x,y,M,col):
    box(uid("CCR_bs"),(x,y,.44),(.70,.50,.85),M["acero"],col)
    box(uid("CCR_sp"),(x,y,.90),(.68,.48,.06),M["cuna_mat"],col)
    box(uid("CCR_br"),(x,y,1.20),(.04,.04,.65),M["acero"],col)
    box(uid("CCR_ca"),(x,y,1.52),(.32,.12,.16),M["rojo"],col)
    # base colchón
    box(uid("CCR_co"),(x,y,.94),(.55,.36,.08),M["colchon"],col)

def bomba(x,y,z,M,col):
    box(uid("BI_c"),(x,y,z),(.12,.08,.20),M["eq_med"],col)
    box(uid("BI_p"),(x,y+.046,z+.04),(.07,.01,.08),M["azul_c"],col)

def ventilador(x,y,M,col):
    box(uid("VT_b"),(x,y,.22),(.36,.32,.38),M["eq_med"],col)
    box(uid("VT_p"),(x,y+.162,.42),(.28,.02,.22),M["monitor"],col)
    box(uid("VT_t"),(x,y+.162,.24),(.28,.02,.10),M["azul_c"],col)

def fototerapia(x,y,M,col):
    box(uid("FT_s"),(x,y,.75),(.05,.05,1.50),M["acero"],col)
    box(uid("FT_l"),(x,y,1.56),(.42,.09,.09),M["led_w"],col)

def lavamanos(x,y,M,col,no_manual=False):
    box(uid("LM_m"),(x,y,.40),(.60,.45,.80),M["lavamanos_m"],col)
    box(uid("LM_p"),(x,y,.82),(.55,.40,.06),M["lavamanos_m"],col)
    box(uid("LM_g"),(x,y+.02,.92),(.04,.04,.16),M["acero"],col)
    if no_manual:
        # sensor
        box(uid("LM_sen"),(x,.02+y,.98),(.06,.06,.06),M["negro"],col)

def panel_cabecera(x,y,z,M,col):
    """Panel cabecera con tomas de gases."""
    box(uid("PC_c"),(x,y,z+.30),(.82,.09,.62),M["eq_med"],col)
    # tomas gases coloreadas
    for i,mc in enumerate([M["verde_gas"],M["amarillo"],M["blanco"]]):
        box(uid("PC_t"),(x-.26+i*.26,y-.05,z+.30),(.08,.02,.08),mc,col)
    # tomas eléctricas
    for i in range(3):
        box(uid("PC_e"),(x-.24+i*.24,y-.05,z+.55),(.06,.02,.06),M["rojo"],col)

def guardaescobas(x,y,z,lx,M,col):
    """Media caña guardaescobas."""
    box(uid("GE"),(x,y,z),(lx,.05,.08),M["muro"],col)

def tablero_aislamiento(x,y,M,col):
    box(uid("TA_f"),(x,y,1.40),(.50,.06,.60),M["eq_med"],col)
    box(uid("TA_p"),(x,y+.035,1.40),(.44,.01,.52),M["monitor"],col)

def modulo_enfermeria(x,y,M,col):
    """Estación central en U con monitores."""
    # Mueble en U
    box(uid("ENF_f"),(x,y,.55),(2.50,.92,1.10),M["muro"],col)
    box(uid("ENF_t"),(x,y,1.11),(2.55,.96,.06),M["acero"],col)
    box(uid("ENF_l"),(x-1.15,y+.55,.55),(.22,.92,1.10),M["muro"],col)
    box(uid("ENF_r"),(x+1.15,y+.55,.55),(.22,.92,1.10),M["muro"],col)
    # Monitores
    for dx in [-0.75,0,.75]:
        box(uid("ENF_m"),(x+dx,y-.44,1.30),(.38,.06,.28),M["monitor"],col)
        box(uid("ENF_s"),(x+dx,y-.44+.036,1.30),(.33,.01,.23),M["azul_c"],col)
    # Sillas
    for dx in [-.90,.90]:
        box(uid("ENF_si"),(x+dx,y+.65,.25),(.40,.40,.50),M["azul_c"],col)
        box(uid("ENF_rs"),(x+dx,y+.88,.50),(.40,.08,.44),M["azul_c"],col)

def contenedor(x,y,cmat,M,col):
    box(uid("RC_c"),(x,y,.24),(.28,.28,.46),cmat,col)
    box(uid("RC_t"),(x,y,.48),(.30,.30,.08),M["negro"],col)

def poceta(x,y,M,col):
    box(uid("POC_b"),(x,y,.50),(.85,.62,.92),M["lavamanos_m"],col)
    box(uid("POC_t"),(x,y,.82),(.80,.58,.10),M["lavamanos_m"],col)
    box(uid("POC_g"),(x,y+.02,.96),(.04,.04,.18),M["acero"],col)

def estante(x,y,n,M,col):
    box(uid("EST_l"),(x-1.90,y,.70),(.06,.40,1.40),M["acero"],col)
    box(uid("EST_r"),(x+1.90,y,.70),(.06,.40,1.40),M["acero"],col)
    for i in range(n):
        box(uid("EST_s"),(x,y,.20+i*.45),(4.0,.36,.05),M["madera"],col)

def camilla(x,y,M,col):
    box(uid("CAM_b"),(x,y,.40),(.65,1.92,.72),M["acero"],col)
    box(uid("CAM_c"),(x,y,.78),(.62,1.86,.12),M["colchon"],col)
    for dx,dy in [(-.28,-.86),(.28,-.86),(-.28,.86),(.28,.86)]:
        box(uid("CAM_r"),(x+dx,y+dy,.04),(.08,.08,.08),M["negro"],col)

def silla(x,y,mat,M,col):
    box(uid("SL_a"),(x,y,.24),(.46,.46,.46),mat,col)
    box(uid("SL_r"),(x,y+.22,.50),(.46,.08,.44),mat,col)
    for dx,dy in [(-.20,-.18),(.20,-.18),(-.20,.18),(.20,.18)]:
        box(uid("SL_p"),(x+dx,y+dy,.12),(.05,.05,.22),M["negro"],col)

def refrigerador(x,y,M,col):
    box(uid("REF_c"),(x,y,.75),(.65,.68,1.52),M["acero"],col)
    box(uid("REF_t"),(x,y,.02),(.66,.69,.06),M["acero"],col)
    box(uid("REF_h"),(x+.28,y-.345,.75),(.02,.02,.80),M["negro"],col)

def tuberias_gases(col,M):
    """Tuberías de gases en pared norte del UCI — réplica exacta."""
    configs = [
        ("PIPE_O2",   M["verde_gas"]),
        ("PIPE_AIR",  M["amarillo"]),
        ("PIPE_VAC",  M["blanco"]),
    ]
    for i,(name,mc) in enumerate(configs):
        z = 2.62 - i*.13
        box(uid(name),(0,-10.06,z),(20.0,.07,.07),mc,col)

def led_strip(x,y,z,lng,M,col,warm=True):
    mat = M["led_warm"] if warm else M["led_w"]
    box(uid("LED"),(x,y,z),(lng,.06,.04),mat,col)

# ════════════════════════════════════════════════════════
#  5. ELEMENTOS HOSPITAL VERDE
# ════════════════════════════════════════════════════════
def techo_verde(cx,cy,z,w,l,M,col,pfx="TV"):
    """Jardín extensivo sobre losa."""
    box(uid(pfx+"_sub"),(cx,cy,z+.10),(w,l,.20),M["tierra"],col)
    box(uid(pfx+"_ces"),(cx,cy,z+.22),(w,l,.10),M["cesped"],col)
    for i,(dx,dy,r) in enumerate([
        (-w*.30,-l*.25,.30),(w*.20,-l*.30,.22),
        (-w*.10, l*.20,.28),(w*.35, l*.30,.20),(0,0,.35)
    ]):
        sphere(uid(pfx+f"_arb{i}"),(cx+dx,cy+dy,z+.50),r,M["hoja"],col,8)
    # bordes retenedores
    for bn,bx,bby,blx,bly in [
        (pfx+"_bn",cx,cy+l/2,w+.10,.12),
        (pfx+"_bs",cx,cy-l/2,w+.10,.12),
        (pfx+"_bo",cx-w/2,cy,.12,l),
        (pfx+"_be",cx+w/2,cy,.12,l),
    ]:
        box(uid(bn),(bx,bby,z+.18),(blx,bly,.25),M["concreto"],col)

def panel_solar(cx,cy,z,M,col,pfx="PS"):
    box(uid(pfx+"_mar"),(cx,cy,z),(1.05,.65,.04),M["solar_marco"],col)
    box(uid(pfx+"_cel"),(cx,cy,z+.025),(1.00,.60,.02),M["solar"],col)
    for r in range(4):
        box(uid(pfx+f"_ln{r}"),(cx,cy-.22+r*.14,z+.034),(.96,.01,.005),M["azul_c"],col)

def arreglo_solar(cx,cy,z,filas,cols,M,col,pfx="SOL"):
    for r in range(filas):
        for c in range(cols):
            px = cx + c*1.15 - (cols-1)*.575
            py = cy + r*0.75 - (filas-1)*.375
            panel_solar(px,py,z,M,col,f"{pfx}_{r}_{c}")
    box(uid(pfx+"_sop"),(cx,cy,z-.15),(cols*1.15+.20,filas*.75+.20,.08),M["metal_v"],col)

def lucernario(cx,cy,z,w,l,M,col,pfx="LUC"):
    box(uid(pfx+"_vid"),(cx,cy,z+.10),(w,l,.12),M["lucernario"],col)
    for bn,bx,by,blx,bly in [
        (pfx+"_mn",cx,cy+l/2,w+.10,.08),
        (pfx+"_ms",cx,cy-l/2,w+.10,.08),
        (pfx+"_mo",cx-w/2,cy,.08,l),
        (pfx+"_me",cx+w/2,cy,.08,l),
    ]:
        box(uid(bn),(bx,by,z+.10),(blx,bly,.18),M["metal_v"],col)

def ventana_alta(cx,cy,z,w,M,col):
    box(uid("VH_vid"),(cx,cy,z),(w,.04,.55),M["lucernario"],col)
    box(uid("VH_mar"),(cx,cy,z),(w+.04,.06,.60),M["metal_v"],col)

def jardin_vertical(cx,cy,z_bot,alto,ancho,M,col,pfx="JV"):
    box(uid(pfx+"_bas"),(cx,cy,z_bot+alto/2),(ancho,.12,alto),M["tierra"],col)
    rows = int(alto/.36)
    cols = int(ancho/.42)
    for r in range(rows):
        for c in range(cols):
            px = cx - ancho/2 + .21 + c*.42
            pz = z_bot + .22 + r*.36
            mat = M["cesped"] if (r+c)%2==0 else M["hoja"]
            sphere(uid(pfx+f"_pl"),(px,cy-.09,pz),.14,mat,col,6)

def arbol_interior(cx,cy,M,col,pfx="ARB"):
    cyl(uid(pfx+"_mac"),(cx,cy,.20),.36,.40,M["tierra"],col,10)
    cyl(uid(pfx+"_tr"), (cx,cy,.80),.08,1.20,M["tronco"],col,8)
    for dx,dy,dz,r in [(0,0,1.80,.50),(.30,.20,1.65,.35),(-.25,.10,1.70,.38),
                        (.10,-.30,1.60,.32),(0,0,2.15,.30)]:
        mat = M["hoja"] if dz>1.70 else M["hoja_osc"]
        sphere(uid(pfx+"_cop"),(cx+dx,cy+dy,dz),r,mat,col,10)

def cisterna(cx,cy,M,col):
    box(uid("CIS_tp"),(cx,cy,-.28),(2.20,1.60,.20),M["concreto"],col)
    box(uid("CIS_ag"),(cx,cy,-.58),(2.10,1.50,.40),M["agua"],col)
    box(uid("CIS_pa"),(cx,cy,-.58),(2.22,1.62,.45),M["cisterna_m"],col)
    cyl(uid("CIS_bj"),(cx-1.0,cy,1.50),.06,3.20,M["azul_c"],col,8)
    txt("CISTERNA\nAGUA LLUVIA",(cx,cy+.85,.12),.14,(1.5708,0,0),M["negro"],col)

def franja_biofilica(cx,cy,z,lng,M,col):
    """Franja verde decorativa en pared interior."""
    box(uid("FB"),(cx,cy,z),(lng,.02,.22),M["cesped"],col)

# ════════════════════════════════════════════════════════
#  6. EXTERIOR BIOFÍLICO
# ════════════════════════════════════════════════════════
def exterior_verde(M,col):
    # Pasto perimetral
    for nm,lc,sc in [
        ("EJ_n",(0,-19,.01),(38,4,.10)),
        ("EJ_s",(0, 22,.01),(38,4,.10)),
        ("EJ_o",(-20,1,.01),(4,42,.10)),
        ("EJ_e",(22,1,.01),(4,42,.10)),
    ]:
        box(uid(nm),lc,sc,M["cesped"],col)
    # Árboles exteriores
    for ax,ay in [(-15,-17),(0,-17),(15,-17),(-15,21),(15,21),
                  (-18,-6),(-18,6),(-18,13),(21,-8),(21,6)]:
        cyl(uid("EXT_tr"),(ax,ay,1.00),.12,2.0,M["tronco"],col,6)
        sphere(uid("EXT_cp"),(ax,ay,2.40),.70,M["hoja"],col,8)
    # Ciclovía
    box(uid("CIC"),(20,-6,.04),(1.80,28,.06),M["azul_c"],col)
    txt("CICLOVÍA",(20,0,.22),.18,(1.5708,0,0),M["negro"],col)
    # Acera
    box(uid("ACE"),(0,18,.03),(12,3,.06),M["concreto"],col)
    # Rampa accesible
    box(uid("RAM"),(6,17,.08),(2.5,2.5,.15),M["concreto"],col)
    txt("RAMPA\nACCESIBLE",(6,17,.32),.13,(1.5708,0,0),M["negro"],col)
    # Biciparqueadero
    for i in range(6):
        box(uid("BKR"),(15+i*.55,20,.25),(.06,.40,.50),M["metal_v"],col)
    txt("BICIPARQUEADERO",(17.5,20,.68),.13,(1.5708,0,0),M["negro"],col)
    # Compostaje
    box(uid("COM_b"),(-17,18,.25),(1.20,.80,.50),M["tierra"],col)
    txt("COMPOSTAJE",(-17,18,.68),.13,(1.5708,0,0),M["negro"],col)
    # Placa identificadora
    box(uid("PLA"),(0,20.5,.60),(6.0,.08,.80),M["muro"],col)
    txt("HOSPITAL VERDE\nUCI NEONATAL — Res. 3100",(0,20.5,1.00),.20,(1.5708,0,0),M["negro"],col)

# ════════════════════════════════════════════════════════
#  7. CONSTRUCCIÓN DE ZONAS
# ════════════════════════════════════════════════════════
# ──────────────────────────────────────────────────────
def zona_uci_intensivo(M, col_uci, col_verde):
    """
    Réplica fiel de la maqueta física (img 1 de 2):
    3 puestos con cunas + paneles cabecera + tuberías de gases
    + tablero aislamiento + guardaescobas media caña
    """
    # Piso vinilo ecológico
    box(uid("PISO_UCI"),(0,-5,.01),(16,12,.15),M["piso_vinilo"],col_uci)
    # ── Muros perimetrales ──
    box(uid("W_n"), (0,-10.1,1.5),(16.2,.20,3.0),M["muro"],col_uci)
    box(uid("W_se"),(-6, 1.1,1.5),(4.0,.20,3.0),M["muro"],col_uci)
    box(uid("W_sd"),( 6, 1.1,1.5),(4.0,.20,3.0),M["muro"],col_uci)
    box(uid("W_o"), (-8.1,-5,1.5),(.20,12.2,3.0),M["muro"],col_uci)
    box(uid("W_ev"),( 8.1,-5,1.5),(.20,12.2,3.0),M["vidrio"],col_uci)
    # Franja biofílica muro norte (como en maqueta física)
    franja_biofilica(0,-10.06,.85,15.8,M,col_verde)
    franja_biofilica(0,-10.06,2.25,15.8,M,col_verde)
    # Techo losa
    box(uid("TCH_UCI"),(0,-5,3.05),(16.4,12.4,.15),M["losa"],col_uci)
    # Lucernario central
    lucernario(0,-5,3.05,5.0,3.5,M,col_uci,"LUC_UCI")

    # Ventanas altas ventilación cruzada
    ventana_alta(-4,-10.09,2.48,.20,M,col_uci)
    ventana_alta( 4,-10.09,2.48,.20,M,col_uci)
    # LED techo cálido
    for yl in [-8.5,-6.0,-3.5,-1.0]:
        led_strip(0,yl,2.97,12.0,M,col_uci,warm=True)
    # Tuberías de gases (réplica exacta maqueta física)
    tuberias_gases(col_uci,M)
    # ── Puestos de atención (4 cunas) ──
    puestos = [(-5.5,-7.5),(-1.5,-7.5),(2.5,-7.5),(6.5,-7.5)]
    for i,(px,py) in enumerate(puestos):
        incubadora(px,py,M,col_uci)
        monitor_multip(px+.85,py,M,col_uci)
        panel_cabecera(px,py-1.25,.80,M,col_uci)
        bomba(px-.88,py,.90,M,col_uci)
        bomba(px-.88,py,1.15,M,col_uci)
        if i%2==0: ventilador(px-.88,py+.55,M,col_uci)
        if i%3==0: fototerapia(px+.42,py+.62,M,col_uci)
        # espacio mínimo por cuna (línea en piso)
        box(uid("ESP_MIN"),(px,py+.90,.016),(.90,.02,.01),M["amarillo"],col_uci)
    # Cunas calor radiante
    cuna_radiante(-6.5,-4.5,M,col_uci)
    cuna_radiante(-2.5,-4.5,M,col_uci)
    # Tablero de aislamiento
    tablero_aislamiento(-7.80,-9.50,M,col_uci)
    # Lavamanos no-manuales sectorizado
    for lx in [-6.5,0,6.5]:
        lavamanos(lx,-1.5,M,col_uci,no_manual=True)
    # Guardaescobas media caña
    for gy in [(-9.98,.07),(1.02,.07)]:
        guardaescobas(0,gy[0],.04,15.8,M,col_uci)
    guardaescobas(-8.06,-5,.04,.10,M,col_uci)
    # Estación central de enfermería
    modulo_enfermeria(0,-3.5,M,col_uci)
    # Árbol biofílico interior (rincón NW)
    arbol_interior(-7,-1,M,col_verde,"ARB_UCI")
    # Jardín vertical muro oeste
    jardin_vertical(-7.94,-5,.20,2.50,4.0,M,col_verde,"JV_UCI")
    # Etiquetas
    mat_lbl = M["negro"]
    txt("ÁREA DE CUIDADO INTENSIVO NEONATAL (RESOLUCIÓN 3100)",
        (0,-9.8,3.35),.20,(1.5708,0,0),mat_lbl,col_uci)
    txt("RED DE GASES MEDICINALES  O2(VERDE) / AIRE(AMARILLO) / VACÍO(BLANCO)",
        (-6.5,-10.08,2.90),.11,(1.5708,0,0),mat_lbl,col_uci)
    txt("PANEL DE CABECERA",(-5.5,-8.90,1.80),.11,(1.5708,0,0),mat_lbl,col_uci)
    txt("TOMAS ROJAS (EMERGENCIA)",(-7.5,-9.5,1.10),.10,(1.5708,0,0),mat_lbl,col_uci)
    txt("TABLERO DE AISLAMIENTO",(-7.80,-9.10,1.90),.10,(1.5708,0,0),mat_lbl,col_uci)
    txt("ESPACIO MÍNIMO POR CUNA",(-5.5,-8.6,.18),.10,(1.5708,0,0),mat_lbl,col_uci)
    txt("GUARDAESCOBAS MEDIA CAÑA",(0,-9.50,.18),.10,(1.5708,0,0),mat_lbl,col_uci)
    poblar_uci(M,col_uci)

# ──────────────────────────────────────────────────────
def zona_apoyo_filtro(M,col):
    """
    Sección de Apoyo y Filtro (ala derecha maqueta física):
    lavamanos no-manual, filtro acceso, trabajo limpio/sucio,
    poceta lavado, contenedores diferenciados.
    """
    ox,oy = 10,-5
    box(uid("PISO_APF"),(ox,oy,.01),(6,10,.15),M["piso_gris"],col)
    box(uid("W_apfn"),(ox,oy-5.1,1.5),(6.2,.20,3.0),M["muro"],col)
    box(uid("W_apfs"),(ox,oy+5.1,1.5),(6.2,.20,3.0),M["muro"],col)
    box(uid("W_apfe"),(ox+3.1,oy,1.5),(.20,10.2,3.0),M["muro"],col)
    box(uid("TCH_APF"),(ox,oy,3.05),(6.4,10.4,.15),M["losa"],col)
    led_strip(ox,oy-2,2.97,5.0,M,col,warm=False)
    led_strip(ox,oy+2,2.97,5.0,M,col,warm=False)
    # Filtro de acceso (doble puerta vidrio)
    box(uid("FIL_p1"),(8.04,oy,1.0),(.05,.82,2.0),M["vidrio"],col)
    box(uid("FIL_p2"),(8.04,oy+.95,1.0),(.05,.82,2.0),M["vidrio"],col)
    # Lavamanos no manual
    lavamanos(ox-1,oy-2,M,col,no_manual=True)
    # Mueble trabajo limpio (medicamentos)
    box(uid("TL_m"),(ox+.5,oy-3,.50),(2.0,.55,1.0),M["muro"],col)
    box(uid("TL_t"),(ox+.5,oy-3,1.02),(2.05,.58,.05),M["acero"],col)
    estante(ox+.5,oy-3.60,2,M,col)
    # Mueble trabajo sucio
    box(uid("TS_m"),(ox+.5,oy+2,.50),(2.0,.55,1.0),M["muro"],col)
    box(uid("TS_t"),(ox+.5,oy+2,1.02),(2.05,.58,.05),M["acero"],col)

    # Poceta de lavado
    poceta(ox+1.5,oy-.5,M,col)
    # 5 contenedores ecológicos
    colores = [M["verde_gas"],M["azul"],M["amarillo"],M["rojo"],M["naranja"]]
    labels  = ["BIO","PAPEL","PLÁST","PELIG","CORP"]
    for i,(cmat,_) in enumerate(zip(colores,labels)):
        contenedor(ox-.50+i*.64,oy+3.20,cmat,M,col)
    # Etiquetas
    txt("SECCIÓN DE APOYO Y FILTRO",(ox,oy-5.4,3.35),.18,(1.5708,0,0),M["negro"],col)
    txt("FILTRO DE ACCESO",(8.04,oy+.5,2.20),.12,(1.5708,0,0),M["negro"],col)
    txt("LAVAMANOS NO MANUAL",(ox-1,oy-1.0,1.20),.11,(1.5708,0,0),M["negro"],col)
    txt("TRABAJO LIMPIO\n(MEDICAMENTOS)",(ox+.5,oy-3,1.28),.11,(1.5708,0,0),M["negro"],col)
    txt("TRABAJO SUCIO\n(RESIDUOS)",(ox+.5,oy+2,1.28),.11,(1.5708,0,0),M["negro"],col)
    txt("POCETA DE LAVADO",(ox+1.5,oy-.5,1.22),.10,(1.5708,0,0),M["negro"],col)

# ──────────────────────────────────────────────────────
def zona_cuidado_intermedio(M,col_cin,col_verde):
    ox,oy = 0,8
    box(uid("PISO_CIN"),(ox,oy,.01),(16,8,.15),M["piso_vinilo"],col_cin)
    box(uid("W_cinn"),(ox,oy+4.1,1.5),(16.2,.20,3.0),M["muro"],col_cin)
    box(uid("W_cino"),(-8.1,oy,1.5),(.20,8.2,3.0),M["muro"],col_cin)
    box(uid("W_cine"),(8.1,oy,1.5),(.20,8.2,3.0),M["muro"],col_cin)
    box(uid("W_cinvs"),(ox,oy-4.1,1.5),(16.2,.20,3.0),M["vidrio"],col_cin)
    box(uid("TCH_CIN"),(ox,oy,3.05),(16.4,8.4,.15),M["losa"],col_cin)
    lucernario(ox,oy,3.05,4.0,3.0,M,col_cin,"LUC_CIN")
    led_strip(ox,oy+1.8,2.97,14.0,M,col_cin,warm=True)
    led_strip(ox,oy-1.8,2.97,14.0,M,col_cin,warm=True)
    for i,cx in enumerate([-6,-3,0,3,6,0]):
        cy = oy+(1.5 if i<5 else -1.5)
        incubadora(cx,cy,M,col_cin)
        monitor_multip(cx+.85,cy,M,col_cin)
    lavamanos(-7,oy,M,col_cin,no_manual=True)
    jardin_vertical(-7.94,oy,.20,2.40,3.0,M,col_verde,"JV_CIN")
    poblar_intermedio(M,col_cin)
    txt("ÁREA DE CUIDADO INTERMEDIO NEONATAL",(-1,oy+4.4,3.35),.20,(1.5708,0,0),M["negro"],col_cin)
    txt("ÁREA DE LAVADO DE MANOS\n(SECTORIZADO)",(-7,oy+.80,1.20),.11,(1.5708,0,0),M["negro"],col_cin)
    txt("CLEAN LINEN",(-5.5,oy+3.60,.30),.11,(1.5708,0,0),M["negro"],col_cin)
    txt("DIRTY LINEN",(-5.5,oy+3.10,.30),.11,(1.5708,0,0),M["negro"],col_cin)

# ──────────────────────────────────────────────────────
def zona_aislamiento(M,col):
    ox,oy = 14,8
    box(uid("PISO_AIS"),(ox,oy,.01),(8,8,.15),M["piso_gris"],col)
    box(uid("W_aisn"),(ox,oy+4.1,1.5),(8.2,.20,3.0),M["muro"],col)
    box(uid("W_aise"),(ox+4.1,oy,1.5),(.20,8.2,3.0),M["muro"],col)
    box(uid("W_aiss"),(ox,oy-4.1,1.5),(8.2,.20,3.0),M["muro"],col)
    box(uid("W_aisv"),(ox-4.1,oy,1.5),(.20,8.2,3.0),M["vidrio"],col)
    box(uid("TCH_AIS"),(ox,oy,3.05),(8.4,8.4,.15),M["losa"],col)
    # Sala presión negativa
    box(uid("W_pnv"),(ox-1,oy+1.5,1.5),(5.5,.15,3.0),M["vidrio"],col)
    box(uid("W_pnh"),(ox+1.5,oy+1.5,1.5),(.15,4.0,3.0),M["vidrio"],col)
    incubadora(ox-.5,oy+2.5,M,col)
    ventilador(ox+1,oy+2.5,M,col)
    lavamanos(ox-3,oy-2,M,col,no_manual=True)
    led_strip(ox,oy,2.97,6.0,M,col,warm=False)
    txt("ÁREA DE AISLAMIENTO",(ox,oy+4.4,3.35),.20,(1.5708,0,0),M["negro"],col)
    txt("AISLAMIENTO CON ANTECÁMARA\nY PRESIÓN NEGATIVA",(ox-.5,oy+3.8,1.30),.11,(1.5708,0,0),M["negro"],col)

# ──────────────────────────────────────────────────────
def zona_reanimacion(M,col):
    ox,oy = 14,-4
    box(uid("PISO_REA"),(ox,oy,.01),(8,6,.15),M["piso_gris"],col)
    box(uid("W_rean"),(ox,oy+3.1,1.5),(8.2,.20,3.0),M["muro"],col)
    box(uid("W_reae"),(ox+4.1,oy,1.5),(.20,6.2,3.0),M["muro"],col)
    box(uid("W_reas"),(ox,oy-3.1,1.5),(8.2,.20,3.0),M["muro"],col)
    box(uid("TCH_REA"),(ox,oy,3.05),(8.4,6.4,.15),M["losa"],col)
    cuna_radiante(ox,oy+.5,M,col)
    cuna_radiante(ox+2.5,oy+.5,M,col)
    lavamanos(ox-3,oy,M,col,no_manual=True)
    ventilador(ox-1.5,oy+.5,M,col)
    led_strip(ox,oy,2.97,6.0,M,col,warm=False)
    txt("ÁREA DE REANIMACIÓN",(ox,oy+3.4,3.35),.20,(1.5708,0,0),M["negro"],col)

# ──────────────────────────────────────────────────────
def zona_sala_espera(M,col,col_verde):
    ox,oy = 14,-10
    box(uid("PISO_ESP"),(ox,oy,.01),(8,6,.15),M["piso_bambu"],col)
    box(uid("W_esps"),(ox,oy-3.1,1.5),(8.2,.20,3.0),M["muro"],col)
    box(uid("W_espe"),(ox+4.1,oy,1.5),(.20,6.2,3.0),M["muro"],col)
    box(uid("W_espn"),(ox,oy+3.1,1.5),(8.2,.20,3.0),M["vidrio"],col)
    box(uid("TCH_ESP"),(ox,oy,3.05),(8.4,6.4,.15),M["losa"],col)
    for i in range(5):
        silla(ox-2.5+i*.58,oy,M["madera_c"],M,col)
    arbol_interior(ox+2.5,oy-1.5,M,col_verde,"ARB_ESP")
    led_strip(ox,oy,2.97,6.0,M,col,warm=True)
    poblar_espera(M,col)
    txt("SALA DE ESPERA\nFAMILIAR",(ox,oy+3.4,3.35),.18,(1.5708,0,0),M["negro"],col)

# ──────────────────────────────────────────────────────
def zona_lactario_bodega(M,col):
    # ── LACTARIO ──
    ox,oy = 5,5
    box(uid("PISO_LAC"),(ox,oy,.01),(5,4,.15),M["piso_gris"],col)
    box(uid("W_lacn"),(ox,oy+2.1,1.5),(5.2,.20,3.0),M["muro"],col)
    box(uid("W_lace"),(ox+2.6,oy,1.5),(.20,4.2,3.0),M["muro"],col)
    box(uid("W_lacs"),(ox,oy-2.1,1.5),(5.2,.20,3.0),M["muro"],col)
    box(uid("TCH_LAC"),(ox,oy,3.05),(5.4,4.4,.15),M["losa"],col)
    refrigerador(ox+1.5,oy,M,col)
    lavamanos(ox-1.5,oy,M,col)
    led_strip(ox,oy,2.97,4.0,M,col,warm=True)
    txt("LACTARIO",(ox,oy+2.4,3.35),.18,(1.5708,0,0),M["negro"],col)
    # ── BODEGA DE INSUMOS ──
    bx,by = -5,5
    box(uid("PISO_BOD"),(bx,by,.01),(5,4,.15),M["piso_gris"],col)
    box(uid("W_bodn"),(bx,by+2.1,1.5),(5.2,.20,3.0),M["muro"],col)
    box(uid("W_bodo"),(bx-2.6,by,1.5),(.20,4.2,3.0),M["muro"],col)
    box(uid("W_bods"),(bx,by-2.1,1.5),(5.2,.20,3.0),M["muro"],col)
    box(uid("TCH_BOD"),(bx,by,3.05),(5.4,4.4,.15),M["losa"],col)
    estante(bx,by,3,M,col)
    led_strip(bx,by,2.97,4.0,M,col,warm=False)
    txt("BODEGA DE INSUMOS",(bx,by+2.4,3.35),.18,(1.5708,0,0),M["negro"],col)
    txt("BODEGA\nINSUMOS",(bx,by,.40),.14,(1.5708,0,0),M["negro"],col)

# ──────────────────────────────────────────────────────
def zona_verde_techo(M,col):
    """Sistema verde integrado en toda la cubierta."""
    techo_verde(0,-5,3.20,15.0,11.0,M,col,"TV_UCI")
    techo_verde(0,8,3.20,15.0,7.0,M,col,"TV_CIN")
    techo_verde(14,-7,3.20,7.0,9.0,M,col,"TV_REA")
    arreglo_solar(-4,-8,3.52,3,5,M,col,"SOL_A")
    arreglo_solar(13,5,3.52,2,4,M,col,"SOL_B")
    cisterna(-15,-14,M,col)
    # Bajante visible lateral oeste
    cyl(uid("BJ_o"),(-8.14,-8,1.50),.05,3.20,M["azul_c"],col,6)
    txt("TECHO VERDE\nBIOCLIMÁTICO",(0,-5,4.30),.22,(1.5708,0,0),M["negro"],col)
    txt("PANELES SOLARES\nFOTOVOLTAICOS",(-4,-8,4.60),.17,(1.5708,0,0),M["negro"],col)

# ════════════════════════════════════════════════════════
#  8. ILUMINACIÓN Y CÁMARA
# ════════════════════════════════════════════════════════
def setup_scene():
    # Luz cenital amplia
    bpy.ops.object.light_add(type='AREA', location=(0,0,12))
    a = bpy.context.active_object
    a.data.energy=3500
    a.data.size=28
    a.rotation_euler=(0,0,0)
    # Sol dorado
    bpy.ops.object.light_add(type='SUN', location=(15,-22,20))
    s = bpy.context.active_object
    s.data.energy=4.5
    s.data.color=(1.0,.96,.82)
    s.rotation_euler=(.75,0,.55)
    # Relleno cielo
    bpy.ops.object.light_add(type='AREA', location=(-15,12,10))
    r = bpy.context.active_object
    r.data.energy=1000
    r.data.size=18
    r.data.color=(.75,.88,1.0)
    r.rotation_euler=(.5,0,-1.0)
    # Cámara isométrica elevada (perspectiva 3/4 como render imagen 2)
    bpy.ops.object.camera_add(location=(32,-32,30))
    cam = bpy.context.active_object
    cam.rotation_euler=(1.05,0,.785)
    cam.data.type='PERSP'
    cam.data.lens=30
    bpy.context.scene.camera=cam
    # Render Cycles 4K
    sc = bpy.context.scene
    sc.render.engine='CYCLES'
    sc.cycles.samples=256
    sc.cycles.use_denoising=True
    sc.render.resolution_x=3840
    sc.render.resolution_y=2160
    sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value=(0.70,.84,.70,1.0)
    bg.inputs["Strength"].default_value=0.80

# ════════════════════════════════════════════════════════
#  9. MAIN
# ════════════════════════════════════════════════════════
def main():
    print("╔══════════════════════════════════════════╗")
    print("║  UCI NEONATAL + HOSPITAL VERDE  Res.3100  ║")
    print("╚══════════════════════════════════════════╝")
    clear_scene()
    M = build_mats()
    # ─ Colecciones ─────────────────────────────────────
    ROOT    = new_col("UCI_HospitalVerde")
    c_uci   = new_col("01_UCI_Intensivo",   ROOT)
    c_apf   = new_col("02_Apoyo_Filtro",    ROOT)
    c_cin   = new_col("03_Cuidado_Interm",  ROOT)
    c_ais   = new_col("04_Aislamiento",     ROOT)
    c_rea   = new_col("05_Reanimacion",     ROOT)
    c_esp   = new_col("06_Sala_Espera",     ROOT)
    c_lac   = new_col("07_Lact_Bodega",     ROOT)
    c_vrd   = new_col("08_Hospital_Verde",  ROOT)
    c_ext   = new_col("09_Exterior",        ROOT)
    
    # ─ UCI + Verde integrado ───────────────────────────
    zona_uci_intensivo(M,      c_uci, c_vrd)
    zona_apoyo_filtro(M,       c_apf)
    zona_cuidado_intermedio(M, c_cin, c_vrd)
    zona_aislamiento(M,        c_ais)
    zona_reanimacion(M,        c_rea)
    zona_sala_espera(M,        c_esp, c_vrd)
    zona_lactario_bodega(M,    c_lac)
    
    # ─ Sistema verde techo ────────────────────────────
    zona_verde_techo(M, c_vrd)
    
    # ─ Exterior biofílico ─────────────────────────────
    exterior_verde(M, c_ext)   # comenta esta línea para ocultar exterior
    
    # ─ Escena ─────────────────────────────────────────
    setup_scene()
    
    print()
    print(" ✔ Modelo generado correctamente.")
    print()
    print(" ACCIONES:")
    print(" → F12             Renderizar 4K (Cycles)")
    print(" → File > Export   FBX / OBJ / glTF / STL")
    print(" → Outliner        Activar/ocultar colecciones")
    print()
    print(" COLECCIONES:")
    print("  01 UCI Intensivo — puestos, cunas, gases, enfermería")
    print("  02 Apoyo/Filtro — filtro, trabajo limpio/sucio, poceta")
    print("  03 Cuidado Interm — 6 cunas intermedias")
    print("  04 Aislamiento")
    print("  05 Reanimación")
    print("  06 Sala Espera")
    print("  07 Lact/Bodega")
    print("  08 Hospital Verde — techo verde, solares, cisterna,")
    print("                      jardines verticales, lucernarios")
    print("  09 Exterior       — jardines, ciclovía, compostaje")

if __name__ == "__main__":
    main()