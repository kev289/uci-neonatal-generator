module MaquetaUCI
  extend self

  def make_material(model, name, color, alpha=1.0)
    materials = model.materials
    mat = materials[name]
    unless mat
      mat = materials.add(name)
      r = (color[0] * 255).to_i
      g = (color[1] * 255).to_i
      b = (color[2] * 255).to_i
      mat.color = Sketchup::Color.new(r, g, b)
      mat.alpha = alpha if alpha < 1.0
    end
    mat
  end

  def build_materials(model)
    {
      "piso"        => make_material(model, "piso",        [0.92, 0.92, 0.90]),
      "muro"        => make_material(model, "muro",        [0.97, 0.97, 0.97]),
      "muro_vidrio" => make_material(model, "muro_vidrio", [0.75, 0.88, 0.95], 0.3),
      "techo"       => make_material(model, "techo",       [0.98, 0.98, 0.98]),
      "incubadora"  => make_material(model, "incubadora",  [0.85, 0.92, 0.97]),
      "cuna"        => make_material(model, "cuna",        [0.80, 0.90, 0.95]),
      "equipo_med"  => make_material(model, "equipo_med",  [0.20, 0.20, 0.25]),
      "monitor"     => make_material(model, "monitor",     [0.10, 0.10, 0.12]),
      "verde"       => make_material(model, "verde",       [0.10, 0.65, 0.25]),
      "amarillo"    => make_material(model, "amarillo",    [0.95, 0.80, 0.05]),
      "rojo"        => make_material(model, "rojo",        [0.85, 0.10, 0.10]),
      "azul"        => make_material(model, "azul",        [0.10, 0.35, 0.80]),
      "gris_acero"  => make_material(model, "gris_acero",  [0.55, 0.55, 0.58]),
      "madera"      => make_material(model, "madera",      [0.72, 0.52, 0.30]),
      "lavamanos"   => make_material(model, "lavamanos",   [0.90, 0.90, 0.92]),
      "negro"       => make_material(model, "negro",       [0.05, 0.05, 0.05])
    }
  end
end
