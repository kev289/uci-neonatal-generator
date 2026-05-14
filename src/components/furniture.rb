module MaquetaUCI
  extend self

  def add_incubadora(model, cx, cy, mats, col)
    add_box(model, "INC_base", [cx, cy, 0.45], [0.65, 0.45, 0.80], mats["incubadora"], col)
    add_box(model, "INC_cuna", [cx, cy, 0.90], [0.60, 0.40, 0.25], mats["muro_vidrio"], col)
    add_box(model, "INC_tapa", [cx, cy, 1.03], [0.62, 0.42, 0.02], mats["gris_acero"], col)
    [[-0.25, -0.18], [0.25, -0.18], [-0.25, 0.18], [0.25, 0.18]].each do |dx, dy|
      add_box(model, "INC_rueda_#{dx}_#{dy}", [cx+dx, cy+dy, 0.04], [0.06, 0.06, 0.08], mats["negro"], col)
    end
  end

  def add_monitor_multiparametros(model, cx, cy, mats, col)
    add_box(model, "MON_soporte", [cx, cy, 0.75], [0.05, 0.05, 1.50], mats["gris_acero"], col)
    add_box(model, "MON_pantalla", [cx, cy, 1.55], [0.38, 0.06, 0.28], mats["monitor"], col)
    add_box(model, "MON_pantalla_inner", [cx, cy+0.035, 1.55], [0.34, 0.01, 0.24], mats["azul"], col)
  end

  def add_cuna_calor_radiante(model, cx, cy, mats, col)
    add_box(model, "CCR_base", [cx, cy, 0.45], [0.70, 0.50, 0.85], mats["gris_acero"], col)
    add_box(model, "CCR_superficie", [cx, cy, 0.90], [0.68, 0.48, 0.06], mats["cuna"], col)
    add_box(model, "CCR_calefactor", [cx, cy, 1.50], [0.30, 0.10, 0.15], mats["rojo"], col)
    add_box(model, "CCR_brazo", [cx, cy, 1.20], [0.04, 0.04, 0.65], mats["gris_acero"], col)
  end

  def add_bomba_infusion(model, cx, cy, z, mats, col)
    add_box(model, "BI_cuerpo", [cx, cy, z], [0.12, 0.08, 0.20], mats["equipo_med"], col)
    add_box(model, "BI_pantalla", [cx, cy+0.045, z+0.04], [0.08, 0.01, 0.08], mats["azul"], col)
  end

  def add_ventilador(model, cx, cy, mats, col)
    add_box(model, "VENT_base", [cx, cy, 0.20], [0.35, 0.30, 0.35], mats["equipo_med"], col)
    add_box(model, "VENT_pantalla", [cx, cy+0.155, 0.40], [0.28, 0.02, 0.22], mats["monitor"], col)
    add_box(model, "VENT_panel", [cx, cy+0.155, 0.22], [0.28, 0.02, 0.10], mats["azul"], col)
  end

  def add_fototerapia(model, cx, cy, mats, col)
    add_box(model, "FT_soporte", [cx, cy, 0.75], [0.05, 0.05, 1.50], mats["gris_acero"], col)
    add_box(model, "FT_lampara", [cx, cy, 1.55], [0.40, 0.08, 0.08], mats["amarillo"], col)
  end

  def add_lavamanos(model, cx, cy, mats, col)
    add_box(model, "LM_mueble", [cx, cy, 0.40], [0.60, 0.45, 0.80], mats["lavamanos"], col)
    add_box(model, "LM_pileta", [cx, cy, 0.82], [0.55, 0.40, 0.06], mats["lavamanos"], col)
    add_box(model, "LM_grifo", [cx, cy+0.02, 0.92], [0.04, 0.04, 0.16], mats["gris_acero"], col)
  end

  def add_panel_cabecera(model, cx, cy, z_base, mats, col)
    add_box(model, "PC_cuerpo", [cx, cy, z_base+0.30], [0.80, 0.08, 0.60], mats["equipo_med"], col)
    [mats["verde"], mats["amarillo"], mats["rojo"]].each_with_index do |mat_c, i|
      add_box(model, "PC_toma_#{i}", [cx-0.28+i*0.28, cy-0.045, z_base+0.30], [0.07, 0.02, 0.07], mat_c, col)
    end
  end

  def add_modulo_enfermeria(model, cx, cy, mats, col)
    add_box(model, "ENF_mostrador", [cx, cy, 0.55], [2.40, 0.90, 1.10], mats["muro"], col)
    add_box(model, "ENF_top", [cx, cy, 1.11], [2.44, 0.94, 0.06], mats["gris_acero"], col)
    [-0.70, 0, 0.70].each do |dx|
      add_box(model, "ENF_mon_#{dx}", [cx+dx, cy-0.40, 1.30], [0.38, 0.06, 0.28], mats["monitor"], col)
    end
    [-0.80, 0.80].each do |dx|
      add_box(model, "ENF_silla_#{dx}", [cx+dx, cy+0.60, 0.25], [0.40, 0.40, 0.50], mats["azul"], col)
    end
  end

  def add_contenedor_residuos(model, cx, cy, color_mat, mats, col)
    add_box(model, "RES_cuerpo", [cx, cy, 0.24], [0.28, 0.28, 0.45], color_mat, col)
    add_box(model, "RES_tapa", [cx, cy, 0.48], [0.30, 0.30, 0.07], mats["negro"], col)
  end

  def add_camilla(model, cx, cy, mats, col)
    add_box(model, "CAM_base", [cx, cy, 0.40], [0.65, 1.90, 0.70], mats["gris_acero"], col)
    add_box(model, "CAM_colchon", [cx, cy, 0.78], [0.62, 1.85, 0.12], mats["cuna"], col)
    [[-0.28, -0.85], [0.28, -0.85], [-0.28, 0.85], [0.28, 0.85]].each do |dx, dy|
      add_box(model, "CAM_rueda_#{dx}_#{dy}", [cx+dx, cy+dy, 0.04], [0.08, 0.08, 0.08], mats["negro"], col)
    end
  end

  def add_sillas_espera(model, cx, cy, n, mats, col)
    n.times do |i|
      bx = cx + i * 0.55
      add_box(model, "SE_asiento_#{i}", [bx, cy, 0.25], [0.45, 0.45, 0.45], mats["azul"], col)
      add_box(model, "SE_respaldo_#{i}", [bx, cy+0.20, 0.52], [0.45, 0.08, 0.45], mats["azul"], col)
    end
  end
  
  def add_gas_pipes(model, col, mats)
    configs = [
      ["PIPE_O2",    [0.06, 0.06], mats["verde"]],
      ["PIPE_AIRE",  [0.06, 0.06], mats["amarillo"]],
      ["PIPE_VACIO", [0.06, 0.06], mats["negro"]]
    ]
    configs.each_with_index do |(name, sz, mat), i|
      y_offset = -9.90
      z_height = 2.60 - i * 0.12
      add_box(model, name, [0, y_offset, z_height], [20.0, sz[0], sz[1]], mat, col)
    end
  end
end
