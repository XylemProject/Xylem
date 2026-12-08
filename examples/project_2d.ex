# xylem:job xylem:math.project_2d
# xylem:function project_2d_ex

defmodule Project2dEx do
  def project_2d_ex(vx, vy, ox, oy) do
    denom = ox * ox + oy * oy

    if denom == 0 do
      {0.0, 0.0}
    else
      scale = (vx * ox + vy * oy) / denom
      {scale * ox, scale * oy}
    end
  end
end
