<?php
// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_php

function smoothstep_php($edge0, $edge1, $x)
{
    $t = ($x - $edge0) / ($edge1 - $edge0);
    if ($t < 0) {
        $t = 0;
    }
    if ($t > 1) {
        $t = 1;
    }
    return $t * $t * (3 - 2 * $t);
}
