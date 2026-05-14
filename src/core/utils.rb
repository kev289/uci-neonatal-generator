module MaquetaUCI
  extend self

  def clear_scene(model)
    model.entities.clear!
  end

  def add_box(model, name, location, size, material=nil, collection=nil)
    ents = collection ? collection.entities : model.active_entities
    group = ents.add_group
    group.name = name
    
    cx, cy, cz = location
    sx, sy, sz = size
    
    hx = (sx / 2.0).m
    hy = (sy / 2.0).m
    hz = (sz / 2.0).m
    
    cx_m = cx.m
    cy_m = cy.m
    cz_m = cz.m
    
    x1, x2 = cx_m - hx, cx_m + hx
    y1, y2 = cy_m - hy, cy_m + hy
    z1 = cz_m - hz
    
    pts = [
      Geom::Point3d.new(x1, y1, z1),
      Geom::Point3d.new(x2, y1, z1),
      Geom::Point3d.new(x2, y2, z1),
      Geom::Point3d.new(x1, y2, z1)
    ]
    
    if sz > 0
      face = group.entities.add_face(pts)
      face.reverse! if face.normal.z < 0
      face.pushpull(sz.m)
    else
      group.entities.add_face(pts)
    end
    
    group.material = material if material
    group
  end

  def add_text_label(model, text, location, size=0.18, collection=nil)
    ents = collection ? collection.entities : model.active_entities
    group = ents.add_group
    
    cx, cy, cz = location
    group.entities.add_3d_text(text, 2, "Arial", false, false, size.m, 0.0, 0.0, true, 0.0)
    
    tr = Geom::Transformation.translation(Geom::Vector3d.new(cx.m, cy.m, cz.m))
    group.transform!(tr)
    
    mat = make_material(model, "txt_#{text[0..7]}", [0.05, 0.05, 0.05])
    group.material = mat
    group
  end

  def wall(model, name, x, y, z, lx, ly, lz, mat, col)
    add_box(model, name, [x, y, z], [lx, ly, lz], mat, col)
  end

  def make_collection(model, name, parent=nil)
    ents = parent ? parent.entities : model.active_entities
    group = ents.add_group
    group.name = name
    group
  end
end
