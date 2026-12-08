<?php
// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_php

function smoothstep_safe_php($edge0, $edge1, $x)
{
    if (!(is_finite($edge0) && is_finite($edge1) && is_finite($x))) {
        return null;
    }
    if ($edge0 == $edge1) {
        return null;
    }
    $t = (float)($x - $edge0) / ($edge1 - $edge0);
    if ($t < 0) {
        $t = 0;
    }
    if ($t > 1) {
        $t = 1;
    }
    return $t * $t * (3 - 2 * $t);
}
