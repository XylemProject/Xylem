<?php
// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_php

function inverse_lerp_unclamped_php($a, $b, $x)
{
    if ($a == $b) {
        return null;
    }
    return (float)($x - $a) / ($b - $a);
}
