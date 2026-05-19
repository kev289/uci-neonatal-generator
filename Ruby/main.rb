require 'sketchup.rb'

require_relative 'src/core/utils'
require_relative 'src/core/materials'
require_relative 'src/components/furniture'
require_relative 'src/zones/uci_layout'

module MaquetaUCI
  extend self

  def main
    puts "=== Generando UCI Neonatal Res.3100 en SketchUp ==="
    model = Sketchup.active_model
    model.start_operation('Generar UCI Neonatal', true)
    
    clear_scene(model)
    mats = build_materials(model)
    
    root     = make_collection(model, "UCI_Neonatal")
    col_uci  = make_collection(model, "Intensivo",   root)
    col_apf  = make_collection(model, "ApoFiltro",   root)
    col_cin  = make_collection(model, "Intermedio",  root)
    col_ais  = make_collection(model, "Aislamiento", root)
    col_rea  = make_collection(model, "Reanimacion", root)
    col_esp  = make_collection(model, "SalaEspera",  root)
    col_lac  = make_collection(model, "LactBodega",  root)

    build_uci_intensivo(model, mats, col_uci)
    build_apoyo_filtro(model, mats, col_apf)
    build_cuidado_intermedio(model, mats, col_cin)
    build_aislamiento(model, mats, col_ais)
    build_reanimacion(model, mats, col_rea)
    build_sala_espera(model, mats, col_esp)
    build_lactario_bodega(model, mats, col_lac)

    model.commit_operation
    puts "=== ¡Maqueta generada exitosamente! ==="
  end
end

unless file_loaded?(__FILE__)
  MaquetaUCI.main
  file_loaded(__FILE__)
end
