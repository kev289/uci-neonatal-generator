module MaquetaUCI
  extend self

  def build_uci_intensivo(model, mats, col)
    add_box(model, "PISO_UCI", [0, -5, 0.01], [16, 12, 0.15], mats["piso"], col)
    wall(model, "W_norte",    0, -10.1, 1.5, 16.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_sur_e",   -6,   1.1, 1.5,  4.0, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_sur_d",    6,   1.1, 1.5,  4.0, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_oeste",  -8.1,  -5, 1.5,  0.20, 12.2, 3.0, mats["muro"], col)
    wall(model, "W_este_v",  8.1,  -5, 1.5,  0.20, 12.2, 3.0, mats["muro_vidrio"], col)
    add_box(model, "TECHO_UCI", [0, -5, 3.05], [16.4, 12.4, 0.15], mats["techo"], col)
    
    add_gas_pipes(model, col, mats)
    
    puestos = [
      [-5.5, -7.5],
      [-1.5, -7.5],
      [ 2.5, -7.5],
      [ 6.5, -7.5]
    ]
    puestos.each_with_index do |(px, py), i|
      add_incubadora(model, px, py, mats, col)
      add_monitor_multiparametros(model, px+0.80, py, mats, col)
      add_panel_cabecera(model, px, py-1.20, 0.80, mats, col)
      add_bomba_infusion(model, px-0.85, py, 0.90, mats, col)
      add_bomba_infusion(model, px-0.85, py, 1.15, mats, col)
      add_ventilador(model, px-0.85, py+0.50, mats, col) if i % 2 == 0
      add_fototerapia(model, px+0.40, py+0.60, mats, col) if i % 3 == 0
    end
    
    add_cuna_calor_radiante(model, -6.5, -4.5, mats, col)
    add_cuna_calor_radiante(model, -2.5, -4.5, mats, col)
    
    [-6.5, 0, 6.5].each do |lx|
      add_lavamanos(model, lx, -1.5, mats, col)
    end
    
    add_modulo_enfermeria(model, 0, -3.5, mats, col)
    add_text_label(model, "ÁREA DE CUIDADO INTENSIVO NEONATAL", [-1, -9.8, 3.20], 0.22, col)
  end

  def build_apoyo_filtro(model, mats, col)
    ox, oy = 10, -5
    add_box(model, "PISO_APF", [ox, oy, 0.01], [6, 10, 0.15], mats["piso"], col)
    wall(model, "W_apf_n", ox, oy-5.1, 1.5, 6.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_apf_s", ox, oy+5.1, 1.5, 6.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_apf_e", ox+3.1, oy, 1.5, 0.20, 10.2, 3.0, mats["muro"], col)
    add_box(model, "TECHO_APF", [ox, oy, 3.05], [6.4, 10.4, 0.15], mats["techo"], col)
    
    add_lavamanos(model, ox-1, oy-2, mats, col)
    
    add_box(model, "TL_mueble", [ox+0.5, oy-3, 0.50], [2.0, 0.55, 1.00], mats["muro"], col)
    add_box(model, "TL_top",    [ox+0.5, oy-3, 1.02], [2.05, 0.58, 0.05], mats["gris_acero"], col)
    
    add_box(model, "TS_mueble", [ox+0.5, oy+2, 0.50], [2.0, 0.55, 1.00], mats["muro"], col)
    add_contenedor_residuos(model, ox-0.2, oy+3, mats["verde"], mats, col)
    add_contenedor_residuos(model, ox+0.5, oy+3, mats["azul"], mats, col)
    add_contenedor_residuos(model, ox+1.2, oy+3, mats["amarillo"], mats, col)
    add_contenedor_residuos(model, ox+1.9, oy+3, mats["rojo"], mats, col)
    
    add_box(model, "POCETA_base", [ox+1.5, oy-0.5, 0.50], [0.80, 0.60, 0.90], mats["lavamanos"], col)
    add_box(model, "POCETA_tina", [ox+1.5, oy-0.5, 0.82], [0.75, 0.55, 0.10], mats["lavamanos"], col)
    
    add_box(model, "FILTRO_p1", [8.05, oy, 1.0], [0.05, 0.80, 2.0], mats["muro_vidrio"], col)
    add_box(model, "FILTRO_p2", [8.05, oy+1.0, 1.0], [0.05, 0.80, 2.0], mats["muro_vidrio"], col)
    
    add_text_label(model, "SECCIÓN DE APOYO Y FILTRO", [ox, oy-5.4, 3.20], 0.20, col)
    add_text_label(model, "TRABAJO LIMPIO", [ox+0.5, oy-3, 1.20], 0.14, col)
    add_text_label(model, "TRABAJO SUCIO", [ox+0.5, oy+2, 1.20], 0.14, col)
  end

  def build_cuidado_intermedio(model, mats, col)
    ox, oy = 0, 8
    add_box(model, "PISO_CIN", [ox, oy, 0.01], [16, 8, 0.15], mats["piso"], col)
    wall(model, "W_cin_n",  ox, oy+4.1, 1.5, 16.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_cin_o", -8.1, oy, 1.5, 0.20, 8.2, 3.0, mats["muro"], col)
    wall(model, "W_cin_e",  8.1, oy, 1.5, 0.20, 8.2, 3.0, mats["muro"], col)
    wall(model, "W_cin_s",  ox, oy-4.1, 1.5, 16.2, 0.20, 3.0, mats["muro_vidrio"], col)
    add_box(model, "TECHO_CIN", [ox, oy, 3.05], [16.4, 8.4, 0.15], mats["techo"], col)
    
    [-6, -3, 0, 3, 6, 0].each_with_index do |cx, i|
      cy = oy + (i < 5 ? 1.5 : -1.5)
      add_incubadora(model, cx, cy, mats, col)
      add_monitor_multiparametros(model, cx+0.85, cy, mats, col)
    end
    
    add_lavamanos(model, -7, oy, mats, col)
    add_text_label(model, "ÁREA DE CUIDADO INTERMEDIO NEONATAL", [-1, oy+4.4, 3.20], 0.22, col)
  end

  def build_aislamiento(model, mats, col)
    ox, oy = 14, 8
    add_box(model, "PISO_AIS", [ox, oy, 0.01], [8, 8, 0.15], mats["piso"], col)
    wall(model, "W_ais_n", ox, oy+4.1, 1.5, 8.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_ais_e", ox+4.1, oy, 1.5, 0.20, 8.2, 3.0, mats["muro"], col)
    wall(model, "W_ais_s", ox, oy-4.1, 1.5, 8.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_ais_o_v", ox-4.1, oy, 1.5, 0.20, 8.2, 3.0, mats["muro_vidrio"], col)
    add_box(model, "TECHO_AIS", [ox, oy, 3.05], [8.4, 8.4, 0.15], mats["techo"], col)
    
    wall(model, "W_pn_1", ox-1, oy+1.5, 1.5, 5.5, 0.15, 3.0, mats["muro_vidrio"], col)
    wall(model, "W_pn_2", ox+1.5, oy+1.5, 1.5, 0.15, 4.0, 3.0, mats["muro_vidrio"], col)
    
    add_incubadora(model, ox-0.5, oy+2.5, mats, col)
    add_ventilador(model, ox+1, oy+2.5, mats, col)
    add_lavamanos(model, ox-3, oy-2, mats, col)
    
    add_text_label(model, "ÁREA DE AISLAMIENTO", [ox, oy+4.4, 3.20], 0.20, col)
    add_text_label(model, "Presión Negativa", [ox-0.5, oy+3.6, 1.30], 0.12, col)
  end

  def build_reanimacion(model, mats, col)
    ox, oy = 14, -4
    add_box(model, "PISO_REA", [ox, oy, 0.01], [8, 6, 0.15], mats["piso"], col)
    wall(model, "W_rea_n", ox, oy+3.1, 1.5, 8.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_rea_e", ox+4.1, oy, 1.5, 0.20, 6.2, 3.0, mats["muro"], col)
    wall(model, "W_rea_s", ox, oy-3.1, 1.5, 8.2, 0.20, 3.0, mats["muro"], col)
    add_box(model, "TECHO_REA", [ox, oy, 3.05], [8.4, 6.4, 0.15], mats["techo"], col)
    
    add_cuna_calor_radiante(model, ox, oy+0.5, mats, col)
    add_cuna_calor_radiante(model, ox+2.5, oy+0.5, mats, col)
    add_lavamanos(model, ox-3, oy, mats, col)
    add_ventilador(model, ox-1.5, oy+0.5, mats, col)
    add_text_label(model, "ÁREA DE REANIMACIÓN", [ox, oy+3.4, 3.20], 0.20, col)
  end

  def build_sala_espera(model, mats, col)
    ox, oy = 14, -10
    add_box(model, "PISO_ESP", [ox, oy, 0.01], [8, 6, 0.15], mats["piso"], col)
    wall(model, "W_esp_s", ox, oy-3.1, 1.5, 8.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_esp_e", ox+4.1, oy, 1.5, 0.20, 6.2, 3.0, mats["muro"], col)
    wall(model, "W_esp_n", ox, oy+3.1, 1.5, 8.2, 0.20, 3.0, mats["muro_vidrio"], col)
    add_box(model, "TECHO_ESP", [ox, oy, 3.05], [8.4, 6.4, 0.15], mats["techo"], col)
    
    add_sillas_espera(model, ox-2.5, oy, 5, mats, col)
    add_text_label(model, "SALA DE ESPERA FAMILIAR", [ox, oy+3.4, 3.20], 0.18, col)
  end

  def build_lactario_bodega(model, mats, col)
    ox, oy = 5, 5
    add_box(model, "PISO_LAC", [ox, oy, 0.01], [5, 4, 0.15], mats["piso"], col)
    wall(model, "W_lac_n", ox, oy+2.1, 1.5, 5.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_lac_e", ox+2.6, oy, 1.5, 0.20, 4.2, 3.0, mats["muro"], col)
    wall(model, "W_lac_s", ox, oy-2.1, 1.5, 5.2, 0.20, 3.0, mats["muro"], col)
    add_box(model, "TECHO_LAC", [ox, oy, 3.05], [5.4, 4.4, 0.15], mats["techo"], col)
    
    add_box(model, "LAC_ref", [ox+1.5, oy, 0.60], [0.60, 0.65, 1.20], mats["gris_acero"], col)
    add_lavamanos(model, ox-1.5, oy, mats, col)
    add_text_label(model, "LACTARIO", [ox, oy+2.4, 3.20], 0.18, col)
    
    bx, by = -5, 5
    add_box(model, "PISO_BOD", [bx, by, 0.01], [5, 4, 0.15], mats["piso"], col)
    wall(model, "W_bod_n", bx, by+2.1, 1.5, 5.2, 0.20, 3.0, mats["muro"], col)
    wall(model, "W_bod_o", bx-2.6, by, 1.5, 0.20, 4.2, 3.0, mats["muro"], col)
    wall(model, "W_bod_s", bx, by-2.1, 1.5, 5.2, 0.20, 3.0, mats["muro"], col)
    add_box(model, "TECHO_BOD", [bx, by, 3.05], [5.4, 4.4, 0.15], mats["techo"], col)
    
    3.times do |i|
      add_box(model, "BOD_estante_#{i}", [bx, by-0.8+i*0.8, 1.0], [4.0, 0.35, 0.08], mats["madera"], col)
    end
    add_text_label(model, "BODEGA DE INSUMOS", [bx, by+2.4, 3.20], 0.18, col)
  end
end
