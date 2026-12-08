-- xylem:job xylem:math.sinc
-- xylem:function sinc_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function sinc_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  if x == 0 then
    return 1.0
  end
  return math.sin(x) / x
end
