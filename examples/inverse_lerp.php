<?php
// xylem:job xylem:math.inverse_lerp
// xylem:function inverse_lerp_php

function inverse_lerp_php($a, $b, $x)
{
    return (float)($x - $a) / ($b - $a);
}
