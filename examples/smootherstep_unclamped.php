<?php
// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_php

function smootherstep_unclamped_php($edge0, $edge1, $x)
{
    if ($edge0 == $edge1) {
        return null;
    }
    $t = (float)($x - $edge0) / ($edge1 - $edge0);
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
