-- xylem:job xylem:math.sign_nonzero
-- xylem:function sign_nonzero_lua

function sign_nonzero_lua(x)
  return (x > 0 and 1 or 0) - (x < 0 and 1 or 0)
end
