# xylem:job xylem:math.project_3d
# xylem:function project_3d_ex

defmodule Project3dEx do
  def project_3d_ex(vx, vy, vz, ox, oy, oz) do
    denom = ox * ox + oy * oy + oz * oz

    if denom == 0 do
      {0.0, 0.0, 0.0}
    else
      scale = (vx * ox + vy * oy + vz * oz) / denom
      {scale * ox, scale * oy, scale * oz}
    end
  end
end
