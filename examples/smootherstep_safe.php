<?php
// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_php

function smootherstep_safe_php($edge0, $edge1, $x)
{
    if (!(is_finite($edge0) && is_finite($edge1) && is_finite($x))) {
        return null;
    }
    if ($edge0 == $edge1) {
        return null;
    }
    $t = (float)($x - $edge0) / ($edge1 - $edge0);
    if ($t < 0) {
        return 0.0;
    }
    if ($t > 1) {
        return 1.0;
    }
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
