-- xylem:job xylem:math.bounce_in
-- xylem:function bounce_in_lua

local function bounce_out(t)
  if t < 1 / 2.75 then
    return 7.5625 * t * t
  elseif t < 2 / 2.75 then
    return 7.5625 * (t - 1.5 / 2.75) ^ 2 + 0.75
  elseif t < 2.5 / 2.75 then
    return 7.5625 * (t - 2.25 / 2.75) ^ 2 + 0.9375
  end
  return 7.5625 * (t - 2.625 / 2.75) ^ 2 + 0.984375
end

function bounce_in_lua(t)
  return 1 - bounce_out(1 - t)
end
