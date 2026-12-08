<?php
// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_php

function smoothstep_unclamped_php($edge0, $edge1, $x)
{
    if ($edge0 == $edge1) {
        return null;
    }
    $t = (float)($x - $edge0) / ($edge1 - $edge0);
    return $t * $t * (3 - 2 * $t);
}
