-- xylem:job xylem:math.trunc
-- xylem:function trunc_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function trunc_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  if x >= 0 then
    return x // 1
  end
  return -((-x) // 1)
end
