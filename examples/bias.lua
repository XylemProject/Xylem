-- xylem:job xylem:math.bias
-- xylem:function bias_lua

function bias_lua(x, bias)
  return x ^ (math.log(bias) / math.log(0.5))
end
