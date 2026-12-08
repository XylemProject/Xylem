<?php
// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_php

function smootherstep_php($edge0, $edge1, $x)
{
    $t = (float)($x - $edge0) / ($edge1 - $edge0);
    if (0 <= $t && $t <= 1) {
        return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
    }
    return $t < 0 ? 0 : 1;
}
