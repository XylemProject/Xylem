-- xylem:job xylem:math.fmod
-- xylem:function fmod_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function fmod_lua(x, y)
  if not (isfinite(x) and isfinite(y)) or y == 0 then
    return nil
  end
  return math.fmod(x + 0.0, y + 0.0)
end
