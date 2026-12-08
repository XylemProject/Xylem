<?php
// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_php

// math.copysign: magnitude of x with the sign of y (sign of zero included), as a float.
function cbrt_safe_php_copysign($x, $y)
{
    $m = abs((float)$x);
    return ($y < 0 || ($y == 0 && atan2((float)$y, -1.0) < 0)) ? -$m : $m;
}

function cbrt_safe_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    return cbrt_safe_php_copysign(abs($x) ** ((float)1 / 3), $x);
}
